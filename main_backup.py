from tool_checker import check_all_tools


def display_results(results):
    print("\n========== eSim ToolGuard ==========")
    print("\nTool Detection Results")
    print("-" * 80)

    print("{:<15} {:<15} {:<50}".format(
        "TOOL", "STATUS", "VERSION"
    ))

    print("-" * 80)

    for result in results:
        print("{:<15} {:<15} {:<50}".format(
            result["name"],
            result["status"],
            result["version"] or "N/A"
        ))

    print("-" * 80)


def main():
    results = check_all_tools()
    display_results(results)


if __name__ == "__main__":
    main()