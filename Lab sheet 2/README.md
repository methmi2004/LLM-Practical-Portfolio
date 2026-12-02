# UniFlow – Smart Student Planner

**Course:** PUSL 3205 – Large Language Models and Generative AI  
**Activity:** AI in Everyday Challenges  
**Selected challenge:** Group 5 – The Busy Student  


## 1\. Project overview

UniFlow is a desktop application designed to help university students organize academic responsibilities. Students can record assignments, projects, examinations and other tasks, set due dates and priorities, estimate the time needed, and track their progress.

The application also generates a suggested study plan. It ranks pending tasks using deadline urgency and priority, then uses estimated study time to suggest an order for working on them.

## 2\. Problem statement

University students need to balance lectures, assignments, group projects, studying, extracurricular activities, personal time and deadlines. With many responsibilities happening at once, important tasks can be forgotten or left until the last minute.

## 3\. Proposed solution

UniFlow provides one place to record and monitor academic tasks. The dashboard gives students a quick overview of their workload, while the study-plan feature helps them decide what to work on first.

## 4\. Target users

* University and higher-education students
* Students managing several assignments and projects
* Students who want a simple way to track deadlines
* Students who need help prioritizing their study workload

## 5\. Main features

1. **Task management:** Add, edit and delete tasks.
2. **Deadline tracking:** Record due dates in `YYYY-MM-DD` format.
3. **Priority levels:** Mark tasks as High, Medium or Low priority.
4. **Study-time estimates:** Record the number of hours expected for each task.
5. **Progress tracking:** Mark tasks as completed or pending.
6. **Dashboard:** View total, pending, completed and overdue tasks.
7. **Upcoming deadlines:** See the next pending tasks ordered by due date.
8. **Smart study plan:** Generate a suggested task order based on due dates, priority and estimated time.
9. **Local data storage:** Save task information in a JSON file so it remains available after closing the application.

## 6\. Technologies used

|Technology|Purpose|
|-|-|
|Python 3|Main programming language|
|Tkinter|Desktop graphical user interface|
|ttk|GUI widgets and styling|
|JSON|Local task storage|
|datetime|Date validation and deadline calculations|
|pathlib|File path handling|

The application uses Python's standard library. No external Python packages are required.

## 7\. Project structure

```text
UniFlow\_Student\_Planner/
│
├── main.py          # Main application source code
├── requirements.txt # Dependency information
├── README.md        # Project documentation
├── .gitignore       # Files excluded from version control
└── tasks.json       # Created automatically when tasks are saved
```

## 8\. System requirements

* Windows, macOS or Linux
* Python 3.9 or later
* Tkinter support in the Python installation
* Approximately 50 MB of free disk space

On most standard Windows Python installations, Tkinter is included. On some Linux distributions, it may need to be installed separately (for example, the `python3-tk` package).

## 9\. Installation and execution

### Step 1 – Install Python

Install Python 3 from:

https://www.python.org/downloads/

On Windows, select **Add Python to PATH** during installation.

### Step 2 – Open the project folder

Extract the project ZIP file. Open the extracted `UniFlow\_Student\_Planner` folder.

### Step 3 – Open a terminal

In the project folder, open Command Prompt, PowerShell or a terminal.

### Step 4 – Run the application

```bash
python main.py
```

If your system uses the `py` launcher on Windows, you can run:

```bash
py main.py
```

### Step 5 – Start using UniFlow

1. Select **My Tasks**.
2. Click **Add Task**.
3. Enter the task name, subject, due date, estimated study hours and priority.
4. Click **Save task**.
5. Add other assignments or activities.
6. Mark a task complete when it is finished.
7. Open **Dashboard** to view your progress.
8. Open **Smart Study Plan**, choose your available daily study hours and click **Generate study plan**.

## 11\. How the smart study plan works

The study-plan feature uses a transparent rule-based scheduling approach:

1. It ignores tasks already marked as completed.
2. It calculates the number of days remaining until each deadline.
3. It gives overdue and near-deadline tasks greater urgency.
4. It considers the task's priority level.
5. It sorts tasks to suggest which ones should be started first.
6. It displays the estimated study time and deadline information.

**Important technical note:** The current implementation is a rule-based smart planner. It does not connect to an external LLM or claim to generate responses using a trained AI model. This keeps the project free to run without API keys. The LLM is used as a product-development partner during the ideation and development process, as required by the activity.

## 12\. Data storage

Tasks are saved in `tasks.json` in the same folder as `main.py`. The file is created automatically when a task is saved. Keep this file if you want to retain your task data. Do not delete it unless you want to start with an empty task list.

## 13\. Testing checklist

* \[ ] Application opens successfully.
* \[ ] A new task can be added.
* \[ ] A task cannot be saved without a task name.
* \[ ] Invalid date formats are rejected.
* \[ ] A task can be edited.
* \[ ] A task can be marked completed and pending.
* \[ ] A task can be deleted.
* \[ ] Dashboard counts update after changes.
* \[ ] Upcoming deadlines are displayed.
* \[ ] A study plan can be generated.
* \[ ] Tasks remain saved after closing and reopening the application.

## 14\. Limitations and future improvements

Current limitations:

* Data is stored locally on one computer.
* The study plan uses predefined rules rather than a connected LLM.
* It does not synchronize with university calendars.
* It does not send notifications when deadlines are approaching.

Possible future improvements:

* Add an LLM integration to create personalized study plans from natural-language instructions.
* Add calendar and timetable integration.
* Add desktop notifications and reminders.
* Add weekly and monthly productivity charts.
* Add cloud backup and synchronization.
* Add user accounts and multi-device access.

## 15\. How the LLM was used

An LLM was used as a product-development partner to:

* Identify the everyday challenges faced by busy university students.
* Develop the UniFlow product concept and name.
* Suggest useful features and identify target users.
* Plan the application structure and user interface.
* Assist with Python implementation and documentation.
* Review the proposed workflow and testing checklist.

The final application should be tested by the student, and the student should be able to explain the code and design decisions during the presentation.

## 16\. Conclusion

UniFlow addresses the time-management challenges faced by university students by bringing task recording, deadline tracking, prioritization and study planning into one simple desktop application. It helps students understand their workload and make a more organized plan for completing academic responsibilities.

\---

**Project:** UniFlow – Smart Student Planner  
**Course:** PUSL 3205 – Large Language Models and Generative AI

