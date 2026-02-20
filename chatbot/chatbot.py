#!/usr/bin/env python3
"""
Multi-turn chatbot using the Anthropic Claude API.

Features:
  - Persistent conversation history (stateless API, full history sent each turn)
  - Streaming responses for real-time output
  - Slash commands: /quit, /clear, /history, /help
  - Graceful error handling
"""

import anthropic
import sys

MODEL = "claude-opus-4-6"
SYSTEM_PROMPT = "You are a helpful, concise assistant. Answer clearly and ask for clarification when needed."


def stream_response(client: anthropic.Anthropic, messages: list[dict]) -> str:
    """Stream a response from Claude and return the full text."""
    full_text = ""
    with client.messages.stream(
        model=MODEL,
        max_tokens=4096,
        system=SYSTEM_PROMPT,
        thinking={"type": "adaptive"},
        messages=messages,
    ) as stream:
        for event in stream:
            if (
                event.type == "content_block_delta"
                and event.delta.type == "text_delta"
            ):
                chunk = event.delta.text
                print(chunk, end="", flush=True)
                full_text += chunk
        final = stream.get_final_message()

    print()  # newline after streamed response
    return full_text


def print_history(messages: list[dict]) -> None:
    if not messages:
        print("  (no messages yet)")
        return
    for i, msg in enumerate(messages, 1):
        role = msg["role"].capitalize()
        content = msg["content"]
        # Truncate long messages in history view
        preview = content if len(content) <= 120 else content[:117] + "..."
        print(f"  [{i}] {role}: {preview}")


def print_help() -> None:
    print(
        """
Commands:
  /help     Show this help message
  /clear    Clear conversation history and start fresh
  /history  Show all messages so far
  /quit     Exit the chatbot
"""
    )


def main() -> None:
    client = anthropic.Anthropic()
    messages: list[dict] = []

    print(f"Claude Chatbot  (model: {MODEL})")
    print('Type your message, or "/help" for commands.\n')

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if not user_input:
            continue

        # Handle slash commands
        if user_input.startswith("/"):
            cmd = user_input.lower()
            if cmd in ("/quit", "/exit", "/q"):
                print("Goodbye!")
                break
            elif cmd == "/clear":
                messages.clear()
                print("  Conversation cleared.\n")
            elif cmd == "/history":
                print_history(messages)
                print()
            elif cmd == "/help":
                print_help()
            else:
                print(f"  Unknown command: {user_input}  (try /help)\n")
            continue

        # Add user message to history
        messages.append({"role": "user", "content": user_input})

        # Get and stream Claude's response
        print("Claude: ", end="", flush=True)
        try:
            reply = stream_response(client, messages)
        except anthropic.AuthenticationError:
            print("\nError: Invalid API key. Set ANTHROPIC_API_KEY and retry.")
            messages.pop()  # Remove the unanswered user message
            continue
        except anthropic.RateLimitError:
            print("\nError: Rate limited. Please wait a moment and try again.")
            messages.pop()
            continue
        except anthropic.APIConnectionError:
            print("\nError: Network issue. Check your connection and try again.")
            messages.pop()
            continue
        except anthropic.APIStatusError as e:
            print(f"\nAPI error ({e.status_code}): {e.message}")
            messages.pop()
            continue

        # Add assistant reply to history
        messages.append({"role": "assistant", "content": reply})
        print()


if __name__ == "__main__":
    main()
