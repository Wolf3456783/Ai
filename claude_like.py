from __future__ import annotations


class ClaudeLikeAssistant:
    def __init__(self, system_prompt: str | None = None) -> None:
        self.system_prompt = system_prompt or (
            "You are a thoughtful, honest, and helpful AI assistant. "
            "Give clear answers, say when you are uncertain, and ask clarifying questions when needed."
        )
        self.history: list[tuple[str, str]] = []

    def _build_prompt(self, user_message: str) -> str:
        transcript = [f"System: {self.system_prompt}"]
        for previous_user, previous_assistant in self.history:
            transcript.append(f"Human: {previous_user}")
            transcript.append(f"Assistant: {previous_assistant}")
        transcript.append(f"Human: {user_message}")
        transcript.append("Assistant:")
        return "\n".join(transcript)

    def generate_reply(self, user_message: str) -> str:
        message = user_message.strip()
        if not message:
            reply = "Could you share a bit more detail so I can help?"
        elif message.endswith("?"):
            reply = (
                "Great question. Based on what you've shared, here is a practical next step:\n"
                f"- {message[:-1].strip().capitalize()}: start with a small prototype and iterate."
            )
        else:
            reply = (
                "Thanks for sharing. A good approach is to break this into small milestones, "
                "test each step, and improve from feedback."
            )

        self.history.append((message, reply))
        return reply


def run_cli() -> None:
    assistant = ClaudeLikeAssistant()
    print("Claude-like assistant started. Type 'exit' to quit.")
    while True:
        user_message = input("You: ").strip()
        if user_message.lower() in {"exit", "quit"}:
            print("Assistant: Goodbye!")
            return
        print(f"Assistant: {assistant.generate_reply(user_message)}")


if __name__ == "__main__":
    run_cli()
