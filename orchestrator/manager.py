
import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from agents.requirement_analyst import RequirementAnalyst
from agents.test_designer import TestDesigner
from tools import read_requirement


REPORT_DIR = PROJECT_ROOT / "reports"


class AutomotiveAgentManager:

    # Init
    def __init__(self):

        self.requirement_analyst = RequirementAnalyst()
        self.test_designer = TestDesigner()

        REPORT_DIR.mkdir(
            parents=True,
            exist_ok=True
        )

    # Save structured JSON data to a file in the reports directory.
    def save_json(self, filename: str, data: dict):

        output_path = REPORT_DIR / filename

        output_path.write_text(
            json.dumps(
                data,
                indent=4,
                ensure_ascii=False
            ),
            encoding="utf-8"
        )

        print(f"[Manager] Saved: {output_path}")

    # Run the complete requirement analysis and test design workflow for a given requirement file.
    def run_requirement_workflow(
        self,
        requirement_filename: str
    ):

        print("\n" + "=" * 60)
        print(" AUTOMOTIVE MULTI-AGENT WORKFLOW")
        print("=" * 60)

        # STEP 1: Read requirement
        print("\n[Manager] Step 1: Reading requirement...")

        requirement_text = read_requirement(
            requirement_filename
        )

        if requirement_text.startswith("Error:"):
            raise RuntimeError(requirement_text)

        # STEP 2: Requirement Analysis
        print("\n[Manager] Step 2: Requirement Analysis...")

        analysis = self.requirement_analyst.analyze(
            requirement_text
        )

        self.save_json(
            "requirement_analysis.json",
            analysis
        )

        # STEP 3: Test Design
        print("\n[Manager] Step 3: Test Design...")

        test_design = self.test_designer.design(
            analysis
        )

        self.save_json(
            "test_design.json",
            test_design
        )
        
        self.generate_markdown_report(
            analysis,
            test_design
        )

        # STEP 4: Summary
        print("\n" + "=" * 60)
        print(" WORKFLOW COMPLETED")
        print("=" * 60)

        print(
            f"Requirement: {analysis['requirement_id']}"
        )

        print(
            f"Test cases generated: "
            f"{test_design['total_test_cases']}"
        )

        print(
            f"Ambiguities found: "
            f"{len(analysis['ambiguities'])}"
        )

        print(
            "\nReports are available in the reports directory."
        )

        return {
            "analysis": analysis,
            "test_design": test_design
        }



    def generate_markdown_report(
        self,
        analysis: dict,
        test_design: dict
    ):

        lines = [
            "# Automotive Test Design Report",
            "",
            f"**Requirement:** {analysis['requirement_id']}",
            "",
            "## 1. Requirement Summary",
            "",
            analysis["requirement_summary"],
            "",
            "## 2. Diagnostic Information",
            "",
        ]

        diagnostic = analysis["diagnostic_information"]

        for key, value in diagnostic.items():
            lines.append(
                f"- **{key}:** {value}"
            )

        lines.extend([
            "",
            "## 3. Requirement Ambiguities",
            ""
        ])

        for item in analysis["ambiguities"]:
            lines.append(f"- {item}")

        lines.extend([
            "",
            "## 4. Generated Test Cases",
            "",
            f"Total: {test_design['total_test_cases']}",
            ""
        ])

        for tc in test_design["test_cases"]:

            lines.extend([
                f"### {tc['test_case_id']} - {tc['title']}",
                "",
                f"- **Type:** {tc['test_type']}",
                f"- **Priority:** {tc['priority']}",
                f"- **Objective:** {tc['objective']}",
                f"- **Requirement:** {tc['requirement_reference']}",
                "",
                "**Preconditions:**"
            ])

            for item in tc["preconditions"]:
                lines.append(f"- {item}")

            lines.extend([
                "",
                "**Test Steps:**"
            ])

            for index, step in enumerate(
                tc["test_steps"], start=1
            ):
                lines.append(f"{index}. {step}")

            lines.extend([
                "",
                "**Expected Results:**"
            ])

            for item in tc["expected_results"]:
                lines.append(f"- {item}")

            lines.append("")

            if tc["specification_gaps"]:
                lines.append("**Specification Gaps:**")

                for gap in tc["specification_gaps"]:
                    lines.append(f"- {gap}")

                lines.append("")

        output_path = REPORT_DIR / "TEST_DESIGN_REPORT.md"

        output_path.write_text(
            "\n".join(lines),
            encoding="utf-8"
        )

        print(
            f"[Manager] Markdown report saved: {output_path}"
        )


if __name__ == "__main__":

    manager = AutomotiveAgentManager()

    manager.run_requirement_workflow(
        "REQ_UDS_001.md"
    )
