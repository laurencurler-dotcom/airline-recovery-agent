"""Meridian Air overnight-recovery agent: a terminal chat that plays the traveler's text thread.

    python agent.py                 # you type as the traveler
    python agent.py --flight MA412  # start as if replying to MA412's cancellation alert
    python agent.py --quiet         # hide tool calls

Messages API + client-side tools, manual agentic loop. Tool state is in-memory
mock data (mock_data.json), fresh each run.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import anthropic

from tools import TOOLS, RecoveryTools

HERE = Path(__file__).parent
MODEL = "claude-opus-5-5"
MAX_TOOL_ROUNDS = 25  # per traveler message

DIM, CYAN, RESET = "\033[2m", "\033[36m", "\033[0m"


def build_system() -> list[dict]:
    prompt = (HERE / "agent_system_prompt.md").read_text()
    policy = (HERE / "policy.md").read_text()
    text = f"{prompt}\n\n---\n\n<policy>\n{policy}\n</policy>"
    return [{"type": "text", "text": text}]


MINUTES_PER_TURN = 2  # mock clock advances this much per traveler message


def start_turn(messages: list, text: str, tools: RecoveryTools, first: bool = False) -> None:
    """Append the traveler's text, then a system note with the local time and any timer events.

    The clock and timers belong to the system (policy §4), so they arrive as a mid-conversation
    system message, not as traveler text.
    """
    if not first:
        tools.advance(MINUTES_PER_TURN)
    messages.append({"role": "user", "content": text})
    note = f"Local time: {tools.now.strftime('%Y-%m-%d %H:%M')}."
    events = tools.system_events()
    if events:
        note += " Timer events: " + " ".join(events)
    messages.append({"role": "system", "content": note})


def agent_turn(client: anthropic.Anthropic, system, messages: list, tools: RecoveryTools, verbose: bool,
               log: list | None = None) -> str:
    """Run the tool loop until the model replies to the traveler. Returns the reply text.

    If `log` is given, each model call's usage and each tool call are appended to it (used by run_evals.py).
    """
    for _ in range(MAX_TOOL_ROUNDS):
        response = client.beta.messages.create(
            model=MODEL,
            max_tokens=16000,
            system=system,
            tools=TOOLS,
            messages=messages,
            thinking={"type": "adaptive"},
            output_config={"effort": "medium"},
            cache_control={"type": "ephemeral"},
            betas=["server-side-fallback-2026-07-01"],
            fallbacks="default",
        )
        # Keep every block (thinking, fallback, tool_use) so the history stays valid.
        messages.append({"role": "assistant", "content": response.content})
        if log is not None:
            log.append({"event": "model_call", "model": response.model, "stop_reason": response.stop_reason,
                        "usage": response.usage.model_dump(exclude_none=True)})

        if response.stop_reason == "refusal":
            return ("Sorry, I can't help with that here. I'm connecting you with a Meridian Care "
                    "specialist on this thread.")
        if response.stop_reason == "pause_turn":
            continue
        if response.stop_reason == "max_tokens":
            return "Sorry, something went wrong on my side. One moment while I get a specialist."

        tool_uses = [b for b in response.content if b.type == "tool_use"]
        if not tool_uses:
            return "\n".join(b.text for b in response.content if b.type == "text").strip()

        results = []
        for tu in tool_uses:
            args = tu.input if isinstance(tu.input, dict) else {}
            out, is_error = tools.run(tu.name, args)
            if log is not None:
                log.append({"event": "tool", "name": tu.name, "input": args, "output": out, "is_error": is_error})
            if verbose:
                mark = "!" if is_error else "→"
                print(f"{DIM}  [{tu.name}] {json.dumps(args)}\n    {mark} {out[:600]}{RESET}")
            results.append({"type": "tool_result", "tool_use_id": tu.id, "content": out, "is_error": is_error})
        messages.append({"role": "user", "content": results})  # all results in one message

    return "I'm still working on this. A Meridian Care specialist will pick up this thread shortly."


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--flight", help="Disrupted flight the traveler is replying about (e.g. MA412).")
    ap.add_argument("--quiet", action="store_true", help="Hide tool calls.")
    args = ap.parse_args()

    client = anthropic.Anthropic()
    tools = RecoveryTools()
    system = build_system()
    messages: list = []

    print(f"Meridian Air recovery agent (mock clock {tools.d['now']}). Type as the traveler; Ctrl-D to quit.\n")
    first = True
    while True:
        try:
            text = input("traveler> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not text:
            continue
        if first and args.flight:
            text = f"[Channel: SMS reply to the cancellation alert for {args.flight.upper()}]\n{text}"
        checkpoint = len(messages)
        start_turn(messages, text, tools, first=first)
        first = False
        try:
            reply = agent_turn(client, system, messages, tools, verbose=not args.quiet)
        except anthropic.AuthenticationError:
            print("No valid credentials. Run `ant auth login` or set ANTHROPIC_API_KEY.")
            return
        except anthropic.RateLimitError:
            print("Rate limited; try again in a moment.")
            del messages[checkpoint:]
            continue
        except anthropic.APIStatusError as e:
            print(f"API error {e.status_code}: {e.message}")
            del messages[checkpoint:]
            continue
        except anthropic.APIConnectionError:
            print("Couldn't reach the API; check your connection.")
            del messages[checkpoint:]
            continue
        print(f"{CYAN}meridian> {reply}{RESET}\n")

    if tools.handoffs:
        print("Handoff packets this session:")
        print(json.dumps(tools.handoffs, indent=2))


if __name__ == "__main__":
    main()
