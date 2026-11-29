
import json

from agents.base_agent import BaseAgent


class RequirementAnalyst(BaseAgent):
    # Init
    def __init__(self):

        system_prompt = """
You are a Senior Automotive Requirement Analyst.

Your responsibilities:
1. Analyze automotive software requirements.
2. Identify functional requirements.
3. Identify diagnostic services and signals.
4. Extract positive and negative behaviors.
5. Extract test conditions.
6. Identify acceptance criteria.
7. Detect missing or ambiguous information.

Important rules:
- Only use information provided in the requirement.
- Never invent ECU-specific behavior.
- Clearly identify missing specifications.
- Separate facts from assumptions.
- Do not invent NRC values or timeout values.

Return ONLY a valid JSON object using this structure:

{
  "requirement_id": "string",
  "requirement_summary": "string",
  "functional_requirements": [],
  "diagnostic_information": {
    "service": "string",
    "request": "string",
    "positive_response": "string",
    "negative_response": "string"
  },
  "test_conditions": [],
  "acceptance_criteria": [],
  "ambiguities": [],
  "assumptions": []
}
"""

        super().__init__(
            name="Requirement Analyst",
            system_prompt=system_prompt
        )
    # Analyze a given requirement text and return structured information.
    def analyze(self, requirement_text: str) -> dict:

        task = f"""
Analyze the following automotive requirement.

REQUIREMENT DOCUMENT:
---------------------
{requirement_text}
---------------------

Extract all relevant information.

Pay special attention to:
- Functional behavior
- UDS request and response
- Positive and negative response
- Missing specifications
- Testable acceptance criteria
"""

        result = self.run_json(task)

        required_keys = [
            "requirement_id",
            "requirement_summary",
            "functional_requirements",
            "diagnostic_information",
            "test_conditions",
            "acceptance_criteria",
            "ambiguities",
            "assumptions"
        ]

        missing = [
            key for key in required_keys
            if key not in result
        ]

        if missing:
            raise ValueError(
                f"Missing required fields: {missing}"
            )

        return result
