\# eSim ToolGuard

\## Environment Health \& Safe Setup Manager



\*\*FOSSEE Winter Internship 2026 – Task 5\*\*



\*\*Author:\*\* J. Nitheeshwaran  

\*\*Date:\*\* 22 November 2026  

\*\*Programming Language:\*\* Python  

\*\*Platform:\*\* Windows 10

\*\*Interface:\*\* Command Line Interface (CLI)



\---



\## 1. Abstract



eSim ToolGuard is a Python-based application developed to simplify the management of external tools required for the eSim environment. It detects installed and missing tools, checks tool versions, generates dependency health reports, supports controlled software installation, and records application activities through logging.



The application provides a command-line interface that allows users to perform these operations through a simple menu.



\## 2. Problem Statement



Setting up an environment for electronic design automation software may require multiple external tools. Manually checking whether these tools are installed, verifying their versions, and installing missing dependencies can be inconvenient and time-consuming.



eSim ToolGuard addresses this problem by providing a centralized solution for tool detection, dependency checking, installation management, and activity logging.



\## 3. Objectives



\- Detect the availability of configured external tools.

\- Retrieve installed tool versions and executable paths.

\- Identify missing or unsupported tools.

\- Generate dependency health reports.

\- Provide controlled installation with user confirmation.

\- Maintain logs of important application activities.

\- Handle errors and invalid user inputs safely.



\## 4. Scope and Limitations



\### Scope



The current implementation focuses on:



\- Windows-based execution.

\- Python-based command-line application.

\- Tool configuration through JSON.

\- Tool detection and version checking.

\- Dependency health reporting.

\- Installation through winget.

\- Application activity logging.



\### Limitations



\- The current configuration supports a limited number of tools.

\- Installation depends on winget availability and valid package identifiers.

\- Tool detection depends on executable commands being accessible through the system PATH.

\- The application does not currently provide a graphical interface.

\- The application has been developed and tested on Windows 10.

\- Linux and macOS support has not been implemented or tested.



\## 5. Requirements Mapping



| Requirement | Implementation |

|---|---|

| Tool detection | `tool\_checker.py` |

| Version checking | `tool\_checker.py` |

| Tool configuration | `config/tools.json` |

| Dependency health report | `dependency\_checker.py` |

| Safe installation | `installer.py` |

| Command-line interface | `main.py` |

| Activity logging | `logger\_setup.py` |

| Testing evidence | `docs/screenshots/` |



\## 6. System Architecture



The application follows a modular architecture.



```text

&#x20;            User

&#x20;             |

&#x20;             v

&#x20;          main.py

&#x20;             |

&#x20;    +--------+---------+

&#x20;    |        |         |

&#x20;    v        v         v

Tool       Dependency  Installer

Checker    Checker     Module

&#x20;    |        |         |

&#x20;    +--------+---------+

&#x20;             |

&#x20;             v

&#x20;        Logger Module

&#x20;             |

&#x20;             v

&#x20;         Log Files

```



The main module manages user interaction and calls the appropriate modules based on the selected menu option.



\## 7. Module Descriptions



\### 7.1 main.py



\- Provides the main application menu.

\- Accepts user selections.

\- Calls the required functions from other modules.

\- Handles invalid menu selections.

\- Controls application execution.



\### 7.2 tool\_checker.py



\- Loads tool details from the JSON configuration.

\- Checks whether tool executables are available.

\- Retrieves tool versions.

\- Handles command execution errors and timeouts.

\- Returns tool detection results.



\### 7.3 dependency\_checker.py



\- Generates the dependency health report.

\- Identifies the status of configured tools.

\- Displays tool information and recommended actions.



\### 7.4 installer.py



\- Handles tool installation requests.

\- Checks package manager availability.

\- Displays installation commands.

\- Requests user confirmation before proceeding.

\- Handles installation results and errors.



\### 7.5 logger\_setup.py



\- Configures application logging.

\- Records important application events.

\- Maintains activity information in log files.



\## 8. Workflow



1\. The user starts the application using `python main.py`.

2\. The main menu is displayed.

3\. The user selects an operation.

4\. The application loads the configured tools.

5\. The corresponding module performs the requested operation.

6\. Results are displayed in the terminal.

7\. Important events are recorded in the log file.

8\. The user can continue using the menu or exit.



\## 9. Implementation Details



The project is implemented using Python and its standard libraries.



| Library | Purpose |

|---|---|

| `os` | Operating system information and operations |

| `json` | Reading tool configuration |

| `shutil` | Checking executable availability |

| `subprocess` | Executing external commands |

| `logging` | Recording application events |



The configuration file `config/tools.json` currently contains jq, Python, and Git.



The application uses subprocess execution to check tool versions and perform supported installation operations.



\## 10. Testing and Evidence



The application was tested using different scenarios to verify its functionality, error handling, and installation workflow.



The following test scenarios were performed:



\- Application startup and menu navigation.

\- Installed tool detection.

\- Tool version checking.

\- Missing tool detection.

\- Invalid tool selection handling.

\- Invalid JSON configuration handling.

\- Installation confirmation.

\- Installation cancellation.

\- Installation result handling.

\- Failed installation handling.

\- Activity log generation and viewing.



Screenshots of the testing process are maintained in `docs/screenshots/`.



The collected evidence includes:



\- `01\_main\_menu.png`

\- `02\_tool\_scan.png`

\- `03\_version\_check.png`

\- `04\_missing\_dependency.png`

\- `05\_install\_confirmation.png`

\- `06\_install\_result.png`

\- `07\_activity\_log.png`

\- `08\_jq\_install\_confirmation.png`

\- `09\_invalid\_json\_handling.png`

\- `10\_installation\_cancelled.png`

\- `11\_failed\_installation.png`



\## 11. Results



The eSim ToolGuard application was developed as a menu-driven Python command-line tool for managing external dependencies required for the eSim environment.



The application supports the detection and version checking of configured tools, including Python, Git, and jq.



The dependency health report provides information about installed and missing tools, along with recommended actions.



The installation module implements a confirmation-based workflow using Windows Package Manager (winget). The application also records important operations and errors through its logging module.



Testing covered application startup, tool detection, version checking, missing tool handling, installation confirmation and cancellation, error handling, and activity log generation.



The project demonstrates a modular approach to external tool management and helps simplify environment setup and dependency monitoring.



\## 12. Future Enhancements



\- Add support for Linux and macOS.

\- Support additional package managers.

\- Expand the list of configurable external tools.

\- Introduce a graphical user interface.

\- Improve dependency analysis and reporting.

\- Add automated testing for additional scenarios.



\## 13. Conclusion



eSim ToolGuard demonstrates a modular approach to external tool management for the eSim environment. It combines tool detection, version checking, dependency health reporting, controlled installation, and logging in a single Python application.



The project helps reduce manual environment-checking effort and provides a foundation for future improvements.



\## 14. References



1\. Python Documentation – https://docs.python.org/3/

2\. Microsoft WinGet Documentation – https://learn.microsoft.com/windows/package-manager/winget/

3\. FOSSEE – https://fossee.in/

4\. eSim Project – https://esim.fossee.in/

