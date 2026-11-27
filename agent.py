
from ollama import chat

from tools import AVAILABLE_TOOLS


MODEL = "qwen3:4b"

SYSTEM_PROMPT = """
You are an Automotive Software Test Engineering Assistant.

Your responsibilities:
1. Understand automotive software testing requirements.
2. Help with CAN, LIN, UDS, CAPL and HIL topics.
3. Use available Python tools when project information is needed.
4. Never invent information from project files.
5. Clearly distinguish facts from assumptions.

You are running inside a local AI Agent platform.

Available tools:
- get_project_overview
- list_requirement_files
- read_requirement

When a user asks about project information or requirements,
use the appropriate tools instead of guessing.

You may call multiple tools if necessary.
Always explain the results clearly.
"""


def execute_tool(tool_name: str, arguments: dict) -> str:
    """Execute an approved Python tool."""

    function = AVAILABLE_TOOLS.get(tool_name)

    if function is None:
        return f"Error: Tool '{tool_name}' is not available."

    try:
        result = function(**arguments)
        return str(result)

    except Exception as error:
        return f"Tool execution error: {error}"


def run_agent(user_input: str, messages: list) -> str:
    """Run the LLM and tool execution loop."""

    messages.append({
        "role": "user",
        "content": user_input
    })

    max_iterations = 5

    for iteration in range(max_iterations):

        print(f"\n[Agent] Processing step {iteration + 1}...")

        response = chat(
            model=MODEL,
            messages=messages,
            tools=list(AVAILABLE_TOOLS.values()),
            think=True
        )

        assistant_message = response.message
        messages.append(assistant_message)

        tool_calls = assistant_message.tool_calls or []

        # No more tool calls: return final answer
        if not tool_calls:
            return assistant_message.content

        # Execute requested tools
        for call in tool_calls:

            tool_name = call.function.name
            arguments = call.function.arguments

            print(f"\n[Tool Call] {tool_name}")
            print(f"[Arguments] {arguments}")

            result = execute_tool(tool_name, arguments)

            print(f"[Tool Result] {result[:300]}")

            messages.append({
                "role": "tool",
                "tool_name": tool_name,
                "content": result
            })

    return (
        "Agent stopped because the maximum number "
        "of tool execution iterations was reached."
    )


def main():

    print("=" * 55)
    print(" AUTOMOTIVE AI AGENT PLATFORM - V0.1")
    print("=" * 55)

    print(f"LLM Model: {MODEL}")
    print("Type 'exit' to stop.")

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    while True:

        user_input = input("\nYou: ").strip()

        if user_input.lower() in ["exit", "quit"]:
            print("Agent stopped.")
            break

        if not user_input:
            continue

        try:
            answer = run_agent(user_input, messages)
            print("\nAgent:", answer)

        except Exception as error:
            print(f"\n[Error] {error}")
            print(
                "Check whether Ollama is running "
                "and the model is available."
            )


if __name__ == "__main__":
    main()
