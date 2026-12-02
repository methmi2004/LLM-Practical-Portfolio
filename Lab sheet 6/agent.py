
# ==========================================
# PUSL 3205 - Building a Calculator Agent
# Part A - Calculator Agent
# Exercise - Expand with Multiple Tools
# ==========================================


# STEP 1: Import libraries

from langchain.agents import create_agent
from langchain_ollama import ChatOllama
from langchain.tools import tool

import pyautogui
import pygetwindow as gw

import subprocess
import time
import re
import tkinter as tk

from datetime import datetime
from pathlib import Path
import platform
import psutil


# STEP 2: Initialize the LLM

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

print("LLM initialized successfully!")


# ==========================================
# TOOL 1: CALCULATOR
# ==========================================

@tool
def calculator(expression: str) -> str:
    """Open Windows Calculator and calculate a mathematical expression."""

    # Validate mathematical expression
    if not re.fullmatch(r"[0-9+\-*/().\s]+", expression):
        return "Invalid mathematical expression."

    try:

        # Open Windows Calculator
        subprocess.Popen("calc.exe")

        # Wait for Calculator to open
        time.sleep(2)

        # Find Calculator window
        windows = gw.getWindowsWithTitle("Calculator")

        if not windows:
            return "Calculator window not found."

        # Activate Calculator
        windows[0].activate()

        time.sleep(1)

        # Clear previous calculation
        pyautogui.press("esc")

        # Enter mathematical expression
        pyautogui.write(expression, interval=0.1)

        # Perform calculation
        pyautogui.press("enter")

        time.sleep(1)

        # Copy result
        pyautogui.hotkey("ctrl", "c")

        time.sleep(1)

        # Read result from clipboard
        root = tk.Tk()
        root.withdraw()

        result = root.clipboard_get()

        root.destroy()

        return f"The answer is {result}"

    except Exception as e:

        return f"Calculator error: {str(e)}"


# ==========================================
# TOOL 2: DATE AND TIME
# ==========================================

@tool
def get_date_time() -> str:
    """Get the current date and time."""

    current_time = datetime.now()

    return current_time.strftime(
        "Date: %Y-%m-%d, Time: %H:%M:%S"
    )


# ==========================================
# TOOL 3: NOTEPAD
# ==========================================

@tool
def open_notepad(text: str) -> str:
    """Open Windows Notepad and write the provided text."""

    root = None

    try:

        # Open Notepad
        subprocess.Popen(["notepad.exe"])

        # Wait for Notepad to open
        time.sleep(2)

        # Find Notepad window
        windows = gw.getWindowsWithTitle("Notepad")

        if windows:
            windows[0].activate()

        time.sleep(1)

        # Copy text to clipboard
        root = tk.Tk()
        root.withdraw()

        root.clipboard_clear()
        root.clipboard_append(text)
        root.update()

        # Paste text into Notepad
        pyautogui.hotkey("ctrl", "v")

        return "Notepad opened and text written successfully."

    except Exception as e:

        return f"Notepad error: {str(e)}"

    finally:

        if root is not None:
            root.destroy()


# ==========================================
# TOOL 4: FILE SEARCH
# ==========================================

@tool
def search_files(directory: str, pattern: str) -> str:
    """Search for files by name or extension in a directory."""

    try:

        folder = Path(directory)

        # Check whether directory exists
        if not folder.exists() or not folder.is_dir():
            return "The specified directory does not exist."

        # Search files
        results = list(folder.rglob(pattern))

        if not results:
            return "No matching files found."

        # Limit results to 100 files
        results = results[:100]

        return "Files found:\n" + "\n".join(
            str(file) for file in results
        )

    except Exception as e:

        return f"File search error: {str(e)}"


# ==========================================
# TOOL 5: FILE CREATION
# ==========================================

@tool
def create_text_file(
    directory: str,
    filename: str,
    content: str
) -> str:
    """Create a text file with user-provided content."""

    try:

        folder = Path(directory)

        # Validate filename
        if Path(filename).name != filename:
            return "Please provide a filename without a folder path."

        if not filename.lower().endswith(".txt"):
            return "Only .txt files are allowed."

        # Create directory if it does not exist
        folder.mkdir(parents=True, exist_ok=True)

        # Create file path
        file_path = folder / filename

        # Prevent overwriting existing files
        if file_path.exists():
            return "A file with this name already exists."

        # Write content
        file_path.write_text(
            content,
            encoding="utf-8"
        )

        return f"File created successfully: {file_path}"

    except Exception as e:

        return f"File creation error: {str(e)}"


# ==========================================
# TOOL 6: SYSTEM INFORMATION
# ==========================================

@tool
def system_information() -> str:
    """Get operating system, processor and memory information."""

    try:

        # Operating system
        operating_system = platform.system()

        # OS version
        os_version = platform.version()

        # Processor
        processor = platform.processor()

        # Memory information
        memory = psutil.virtual_memory()

        total_memory = memory.total / (1024 ** 3)

        available_memory = memory.available / (1024 ** 3)

        return f"""
Computer Specifications:

Operating System: {operating_system}
OS Version: {os_version}
Processor: {processor}
Total RAM: {total_memory:.2f} GB
Available RAM: {available_memory:.2f} GB
"""

    except Exception as e:

        return f"System information error: {str(e)}"


# ==========================================
# STEP 3: REGISTER ALL SIX TOOLS
# ==========================================

tools = [
    calculator,
    get_date_time,
    open_notepad,
    search_files,
    create_text_file,
    system_information
]

print("All six tools registered successfully!")


# ==========================================
# STEP 4: CREATE AI AGENT
# ==========================================

agent = create_agent(
    model=llm,
    tools=tools,

    system_prompt="""
    You are a helpful AI assistant with access to six tools.

    You can perform the following tasks:

    1. Calculator:
       Use the calculator tool for mathematical calculations.
       Never calculate mathematical answers yourself.
       Always pass the expression to the calculator tool.

    2. Date and Time:
       Use get_date_time to retrieve the current date and time.

    3. Notepad:
       Use open_notepad to open Windows Notepad
       and write the text requested by the user.

    4. File Search:
       Use search_files to search for files
       in a specified directory.

    5. File Creation:
       Use create_text_file to create text files
       with the content provided by the user.

    6. System Information:
       Use system_information to retrieve
       computer specifications.

    IMPORTANT INSTRUCTIONS:

    - Always use the appropriate tool for the task.
    - Do not invent tool results.
    - Explain tool results clearly.
    - If a tool returns an error, explain the error.
    - Do not claim a task was completed if the tool failed.
    - Ask the user for missing information when necessary.
    """
)

print("AI Agent created successfully!")


# ==========================================
# STEP 5: AGENT EXECUTION LOOP
# ==========================================

print("\n===================================")
print("       INTELLIGENT AI AGENT")
print("===================================")

print("Available tools:")
print("1. Calculator")
print("2. Date and Time")
print("3. Notepad")
print("4. File Search")
print("5. File Creation")
print("6. System Information")

print("\nType 'exit' to stop the agent.")


while True:

    user_input = input("\nEnter your request: ").strip()

    # Exit condition
    if user_input.lower() in ["exit", "quit", "stop"]:
        print("Goodbye!")
        break

    if not user_input:
        continue

    try:

        # Execute AI agent
        response = agent.invoke({
            "messages": [
                {
                    "role": "user",
                    "content": user_input
                }
            ]
        })

        print("\nAI Agent Response:")

        # Display final response
        print(response["messages"][-1].content)

    except Exception as e:

        print("\nAn error occurred:", str(e))
