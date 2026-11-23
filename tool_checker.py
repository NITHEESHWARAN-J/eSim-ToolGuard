
import json
import shutil
import subprocess
from pathlib import Path


CONFIG_PATH = Path(__file__).parent / "config" / "tools.json"


def load_tools():
    try:
        with open(CONFIG_PATH, "r", encoding="utf-8") as file:
            config = json.load(file)

        return config["tools"]

    except json.JSONDecodeError:
        print("Error: Invalid JSON configuration file.")
        return []

def check_tool(tool):
    name = tool["name"]
    command = tool["command"]
    version_args = tool["version_args"]

    executable_path = shutil.which(command)

    if executable_path is None:
        return {
            "name": name,
            "status": "MISSING",
            "path": None,
            "version": None,
            "error": "Command not found on PATH"
        }

    try:
        result = subprocess.run(
            [executable_path] + version_args,
            capture_output=True,
            text=True,
            timeout=5
        )

        if result.returncode == 0:
            version_output = result.stdout.strip()

            if not version_output:
                version_output = result.stderr.strip()

            return {
                "name": name,
                "status": "INSTALLED",
                "path": executable_path,
                "version": version_output,
                "error": None
            }

        return {
            "name": name,
            "status": "CHECK_FAILED",
            "path": executable_path,
            "version": None,
            "error": result.stderr.strip() or "Version command failed"
        }

    except subprocess.TimeoutExpired:
        return {
            "name": name,
            "status": "CHECK_FAILED",
            "path": executable_path,
            "version": None,
            "error": "Version command timed out"
        }

    except OSError as error:
        return {
            "name": name,
            "status": "CHECK_FAILED",
            "path": executable_path,
            "version": None,
            "error": str(error)
        }


def check_all_tools():
    tools = load_tools()
    results = []

    for tool in tools:
        results.append(check_tool(tool))

    return results
