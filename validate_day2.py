
import json
from pathlib import Path


REPORT_DIR = Path("reports")


def validate_json(filename: str) -> dict:

    path = REPORT_DIR / filename

    assert path.exists(), f"Missing report: {filename}"

    with path.open(encoding="utf-8") as file:
        data = json.load(file)

    assert isinstance(data, dict)

    print(f"[PASS] {filename} is valid JSON")

    return data


def main():

    analysis = validate_json(
        "requirement_analysis.json"
    )

    test_design = validate_json(
        "test_design.json"
    )

    assert analysis["requirement_id"] == "REQ_UDS_001"

    assert len(analysis["ambiguities"]) >= 0

    test_cases = test_design["test_cases"]

    assert len(test_cases) > 0

    test_ids = [
        tc["test_case_id"]
        for tc in test_cases
    ]

    assert len(test_ids) == len(set(test_ids)), (
        "Duplicate test case IDs found"
    )

    required_fields = [
        "title",
        "objective",
        "preconditions",
        "test_steps",
        "expected_results",
        "requirement_reference",
        "specification_gaps"
    ]

    for tc in test_cases:

        for field in required_fields:

            assert field in tc, (
                f"{tc['test_case_id']} missing {field}"
            )

        assert len(tc["test_steps"]) > 0

    markdown_path = REPORT_DIR / "TEST_DESIGN_REPORT.md"

    assert markdown_path.exists()

    print("[PASS] Requirement ID validated")
    print("[PASS] Test case IDs are unique")
    print("[PASS] Test case structures validated")
    print("[PASS] Markdown report exists")

    print("\nDAY 2 VALIDATION PASSED")


if __name__ == "__main__":
    main()
