import unittest

from claude_like import ClaudeLikeAssistant


class ClaudeLikeAssistantTests(unittest.TestCase):
    def test_empty_message_gets_clarification(self) -> None:
        assistant = ClaudeLikeAssistant()
        reply = assistant.generate_reply("   ")
        self.assertIn("share a bit more detail", reply)

    def test_statement_message_gets_planning_advice(self) -> None:
        assistant = ClaudeLikeAssistant()
        reply = assistant.generate_reply("how do i start")
        self.assertIn("break this into small milestones", reply)

    def test_question_message_gets_practical_step(self) -> None:
        assistant = ClaudeLikeAssistant()
        reply = assistant.generate_reply("how do i start?")
        self.assertIn("Great question", reply)

    def test_prompt_includes_history(self) -> None:
        assistant = ClaudeLikeAssistant(system_prompt="test system prompt")
        assistant.generate_reply("first message")
        prompt = assistant._build_prompt("next message")
        self.assertIn("System: test system prompt", prompt)
        self.assertIn("Human: first message", prompt)
        self.assertIn("Human: next message", prompt)


if __name__ == "__main__":
    unittest.main()
