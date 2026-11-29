
import json

from agents.base_agent import BaseAgent


class TestDesigner(BaseAgent):
    # Init
    def __init__(self):

        system_prompt = """
You are a Senior Automotive Test Design Engineer.

Your responsibilities:
1. Convert analyzed requirements into test cases.
2. Design positive test scenarios.
3. Design negative test scenarios.
4. Design boundary and timeout test scenarios.
5. Define test preconditions.
6. Define execution steps.
7. Define expected results.
8. Maintain requirement traceability.

Important rules:
- Use only the supplied requirement analysis.
- Never invent unspecified ECU behavior.
- Mark unclear expected results explicitly.
- Every test case must have a unique ID.
- Every test case must reference its source requirement.
- Test steps must be actionable and measurable.

Return ONLY a valid JSON object:

{
  "test_suite_name": "string",
  "source_requirement": "string",
  "total_test_cases": 0,
  "test_cases": [
    {
      "test_case_id": "string",
      "title": "string",
      "test_type": "Positive/Negative/Boundary/Robustness/Timeout",
      "priority": "High/Medium/Low",
      "objective": "string",
      "preconditions": [],
      "test_steps": [],
      "expected_results": [],
      "requirement_reference": "string",
      "specification_gaps": []
    }
  ]
}
"""

        super().__init__(
            name="Test Designer",
            system_prompt=system_prompt
        )
    # Design test cases based on the provided requirement analysis and return structured information.
    
    def design(self, requirement_analysis: dict) -> dict:
        analysis_json = json.dumps(
            requirement_analysis,
            indent=2,
            ensure_ascii=False
        )

        task = f"""
Create an automotive test suite based on this analysis.

REQUIREMENT ANALYSIS:
---------------------
{analysis_json}
---------------------

Design test cases covering:
1. Positive response.
2. Negative response, only when supported by the analysis.
3. Invalid sub-function, only when valid/invalid sub-functions are specified.
4. Response timeout, if timeout behavior is relevant.
5. Communication failure, if supported by the analysis.

IMPORTANT:
- Never assume an unspecified sub-function is invalid.
- Never expect a negative response without a valid rejection condition.
- Do not invent NRC values or timeout thresholds.
- If a scenario cannot be fully specified, add a specification gap.
- Use "test_steps", not "steps".
- Every test case must have a title and priority.
- Use only the test_type values defined in the schema.
- Return all required fields.
"""

        result = self.run_json(task)

        if "test_cases" not in result:
            raise ValueError(
                "Test Designer did not return test_cases."
            )

        if not isinstance(result["test_cases"], list):
            raise ValueError(
                "test_cases must be a list."
            )

        required_fields = [
            "test_case_id",
            "title",
            "test_type",
            "priority",
            "objective",
            "preconditions",
            "test_steps",
            "expected_results",
            "requirement_reference",
            "specification_gaps"
        ]

        allowed_test_types = {
            "Positive",
            "Negative",
            "Boundary",
            "Robustness",
            "Timeout"
        }

        seen_ids = set()

        for index, tc in enumerate(result["test_cases"]):

            # Normalize common LLM field-name mistakes.
            if "test_steps" not in tc and "steps" in tc:
                tc["test_steps"] = tc.pop("steps")

            # Title is presentation metadata.
            # Use objective as a fallback if the model omits it.
            if "title" not in tc and tc.get("objective"):
                tc["title"] = tc["objective"]

            missing_fields = [
                field for field in required_fields
                if field not in tc
            ]

            if missing_fields:
                raise ValueError(
                    f"Test case {index} is missing fields: "
                    f"{missing_fields}"
                )

            if not isinstance(tc["test_case_id"], str):
                raise ValueError(
                    f"Test case {index}: test_case_id must be a string."
                )

            if tc["test_case_id"] in seen_ids:
                raise ValueError(
                    f"Duplicate test case ID: {tc['test_case_id']}"
                )

            seen_ids.add(tc["test_case_id"])

            if tc["test_type"] not in allowed_test_types:
                raise ValueError(
                    f"Test case {tc['test_case_id']}: "
                    f"Invalid test_type '{tc['test_type']}'."
                )

            for field in [
                "preconditions",
                "test_steps",
                "expected_results",
                "specification_gaps"
            ]:
                if not isinstance(tc[field], list):
                    raise ValueError(
                        f"Test case {tc['test_case_id']}: "
                        f"{field} must be a list."
                    )

            if not tc["test_steps"]:
                raise ValueError(
                    f"Test case {tc['test_case_id']} has no test steps."
                )

        result["total_test_cases"] = len(result["test_cases"])

        return result

