
from pathlib import Path
import json


# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parent
REQUIREMENTS_DIR = PROJECT_ROOT / "workspace" / "requirements"


def get_project_overview() -> str:
    """
    Get an overview of the Automotive AI Agent project.

    Returns:
        Project information and current development scope.
    """
    overview = {
        "project_name": "Automotive AI Agent Engineering Platform",
        "current_day": 1,
        "llm": "Ollama + Qwen3 4B",
        "development_language": "Python",
        "automotive_domain": [
            "UDS",
            "CAN",
            "CAPL",
            "HIL Testing",
            "Unit Testing"
        ],
        "current_objective": (
            "Build a local AI Agent that can analyze "
            "automotive requirements and use Python tools."
        )
    }

    return json.dumps(overview, indent=2)


def list_requirement_files() -> str:
    """
    List all available automotive requirement files.

    Returns:
        A JSON list of requirement filenames.
    """
    if not REQUIREMENTS_DIR.exists():
        return "Requirement directory does not exist."

    files = [
        file.name
        for file in REQUIREMENTS_DIR.iterdir()
        if file.is_file()
        and file.suffix.lower() in [".md", ".txt"]
    ]

    return json.dumps(files, indent=2)


def read_requirement(filename: str) -> str:
    """
    Read an automotive requirement file.

    Args:
        filename: Name of the requirement file.

    Returns:
        Requirement file content.
    """
    # Prevent directory traversal
    if Path(filename).name != filename:
        return "Error: Invalid filename."

    if Path(filename).suffix.lower() not in [".md", ".txt"]:
        return "Error: Unsupported file format."

    file_path = REQUIREMENTS_DIR / filename

    if not file_path.is_file():
        return f"Error: File not found: {filename}"

    return file_path.read_text(encoding="utf-8")


# Registry of available Python tools
AVAILABLE_TOOLS = {
    "get_project_overview": get_project_overview,
    "list_requirement_files": list_requirement_files,
    "read_requirement": read_requirement
}
