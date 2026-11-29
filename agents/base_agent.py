
import json
from ollama import chat


class BaseAgent:
    """
    Base class for all AI agents.

    Responsibilities:
    - Connect to local LLM
    - Send instructions and input
    - Receive structured JSON output
    """

    MODEL = "qwen3:4b"

    # Init 
    def __init__(self, name: str, system_prompt: str):
        self.name = name
        self.system_prompt = system_prompt

    # Run the agent with a given task and return the structured JSON output.
    def run_json(self, task: str) -> dict:

        print(f"\n[{self.name}] Starting...")

        response = chat(
            model=self.MODEL,
            messages=[
                {
                    "role": "system",
                    "content": self.system_prompt
                },
                {
                    "role": "user",
                    "content": task
                }
            ],
            format="json",
            options={
                "temperature": 0
            }
        )

        content = response.message.content

        try:
            result = json.loads(content)

        except json.JSONDecodeError as error:
            raise RuntimeError(
                f"{self.name} returned invalid JSON: {content}"
            ) from error

        if not isinstance(result, dict):
            raise RuntimeError(
                f"{self.name} must return a JSON object."
            )

        print(f"[{self.name}] Completed.")

        return result
