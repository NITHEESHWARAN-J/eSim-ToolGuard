
import os

from tool_checker import check_all_tools, check_tool, load_tools
from dependency_checker import generate_health_report
from installer import install_tool
from logger_setup import setup_logger


def display_results(results):
    print("\n========== eSim ToolGuard ==========")
    print("\nTool Detection Results")
    print("-" * 90)

    print("{:<15} {:<15} {:<35} {:<20}".format(
        "TOOL", "STATUS", "VERSION", "PATH"
    ))

    print("-" * 90)

    for result in results:
        print("{:<15} {:<15} {:<35} {:<20}".format(
            result["name"],
            result["status"],
            result["version"] or "N/A",
            result["path"] or "N/A"
        ))

        if result.get("error"):
            print("  Message:", result["error"])

    print("-" * 90)


def display_menu():
    print("\n==================================================")
    print("                 eSim TOOLGUARD")
    print("==================================================")
    print("1. Scan all tools")
    print("2. Check one tool")
    print("3. Show dependency health report")
    print("4. Install a tool")
    print("5. View recent activity log")
    print("0. Exit")
    print("--------------------------------------------------")


def get_tools():
    try:
        tools = load_tools()

        if not tools:
            print("No tools available in the configuration.")
            return []

        return tools

    except FileNotFoundError:
        print("Configuration file is missing.")
        print("Restore config/tools.json or recreate it.")

    except OSError as error:
        print("Unable to read configuration:", error)

    return []


def scan_all_tools(logger):
    logger.info("Tool scan started")

    try:
        results = check_all_tools()

        if not results:
            print("No tool results available.")
            return

        display_results(results)

        for result in results:
            if result["status"] == "INSTALLED":
                logger.info("%s detected", result["name"])
            elif result["status"] == "MISSING":
                logger.warning("%s not found", result["name"])
            else:
                logger.warning(
                    "%s check status: %s",
                    result["name"],
                    result["status"]
                )

        logger.info("Tool scan completed")

    except (FileNotFoundError, OSError) as error:
        print("Unable to scan tools:", error)
        logger.error("Tool scan failed: %s", error)


def check_one_tool(logger):
    tools = get_tools()

    if not tools:
        return

    print("\nConfigured Tools:")

    for index, tool in enumerate(tools, start=1):
        print(index, ".", tool["name"])

    choice = input("Enter tool number: ").strip()

    if not choice.isdigit() or not (1 <= int(choice) <= len(tools)):
        print("Invalid tool selection.")
        return

    selected_tool = tools[int(choice) - 1]

    try:
        result = check_tool(selected_tool)
        display_results([result])

        logger.info(
            "Individual tool check completed: %s - %s",
            result["name"],
            result["status"]
        )

    except OSError as error:
        print("Unable to check tool:", error)
        logger.error("Individual tool check failed: %s", error)


def show_health_report(logger):
    logger.info("Health report requested")

    try:
        results = check_all_tools()

        if not results:
            print("No tool results available.")
            return

        generate_health_report(results)
        logger.info("Health report generated")

    except (FileNotFoundError, OSError) as error:
        print("Unable to generate health report:", error)
        logger.error("Health report failed: %s", error)


def install_selected_tool(logger):
    tools = get_tools()

    if not tools:
        return

    print("\nConfigured Tools:")

    for index, tool in enumerate(tools, start=1):
        print(index, ".", tool["name"])

    choice = input("Enter tool number to install: ").strip()

    if not choice.isdigit() or not (1 <= int(choice) <= len(tools)):
        print("Invalid tool selection.")
        return

    selected_tool = tools[int(choice) - 1]

    logger.info("Installation selected: %s", selected_tool["name"])

    try:
        install_tool(selected_tool)

    except (OSError, KeyError, ValueError) as error:
        print("Installation error:", error)
        logger.error("Installation failed: %s", error)


def view_recent_log():
    log_file = os.path.join("logs", "toolguard.log")

    try:
        if not os.path.exists(log_file):
            print("Activity log is not available yet.")
            return

        with open(log_file, "r", encoding="utf-8") as file:
            lines = file.readlines()

        print("\n========== RECENT ACTIVITY LOG ==========")

        if not lines:
            print("Log file is empty.")
            return

        for line in lines[-20:]:
            print(line.rstrip())

        print("=========================================")

    except OSError as error:
        print("Unable to read activity log:", error)
        print("Please check the logs folder and file permissions.")


def main():
    logger = setup_logger()

    logger.info("Application started")

    print("\neSim ToolGuard started.")

    while True:
        display_menu()

        choice = input("Enter choice: ").strip()

        try:
            if choice == "1":
                scan_all_tools(logger)

            elif choice == "2":
                check_one_tool(logger)

            elif choice == "3":
                show_health_report(logger)

            elif choice == "4":
                install_selected_tool(logger)

            elif choice == "5":
                view_recent_log()

            elif choice == "0":
                logger.info("Application exited")
                print("\nExiting eSim ToolGuard. Goodbye!")
                break

            else:
                print("\nInvalid choice. Please enter a number from 0 to 5.")
                logger.warning("Invalid menu choice: %s", choice)

        except (KeyboardInterrupt, EOFError):
            logger.info("Application interrupted by user")
            print("\nApplication closed.")
            break

        except Exception as error:
            logger.exception("Unexpected application error")
            print("\nAn unexpected error occurred:", error)


if __name__ == "__main__":
    main()
