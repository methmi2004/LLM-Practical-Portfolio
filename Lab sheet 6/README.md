

\---



\## 1. Project Overview



This project implements an AI-powered assistant using \*\*Python, LangChain, and Ollama\*\*.



The AI agent uses the locally running Llama 3.2 3B language model to understand user requests and select appropriate tools to perform different tasks.



Instead of only generating text responses, the agent can interact with Windows applications, perform calculations, search files, create text files, retrieve date and time information, and display computer specifications.



The project demonstrates how Large Language Models (LLMs) can use external tools to perform real-world tasks.



\## 2. Technologies Used



| Technology | Purpose |

|---|---|

| Python | Main programming language |

| Ollama | Runs the local language model |

| Llama 3.2 3B | Local AI language model |

| LangChain | AI agent and tool integration |

| PyAutoGUI | Keyboard automation |

| PyGetWindow | Windows application management |

| Tkinter | Clipboard operations |

| Psutil | System memory information |

| pathlib | File and directory management |

| Subprocess | Launch Windows applications |



\## 3. Project Features



The AI agent supports six tools:



\### 1. Calculator Tool



\- Opens Windows Calculator.

\- Accepts mathematical expressions.

\- Automatically enters the expression.

\- Performs the calculation.

\- Retrieves the displayed result using the clipboard.



Example:



User:

Calculate 25 \* 4



Expected result:

The answer is 100.



\### 2. Date and Time Tool



\- Retrieves the current system date.

\- Retrieves the current system time.

\- Displays the result in a readable format.



Example:



User:

What is the date today?



Expected result:

Date: YYYY-MM-DD, Time: HH:MM:SS



\### 3. Notepad Tool



\- Opens Windows Notepad.

\- Copies the user-provided text to the clipboard.

\- Automatically pastes the text into Notepad.



Example:



User:

Open Notepad and write Hello Students.



Expected result:

Notepad opens and displays:



Hello Students



\### 4. File Search Tool



\- Searches for files in a specified directory.

\- Supports file names and extensions.

\- Searches subdirectories recursively.

\- Displays up to 100 matching files.



Example:



User:

Find all PDF files in D:\\MSC AI



Expected result:

Displays the matching PDF files found in the specified directory.



\### 5. File Creation Tool



\- Creates a text file in a specified directory.

\- Accepts a filename and file content.

\- Automatically creates the directory if it does not exist.

\- Prevents overwriting existing files.

\- Supports only `.txt` files.



Example:



User:

Create a file called test.txt in D:\\MSC AI with Hello World.



Expected result:

Creates:



D:\\MSC AI\\test.txt



File content:



Hello World



\### 6. System Information Tool



Retrieves the following computer specifications:



\- Operating system

\- Operating system version

\- Processor information

\- Total RAM

\- Available RAM



Example:



User:

Show my computer specifications.



Expected result:

Displays the computer's system information.



\---



\## 4. Project Requirements



Before running the project, ensure that the following software is installed:



1\. Python 3.10 or later.

2\. Ollama.

3\. Visual Studio Code or another Python IDE.

4\. Windows operating system.

5\. Llama 3.2 3B model.



The Calculator and Notepad automation features are specifically designed for Windows.



\## 5. Install Ollama



Download and install Ollama from:



https://ollama.com/download



After installation, open PowerShell or the terminal.



Download the required model:



```bash

ollama pull llama3.2:3b

```



Check whether the model is available:



```bash

ollama list

```



The output should include:



```text

llama3.2:3b

```



Run Ollama:



```bash

ollama serve

```



If Ollama is already running as a background service, this command is not necessary.



\## 6. Project Setup



\### Step 1: Create a Project Folder



Create a folder for the project.



Example:



```text

Calculator-Agent/

```



\### Step 2: Open the Project



Open the project folder using Visual Studio Code.



\### Step 3: Create the Python File



Create a Python file named:



```text

calculator\_agent.py

```



Copy the complete calculator agent source code into this file.



\### Step 4: Create a Virtual Environment (Recommended)



Run:



```bash

python -m venv rag\_env

```



Activate the environment in Windows PowerShell:



```powershell

.\\rag\_env\\Scripts\\Activate.ps1

```



Alternatively, use Command Prompt:



```cmd

rag\_env\\Scripts\\activate.bat

```



\### Step 5: Install Required Libraries



Run the following command:



```bash

pip install -U langchain langchain-ollama pyautogui pygetwindow psutil

```



