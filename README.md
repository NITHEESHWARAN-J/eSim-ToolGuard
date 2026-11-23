\# eSim ToolGuard

\## Environment Health \& Safe Setup Manager



\*\*Internship:\*\* FOSSEE Winter Internship 2026  

\*\*Task:\*\* Task 5  

\*\*Author:\*\* J. Nitheeshwaran  

\*\*Programming Language:\*\* Python  

\*\*Interface:\*\* Command Line Interface (CLI)  

\*\*Platform:\*\* Windows



\---



\## 1. Project Overview



eSim ToolGuard is a Python-based command-line application developed to manage and monitor external tools required for the eSim environment.



It helps users identify installed and missing tools, check tool versions, generate dependency health reports, and perform controlled installations.



\## 2. Features



\- Detect installed and missing external tools.

\- Check installed tool versions and executable paths.

\- Generate dependency health reports.

\- Support safe installation through Windows Package Manager (winget).

\- Ask for user confirmation before installation.

\- Maintain application activity logs.

\- Handle invalid inputs and execution errors.



\## 3. Configured Tools



The project currently supports the following configured tools:



| Tool | Command | Package Manager |

|---|---|---|

| jq | `jq` | winget |

| Python | `python` | winget |

| Git | `git` | winget |



Tool details are maintained in `config/tools.json`.



\## 4. Project Structure



```text

eSim\_ToolGuard/

│

├── config/

│   ├── tools.json

│   └── tools\_backup.json

│

├── docs/

│   └── screenshots/

│

├── logs/

├── tests/

│

├── main.py

├── tool\_checker.py

├── dependency\_checker.py

├── installer.py

├── logger\_setup.py

├── requirements.txt

└── README.md

```



\## 5. Requirements



\- Windows operating system

\- Python 3.x

\- Git

\- Windows Package Manager (winget) for supported installations



\## 6. Setup Instructions



\### Step 1: Open Command Prompt



Open Windows Command Prompt (CMD).



\### Step 2: Navigate to the project directory



```cmd

cd /d D:\\eSim\_ToolGuard

```



\### Step 3: Create a virtual environment



```cmd

python -m venv .venv

```



\### Step 4: Activate the virtual environment



```cmd

.venv\\Scripts\\activate

```



\### Step 5: Install dependencies



The current project uses Python standard libraries and does not require additional third-party Python packages.



The `requirements.txt` file is currently empty.



If additional dependencies are introduced in future versions, install them using:



```cmd

pip install -r requirements.txt

```



\## 7. Execution Instructions



After activating the virtual environment, execute the application from the project directory:



```cmd

python main.py

```



\### Application Menu



Select an option by entering its corresponding number:



1\. Scan all tools – Checks all configured tools.

2\. Check one tool – Checks a selected tool.

3\. Show dependency health report – Displays the dependency status report.

4\. Install a tool – Starts the controlled installation process.

5\. View recent activity log – Displays recent application logs.

0\. Exit – Closes the application.



\### Expected Output



When the application starts successfully, it displays the eSim ToolGuard main menu.



During tool scanning, installed tools display their detected versions and executable paths. Missing tools are reported with their corresponding status.



\### Installation Permissions



Installation operations depend on Windows Package Manager (winget) availability, valid package identifiers, network connectivity and any required Windows permission or administrator prompts.



The application requests user confirmation before executing an installation command.



\## 8. Application Menu



The application provides the following menu options:



1\. Scan all tools

2\. Check one tool

3\. Show dependency health report

4\. Install a tool

5\. View recent activity log

0\. Exit



Select the required option and follow the instructions displayed in the terminal.



\## 9. Configuration



The `config/tools.json` file stores the configured tool details, including:



\- Tool name

\- Executable command

\- Version arguments

\- Package manager

\- Package identifier



Additional tools can be configured by updating this JSON file with valid tool information.



\## 10. Logging



Application activities are recorded in the `logs` directory.



The log records important events such as tool detection, missing tools, installation activities, and errors.



\## 11. Testing



The project was tested for important application scenarios, including:



\- Application startup and menu navigation

\- Installed tool detection

\- Missing tool detection

\- Version checking

\- Invalid tool selection

\- Installation confirmation and cancellation

\- Installation success and failure handling

\- Activity log generation



Screenshots of the application and testing evidence are available in `docs/screenshots/`.



\## 12. Limitations



\- The current configuration contains a limited set of tools.

\- Installation support depends on the availability of winget.

\- Tool detection depends on executable commands being accessible through the system PATH.

\- The application currently uses a command-line interface.



\## 13. Future Enhancements



\- Support additional operating systems.

\- Add more external tools and package managers.

\- Introduce a graphical user interface.

\- Improve dependency analysis and reporting.

\- Support more configurable installation methods.



\## 14. Conclusion



eSim ToolGuard provides a centralized approach to checking external tool availability, monitoring dependency health, and managing installations. It reduces manual effort and improves the reliability of environment setup through automated checks and activity logging.

