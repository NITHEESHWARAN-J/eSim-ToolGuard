
import shutil
import subprocess
import platform
import logging

from tool_checker import check_tool, load_tools


logger = logging.getLogger("eSim_ToolGuard")


def check_supported_os():
    """Check whether the operating system supports installation."""
    return platform.system() == "Windows"


def check_package_manager():
    """Check whether winget is available."""
    return shutil.which("winget")


def check_tool_installed(tool):
    """Check the installation status of a tool."""
    return check_tool(tool)


def build_install_command(tool):
    """Build a validated winget installation command."""
    package_id = tool.get("package_id")

    if not package_id:
        return None

    if tool.get("package_manager") != "winget":
        return None

    configured_tools = load_tools()

    if not any(
        configured_tool.get("package_id") == package_id
        and configured_tool.get("package_manager") == "winget"
        for configured_tool in configured_tools
    ):
        return None

    if not check_package_manager():
        return None

    return [
        "winget",
        "install",
        "--id",
        package_id,
        "--exact"
    ]


def confirm_installation(command):
    """Display the command and request user confirmation."""
    print("\nInstallation command:")
    print(" ".join(command))

    choice = input("Do you want to continue? (Y/N): ").strip().lower()

    return choice == "y"


def execute_installation(command):
    """Execute the approved installation command safely."""
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=300
        )

        return {
            "return_code": result.returncode,
            "stdout": result.stdout,
            "stderr": result.stderr
        }

    except subprocess.TimeoutExpired:
        return {
            "return_code": -1,
            "stdout": "",
            "stderr": "Installation timed out."
        }

    except (OSError, subprocess.SubprocessError) as error:
        return {
            "return_code": -1,
            "stdout": "",
            "stderr": str(error)
        }


def verify_installation(tool):
    """Verify installation by checking the tool again."""
    result = check_tool_installed(tool)

    if result["status"] == "INSTALLED":
        print("\nInstallation verification: SUCCESS")
        print("Detected version:", result["version"])
    else:
        print("\nInstallation verification: FAILED")
        print("Status:", result["status"])

    return result


def install_tool(tool):
    """Perform the safe installation workflow."""
    if not check_supported_os():
        print("\nInstallation is supported only on Windows.")
        logger.warning("Installation rejected: Unsupported operating system")
        return

    result = check_tool_installed(tool)

    if result["status"] == "INSTALLED":
        print("\nTool is already installed.")
        print("Version:", result["version"])
        logger.info("Installation skipped: %s is already installed", tool["name"])
        return

    if result["status"] != "MISSING":
        print("\nTool check failed. Installation cannot continue.")
        logger.warning(
            "Installation stopped: %s check status: %s",
            tool["name"],
            result["status"]
        )
        return

    command = build_install_command(tool)

    if command is None:
        print("\nInstallation cannot be started.")
        print("Check package manager and package ID.")
        logger.warning(
            "Installation unavailable for %s: Check package manager and package ID",
            tool["name"]
        )
        return

    logger.info(
        "Installation command selected: %s",
        " ".join(command)
    )

    if not confirm_installation(command):
        print("\nInstallation cancelled.")
        logger.info("User cancelled installation")
        return

    logger.info("Installation execution started: %s", tool["name"])

    result = execute_installation(command)

    print("\nInstallation return code:", result["return_code"])

    if result["stdout"]:
        print(result["stdout"])

    if result["stderr"]:
        print(result["stderr"])

    if result["return_code"] == 0:
        verification = verify_installation(tool)

        if verification["status"] == "INSTALLED":
            logger.info("Installation successful: %s", tool["name"])
        else:
            logger.error(
                "Installation command completed, but verification failed: %s",
                tool["name"]
            )

    else:
        print("\nInstallation failed.")

        logger.error(
            "Installation failed: %s | Return code: %s | Stdout: %s | Stderr: %s",
            tool["name"],
            result["return_code"],
            result["stdout"],
            result["stderr"]
        )