Tkinter is normally included with standard Windows Python installations.



If Tkinter is unavailable, install a Python distribution that includes Tcl/Tk support.



\### Step 6: Verify Installation



Run:



```bash

pip show langchain

pip show langchain-ollama

pip show pyautogui

pip show pygetwindow

pip show psutil

```



\## 7. Project Structure



The project directory should look like this:



```text

Calculator-Agent/

│

├── rag\_env/

│

├── calculator\_agent.py

│

├── README.md

│

└── requirements.txt

```



The virtual environment should not be uploaded to GitHub.



\## 8. Requirements File



Create a file named `requirements.txt` containing:



```text

langchain

langchain-ollama

pyautogui

pygetwindow

psutil

```



Install all dependencies using:



```bash

pip install -r requirements.txt

```



Note: Tkinter is provided by the Python installation and is not installed through this requirements file.



\## 9. How to Run the Project



Follow these steps to execute the AI agent.



\### Step 1: Open the Project Folder



Open the Calculator-Agent folder in Visual Studio Code.



\### Step 2: Activate the Virtual Environment



```powershell

.\\rag\_env\\Scripts\\Activate.ps1

```



\### Step 3: Check Ollama



```bash

ollama list

```



Make sure `llama3.2:3b` is available.



\### Step 4: Run the Python Program



```bash

python calculator\_agent.py

```



\### Step 5: Interact with the AI Agent



The terminal displays:



```text

===================================

&#x20;      INTELLIGENT AI AGENT

===================================



Available tools:

1\. Calculator

2\. Date and Time

3\. Notepad

4\. File Search

5\. File Creation

6\. System Information



Type 'exit' to stop the agent.



Enter your request:

```



Enter a request and the AI agent will select the appropriate tool.



To stop the application, enter:



```text

exit

```



\---



\## 10. Testing the AI Agent



The following test cases are based on the Multiple Tools Exercise in the PUSL 3205 Lab Sheet 6.



| No. | Test Query | Expected Output |

|---|---|---|

| 1 | Calculate 25 \* 4 | Calculator returns 100 |

| 2 | What is the date today? | Displays current date and time |

| 3 | Open Notepad and write Hello Students | Opens Notepad and writes the text |

| 4 | Find all PDF files in D:\\MSC AI | Displays matching PDF files |

| 5 | Create a file called test.txt in D:\\MSC AI with Hello World | Creates test.txt containing Hello World |

| 6 | Show my computer specifications | Displays operating system, processor and RAM |



\### Additional Test Queries



The following queries can also be used to test the tools.



\*\*Calculator:\*\*



```text

Calculate 150 + 250

```



```text

Calculate 100 / 5

```



\*\*Date and Time:\*\*



```text

Tell me the current date and time.

```



\*\*Notepad:\*\*



```text

Open Notepad and write Welcome to PUSL 3205.

```



\*\*File Search:\*\*



```text

Find all TXT files in C:\\Users

```



\*\*File Creation:\*\*



```text

Create a file called notes.txt in D:\\MSC AI with AI Agent Project.

```



\*\*System Information:\*\*



```text

Show my computer specifications.

```



\---



\## 11. How the AI Agent Works



The project follows a tool-using AI agent architecture.



1\. The user enters a request through the terminal.

2\. The request is passed to the LangChain agent.

3\. The Llama 3.2 3B model interprets the request.

4\. The agent identifies the appropriate tool.

5\. The selected tool executes the requested operation.

6\. The tool returns its result to the agent.

7\. The AI agent provides a response to the user.



\### Agent Architecture



```text

&#x20;         USER

&#x20;           |

&#x20;           v

&#x20;     User Request

&#x20;           |

&#x20;           v

&#x20;    LangChain Agent

&#x20;           |

&#x20;           v

&#x20;     Ollama LLM

&#x20;    Llama 3.2 3B

&#x20;           |

&#x20;           v

&#x20;     Tool Selection

&#x20;           |

&#x20;  +--------+---------+---------+

&#x20;  |        |         |         |

&#x20;  v        v         v         v

Calculator Date/Time Notepad  File Search

&#x20;  |        |         |         |

&#x20;  +--------+---------+---------+

&#x20;           |

&#x20;      +----+----+

&#x20;      |         |

&#x20;      v         v

&#x20;File Creation System Info

&#x20;      |         |

&#x20;      +----+----+

&#x20;           |

&#x20;           v

&#x20;      Tool Results

&#x20;           |

&#x20;           v

&#x20;      AI Response

&#x20;           |

&#x20;           v

&#x20;          USER

```



