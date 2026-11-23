import platform
from datetime import datetime


def generate_health_report(results):
    os_name = platform.system()
    os_release = platform.release()
    scan_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    total_tools = len(results)

    installed = sum(1 for r in results if r["status"] == "INSTALLED")
    missing = sum(1 for r in results if r["status"] == "MISSING")
    failed = sum(1 for r in results if r["status"] == "CHECK_FAILED")
    unsupported = sum(1 for r in results if r["status"] == "UNSUPPORTED")

    print("\n========== eSim ToolGuard – HEALTH REPORT ==========")

    print("Operating System:", os_name, os_release)
    print("Scan Time:", scan_time)
    print("Total Configured Tools:", total_tools)

    print("\nTool Details")
    print("-" * 90)

    print("{:<15} {:<15} {:<30} {:<25}".format(
        "NAME", "STATUS", "VERSION", "PATH"
    ))

    print("-" * 90)

    for tool in results:
        print("{:<15} {:<15} {:<30} {:<25}".format(
            tool["name"],
            tool["status"],
            tool["version"] or "N/A",
            tool["path"] or "N/A"
        ))

    print("-" * 90)

    print("\nTotals:")
    print("Installed:", installed)
    print("Missing:", missing)
    print("Check Failed:", failed)
    print("Unsupported:", unsupported)

    print("\nRecommended Next Actions:")

    for tool in results:
        if tool["status"] == "MISSING":
            print("-", tool["name"], ": Review installation options for this OS.")

        elif tool["status"] == "CHECK_FAILED":
            print("-", tool["name"], ": Review version command, permissions or compatibility.")

        elif tool["status"] == "UNSUPPORTED":
            print("-", tool["name"], ": No detection or installation method is configured for this OS.")

    if missing == 0 and failed == 0 and unsupported == 0:
        print("All configured tools passed their checks.")