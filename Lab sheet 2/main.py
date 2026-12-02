"""
UniFlow - Smart Student Planner
PUSL 3205: Large Language Models and Generative AI
A standalone desktop application built with Python and Tkinter.

Features:
- Add, edit, delete and complete academic tasks
- Track deadlines, priorities and estimated study time
- Dashboard with progress and upcoming deadlines
- Generate a suggested study plan using task urgency and priority
- Persist tasks locally in tasks.json
"""

import json
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date, datetime, timedelta
from pathlib import Path

APP_NAME = "UniFlow - Smart Student Planner"
DATA_FILE = Path(__file__).with_name("tasks.json")
DATE_FORMAT = "%Y-%m-%d"


class UniFlowApp:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_NAME)
        self.root.geometry("1080x720")
        self.root.minsize(900, 600)
        self.tasks = self.load_tasks()
        self.selected_task_id = None

        self.configure_style()
        self.build_header()
        self.build_tabs()
        self.refresh_all()

    # -------------------- Data handling --------------------
    def load_tasks(self):
        if not DATA_FILE.exists():
            return []
        try:
            with DATA_FILE.open("r", encoding="utf-8") as file:
                data = json.load(file)
            return data if isinstance(data, list) else []
        except (json.JSONDecodeError, OSError):
            messagebox.showwarning(
                "Data file warning",
                "The saved task file could not be read. A new task list will be started."
            )
            return []

    def save_tasks(self):
        try:
            with DATA_FILE.open("w", encoding="utf-8") as file:
                json.dump(self.tasks, file, indent=4, ensure_ascii=False)
        except OSError as exc:
            messagebox.showerror("Save error", f"Could not save tasks:\n{exc}")

    def next_id(self):
        return max((task.get("id", 0) for task in self.tasks), default=0) + 1

    def find_task(self, task_id):
        return next((task for task in self.tasks if task.get("id") == task_id), None)

    # -------------------- Styling and layout --------------------
    def configure_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("TFrame", background="#f4f6fb")
        style.configure("Card.TFrame", background="#ffffff")
        style.configure("TLabel", background="#f4f6fb", foreground="#20263a",
                        font=("Segoe UI", 10))
        style.configure("Title.TLabel", font=("Segoe UI", 21, "bold"),
                        foreground="#18213b", background="#f4f6fb")
        style.configure("Subtitle.TLabel", font=("Segoe UI", 10),
                        foreground="#64708a", background="#f4f6fb")
        style.configure("CardTitle.TLabel", font=("Segoe UI", 10, "bold"),
                        background="#ffffff", foreground="#64708a")
        style.configure("CardValue.TLabel", font=("Segoe UI", 23, "bold"),
                        background="#ffffff", foreground="#25345b")
        style.configure("TButton", font=("Segoe UI", 10), padding=(10, 7))
        style.configure("Accent.TButton", background="#4357c5",
                        foreground="#ffffff", font=("Segoe UI", 10, "bold"))
        style.map("Accent.TButton",
                  background=[("active", "#3346ad"), ("disabled", "#aab1d8")],
                  foreground=[("disabled", "#eeeeee")])
        style.configure("Treeview", rowheight=29, font=("Segoe UI", 9),
                        background="#ffffff", fieldbackground="#ffffff")
        style.configure("Treeview.Heading", font=("Segoe UI", 9, "bold"))
        style.configure("TNotebook", background="#f4f6fb", borderwidth=0)
        style.configure("TNotebook.Tab", padding=(16, 9), font=("Segoe UI", 10))

    def build_header(self):
        header = ttk.Frame(self.root, padding=(24, 18, 24, 12))
        header.pack(fill="x")
        ttk.Label(header, text="UniFlow", style="Title.TLabel").pack(anchor="w")
        ttk.Label(
            header,
            text="Your study life, organized. Plan tasks, manage deadlines and stay on track.",
            style="Subtitle.TLabel"
        ).pack(anchor="w", pady=(3, 0))

    def build_tabs(self):
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        self.dashboard_tab = ttk.Frame(self.notebook, padding=18)
        self.tasks_tab = ttk.Frame(self.notebook, padding=18)
        self.plan_tab = ttk.Frame(self.notebook, padding=18)

        self.notebook.add(self.dashboard_tab, text="Dashboard")
        self.notebook.add(self.tasks_tab, text="My Tasks")
        self.notebook.add(self.plan_tab, text="Smart Study Plan")

        self.build_dashboard()
        self.build_tasks_tab()
        self.build_plan_tab()

    # -------------------- Dashboard --------------------
    def build_dashboard(self):
        top = ttk.Frame(self.dashboard_tab)
        top.pack(fill="x", pady=(0, 15))
        ttk.Label(top, text="Overview", font=("Segoe UI", 16, "bold")).pack(anchor="w")
        ttk.Label(top, text="A quick look at your academic workload.",
                  style="Subtitle.TLabel").pack(anchor="w")

        cards = ttk.Frame(self.dashboard_tab)
        cards.pack(fill="x", pady=10)
        self.total_value = self.make_stat_card(cards, "TOTAL TASKS", "0", 0)
        self.pending_value = self.make_stat_card(cards, "PENDING", "0", 1)
        self.completed_value = self.make_stat_card(cards, "COMPLETED", "0", 2)
        self.overdue_value = self.make_stat_card(cards, "OVERDUE", "0", 3)

        section = ttk.Frame(self.dashboard_tab)
        section.pack(fill="both", expand=True, pady=(18, 0))
        ttk.Label(section, text="Upcoming deadlines",
                  font=("Segoe UI", 13, "bold")).pack(anchor="w", pady=(0, 8))

        columns = ("task", "subject", "due", "priority", "status")
        self.upcoming_tree = ttk.Treeview(section, columns=columns,
                                          show="headings", height=9)
        headings = {
            "task": ("Task", 280), "subject": ("Subject", 180),
            "due": ("Due date", 120), "priority": ("Priority", 100),
            "status": ("Status", 110)
        }
        for key, (label, width) in headings.items():
            self.upcoming_tree.heading(key, text=label)
            self.upcoming_tree.column(key, width=width, anchor="w")
        self.upcoming_tree.pack(fill="both", expand=True)

    def make_stat_card(self, parent, label, value, column):
        card = ttk.Frame(parent, style="Card.TFrame", padding=15)
        card.grid(row=0, column=column, sticky="nsew", padx=(0 if column == 0 else 8, 0))
        parent.columnconfigure(column, weight=1)
        ttk.Label(card, text=label, style="CardTitle.TLabel").pack(anchor="w")
        value_label = ttk.Label(card, text=value, style="CardValue.TLabel")
        value_label.pack(anchor="w", pady=(8, 0))
        return value_label

    def refresh_dashboard(self):
        today = date.today()
        total = len(self.tasks)
        completed = sum(1 for t in self.tasks if t.get("completed"))
        pending = total - completed
        overdue = sum(
            1 for t in self.tasks
            if not t.get("completed") and self.parse_date(t.get("due_date")) < today
        )
        self.total_value.config(text=str(total))
        self.pending_value.config(text=str(pending))
        self.completed_value.config(text=str(completed))
        self.overdue_value.config(text=str(overdue))

        for item in self.upcoming_tree.get_children():
            self.upcoming_tree.delete(item)
        upcoming = [
            t for t in self.tasks
            if not t.get("completed")
        ]
        upcoming.sort(key=lambda t: self.parse_date(t.get("due_date")))
        for task in upcoming[:8]:
            self.upcoming_tree.insert(
                "", "end",
                values=(task.get("title", ""), task.get("subject", ""),
                        task.get("due_date", ""), task.get("priority", ""),
                        "Pending")
            )

    # -------------------- Tasks tab --------------------
    def build_tasks_tab(self):
        title_row = ttk.Frame(self.tasks_tab)
        title_row.pack(fill="x", pady=(0, 12))
        ttk.Label(title_row, text="My Tasks",
                  font=("Segoe UI", 16, "bold")).pack(side="left")
        ttk.Button(title_row, text="+ Add Task", style="Accent.TButton",
                   command=self.open_task_form).pack(side="right")

        table_frame = ttk.Frame(self.tasks_tab)
        table_frame.pack(fill="both", expand=True)
        columns = ("id", "title", "subject", "due", "priority", "hours", "status")
        self.task_tree = ttk.Treeview(table_frame, columns=columns,
                                      show="headings", selectmode="browse")
        labels = {
            "id": ("ID", 45), "title": ("Task", 240), "subject": ("Subject", 145),
            "due": ("Due date", 105), "priority": ("Priority", 90),
            "hours": ("Hours", 65), "status": ("Status", 90)
        }
        for key, (label, width) in labels.items():
            self.task_tree.heading(key, text=label)
            self.task_tree.column(key, width=width, anchor="w")
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical",
                                  command=self.task_tree.yview)
        self.task_tree.configure(yscrollcommand=scrollbar.set)
        self.task_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        actions = ttk.Frame(self.tasks_tab)
        actions.pack(fill="x", pady=(12, 0))
        ttk.Button(actions, text="Edit selected", command=self.edit_selected).pack(side="left", padx=(0, 8))
        ttk.Button(actions, text="Mark complete / pending",
                   command=self.toggle_selected).pack(side="left", padx=8)
        ttk.Button(actions, text="Delete selected",
                   command=self.delete_selected).pack(side="left", padx=8)
        ttk.Button(actions, text="Refresh", command=self.refresh_all).pack(side="right")

    def refresh_task_table(self):
        for item in self.task_tree.get_children():
            self.task_tree.delete(item)
        sorted_tasks = sorted(
            self.tasks,
            key=lambda t: (t.get("completed", False), self.parse_date(t.get("due_date")))
        )
        for task in sorted_tasks:
            status = "Completed" if task.get("completed") else "Pending"
            self.task_tree.insert(
                "", "end", iid=str(task["id"]),
                values=(task["id"], task.get("title", ""), task.get("subject", ""),
                        task.get("due_date", ""), task.get("priority", ""),
                        task.get("hours", 1), status)
            )

    def selected_id(self):
        selection = self.task_tree.selection()
        if not selection:
            messagebox.showinfo("Select a task", "Please select a task first.")
            return None
        return int(selection[0])

    def open_task_form(self, task=None):
        is_edit = task is not None
        window = tk.Toplevel(self.root)
        window.title("Edit Task" if is_edit else "Add New Task")
        window.geometry("440x470")
        window.resizable(False, False)
        window.transient(self.root)
        window.grab_set()

        form = ttk.Frame(window, padding=22)
        form.pack(fill="both", expand=True)

        ttk.Label(form, text="Edit task" if is_edit else "Create a task",
                  font=("Segoe UI", 16, "bold")).pack(anchor="w", pady=(0, 14))

        fields = {}
        field_specs = [
            ("Task name", "title", ""),
            ("Subject / module", "subject", ""),
            ("Due date (YYYY-MM-DD)", "due_date", date.today().strftime(DATE_FORMAT)),
            ("Estimated study hours", "hours", "2")
        ]
        for label, key, default in field_specs:
            ttk.Label(form, text=label).pack(anchor="w", pady=(7, 3))
            entry = ttk.Entry(form)
            entry.pack(fill="x")
            entry.insert(0, str(task.get(key, default) if task else default))
            fields[key] = entry

        ttk.Label(form, text="Priority").pack(anchor="w", pady=(10, 3))
        priority = ttk.Combobox(form, values=["High", "Medium", "Low"],
                                state="readonly")
        priority.pack(fill="x")
        priority.set(task.get("priority", "Medium") if task else "Medium")

        def save():
            title = fields["title"].get().strip()
            subject = fields["subject"].get().strip()
            due_text = fields["due_date"].get().strip()
            hours_text = fields["hours"].get().strip()

            if not title:
                messagebox.showerror("Missing information", "Please enter a task name.", parent=window)
                return
            try:
                datetime.strptime(due_text, DATE_FORMAT)
            except ValueError:
                messagebox.showerror("Invalid date", "Enter the due date as YYYY-MM-DD.", parent=window)
                return
            try:
                hours = float(hours_text)
                if hours <= 0 or hours > 100:
                    raise ValueError
            except ValueError:
                messagebox.showerror("Invalid study time", "Enter a number greater than 0 and no more than 100.", parent=window)
                return

            values = {
                "title": title,
                "subject": subject or "General",
                "due_date": due_text,
                "hours": hours,
                "priority": priority.get() or "Medium"
            }
            if is_edit:
                task.update(values)
            else:
                values.update({"id": self.next_id(), "completed": False,
                               "created_at": date.today().isoformat()})
                self.tasks.append(values)

            self.save_tasks()
            self.refresh_all()
            window.destroy()

        ttk.Button(form, text="Save task", style="Accent.TButton",
                   command=save).pack(fill="x", pady=(20, 0))
        ttk.Label(form, text="Tip: use the date format YYYY-MM-DD, for example 2026-12-15.",
                  style="Subtitle.TLabel", wraplength=380).pack(anchor="w", pady=(10, 0))

    def edit_selected(self):
        task_id = self.selected_id()
        if task_id is not None:
            task = self.find_task(task_id)
            if task:
                self.open_task_form(task)

    def toggle_selected(self):
        task_id = self.selected_id()
        if task_id is None:
            return
        task = self.find_task(task_id)
        if task:
            task["completed"] = not task.get("completed", False)
            self.save_tasks()
            self.refresh_all()

    def delete_selected(self):
        task_id = self.selected_id()
        if task_id is None:
            return
        task = self.find_task(task_id)
        if task and messagebox.askyesno("Confirm deletion",
                                        f"Delete '{task.get('title')}'?"):
            self.tasks = [t for t in self.tasks if t.get("id") != task_id]
            self.save_tasks()
            self.refresh_all()

    # -------------------- Smart study plan --------------------
    def build_plan_tab(self):
        ttk.Label(self.plan_tab, text="Smart Study Plan",
                  font=("Segoe UI", 16, "bold")).pack(anchor="w")
        ttk.Label(
            self.plan_tab,
            text=("Generate a suggested order for your pending tasks. "
                  "UniFlow considers deadline distance, priority and estimated study time."),
            style="Subtitle.TLabel", wraplength=850
        ).pack(anchor="w", pady=(4, 14))

        controls = ttk.Frame(self.plan_tab)
        controls.pack(fill="x", pady=(0, 10))
        ttk.Label(controls, text="Daily study time available (hours):").pack(side="left")
        self.daily_hours = ttk.Spinbox(controls, from_=1, to=12, width=5)
        self.daily_hours.set("3")
        self.daily_hours.pack(side="left", padx=8)
        ttk.Button(controls, text="Generate study plan", style="Accent.TButton",
                   command=self.generate_plan).pack(side="left", padx=8)

        self.plan_text = tk.Text(
            self.plan_tab, wrap="word", height=22, font=("Segoe UI", 10),
            bg="#ffffff", fg="#20263a", relief="flat", padx=14, pady=12
        )
        self.plan_text.pack(fill="both", expand=True)
        self.plan_text.insert(
            "1.0",
            "Your study plan will appear here.\n\n"
            "1. Add tasks in the My Tasks tab.\n"
            "2. Include realistic due dates and estimated study hours.\n"
            "3. Choose your available daily study time.\n"
            "4. Select Generate study plan."
        )
        self.plan_text.config(state="disabled")

    def generate_plan(self):
        try:
            daily_limit = float(self.daily_hours.get())
            if daily_limit <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid study time", "Enter a daily study time greater than zero.")
            return

        pending = [t for t in self.tasks if not t.get("completed")]
        if not pending:
            self.set_plan_text("You have no pending tasks. Great work!")
            return

        today = date.today()

        def urgency_score(task):
            due = self.parse_date(task.get("due_date"))
            days_left = (due - today).days
            priority_points = {"High": 3, "Medium": 2, "Low": 1}.get(task.get("priority"), 2)
            # Earlier deadlines receive a higher urgency score. Overdue tasks rank first.
            deadline_points = 10 if days_left < 0 else 7 if days_left == 0 else 5 if days_left <= 2 else 3 if days_left <= 7 else 1
            return (deadline_points + priority_points, -days_left)

        pending.sort(key=urgency_score, reverse=True)

        lines = [
            f"UNIFLOW STUDY PLAN — {today.strftime('%A, %d %B %Y')}",
            "=" * 58,
            f"Available study time per day: {daily_limit:g} hour(s)",
            "",
            "Recommended task order:"
        ]

        day_number = 0
        remaining_today = daily_limit
        current_day = today
        for index, task in enumerate(pending, start=1):
            hours = float(task.get("hours", 1))
            due = self.parse_date(task.get("due_date"))
            if hours <= remaining_today:
                slot_day = current_day
                remaining_today -= hours
            else:
                if remaining_today > 0:
                    # Use the remaining time as a partial session, then continue on a later day.
                    slot_day = current_day + timedelta(days=1)
                else:
                    slot_day = current_day + timedelta(days=1)
                current_day = slot_day
                remaining_today = daily_limit - min(hours, daily_limit)
            days_left = (due - today).days
            if days_left < 0:
                deadline_label = f"OVERDUE by {abs(days_left)} day(s)"
            elif days_left == 0:
                deadline_label = "Due today"
            else:
                deadline_label = f"Due in {days_left} day(s)"
            lines.append(
                f"{index}. {task.get('title')} ({task.get('subject', 'General')})\n"
                f"   Suggested day: {slot_day.strftime('%a, %d %b')} | "
                f"{hours:g} hour(s) | {task.get('priority', 'Medium')} priority\n"
                f"   {deadline_label}"
            )

        lines.extend([
            "",
            "Planning notes:",
            "• Start with overdue and high-priority tasks.",
            "• Break long tasks into shorter study sessions.",
            "• Leave time to review your work before each deadline.",
            "",
            "How this suggestion is created:",
            "UniFlow uses a simple rule-based scheduling method. It ranks tasks by "
            "deadline urgency and priority, then considers the estimated study time. "
            "This is a planning aid, not a guarantee that every task fits perfectly."
        ])
        self.set_plan_text("\n".join(lines))

    def set_plan_text(self, content):
        self.plan_text.config(state="normal")
        self.plan_text.delete("1.0", "end")
        self.plan_text.insert("1.0", content)
        self.plan_text.config(state="disabled")

    # -------------------- Utilities --------------------
    @staticmethod
    def parse_date(value):
        try:
            return datetime.strptime(value, DATE_FORMAT).date()
        except (ValueError, TypeError):
            return date.max

    def refresh_all(self):
        self.refresh_dashboard()
        self.refresh_task_table()

def main():
    root = tk.Tk()
    app = UniFlowApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