\## 12. Important Notes and Limitations



\- This project is designed for Windows.

\- Ollama must be installed and the required model must be available.

\- An internet connection is required for initial software and model downloads, but normal inference runs locally.

\- Windows Calculator and Notepad must be accessible.

\- PyAutoGUI requires access to the desktop and keyboard.

\- The Calculator tool depends on Windows Calculator keyboard automation and clipboard behavior.

\- File search requires a valid directory and appropriate access permissions.

\- File creation does not overwrite existing files.

\- Only `.txt` files can be created using the file creation tool.

\- The file search tool returns a maximum of 100 matching files.

\- The system information tool retrieves information from the computer running the Python program.



\*\*Security considerations:\*\*



\- Run the program only in directories where you have permission to access or create files.

\- Do not use untrusted input to automate sensitive desktop operations.

\- Review file paths and content before creating files.

\- The mathematical expression validator restricts calculator input to basic arithmetic characters; it does not evaluate expressions using Python.



\## 13. Troubleshooting



\### Problem 1: Model Not Found



Error:



```text

model not found

```



Solution:



```bash

ollama pull llama3.2:3b

```



\### Problem 2: Ollama Connection Error



Error:



```text

Connection refused

```



Solution:



Start Ollama:



```bash

ollama serve

```



Check that Ollama is accessible at:



```text

http://localhost:11434

```



\### Problem 3: Module Not Found



Error:



```text

ModuleNotFoundError

```



Solution:



Install the required libraries:



```bash

pip install -r requirements.txt

```



\### Problem 4: Calculator Window Not Found



Possible causes:



\- Windows Calculator did not open.

\- Calculator is still loading.

\- The window title could not be detected.



Solution:



Check that Windows Calculator is installed and accessible. Try increasing the waiting time in the Python code.



\### Problem 5: Clipboard Error



Possible causes:



\- Calculator did not copy the result.

\- Clipboard access failed.

\- The Calculator interface behaves differently on the installed Windows version.



Solution:



Check that the Calculator window is active and that clipboard access is working.



\### Problem 6: Directory Does Not Exist



Error:



```text

The specified directory does not exist.

```



Solution:



Check the directory path and make sure it is correct.



Example:



```text

D:\\MSC AI

```



\### Problem 7: Permission Error



Solution:



Use a directory where your Windows account has the necessary permissions.



\---



\## 14. Expected Outcome



After successfully running the project, the user will have an AI-powered assistant capable of performing six different operations using external tools.



The project demonstrates:



\- Local Large Language Model integration.

\- LangChain agent development.

\- Tool creation using the `@tool` decorator.

\- Multiple tool registration.

\- AI-based tool selection.

\- Windows application automation.

\- File and directory operations.

\- System information retrieval.

\- Interactive AI agent execution.



\## 15. Future Improvements



The project can be extended with additional features:



1\. Add SQLite-based conversational memory.

2\. Integrate a Retrieval-Augmented Generation (RAG) system.

3\. Add Google Calendar integration.

4\. Add Google Sheets and Google Docs integration.

5\. Add Gmail notification functionality.

6\. Develop a graphical user interface.

7\. Add more advanced mathematical operations.



These improvements can be explored in the subsequent sections of the PUSL 3205 laboratory work.



\---



\## 16. Author and Course Information



\*\*Course:\*\* PUSL 3205 – Large Language Models and Generative AI



\*\*Project:\*\* Building a Tool-Using AI Agent with Ollama



\*\*Part:\*\* Part A – Calculator Agent



\*\*Exercise:\*\* Expand with Multiple Tools



\*\*Language:\*\* Python



\*\*LLM:\*\* Llama 3.2 3B



\*\*Framework:\*\* LangChain



\*\*Local Model Runtime:\*\* Ollama



\---



\## 17. Conclusion



This project successfully demonstrates how to build a tool-using AI agent with a locally hosted Large Language Model.



By integrating LangChain with Ollama, the system can understand natural language requests and select appropriate external tools to perform tasks.



The six implemented tools extend the capabilities of a basic conversational AI assistant by allowing it to interact with Windows applications, perform calculations, manage files, retrieve date and time information, and display computer specifications.



This provides a foundation for developing more advanced intelligent AI agents with memory, RAG, and workflow automation capabilities.



