import streamlit as st
import pandas as pd
from datetime import date
from database import (
    add_task, get_tasks, complete_task,
    edit_task, delete_task
)

st.set_page_config(
    page_title="Smart Study Planner",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Smart Study Planner")
st.write("Plan smarter, study better!")

tasks = get_tasks()

df = pd.DataFrame(tasks, columns=[
    "ID", "Subject", "Task",
    "Deadline", "Priority", "Status"
])

# ---------------- DASHBOARD ----------------

st.header("📊 Study Dashboard")

total = len(df)
completed = len(df[df["Status"] == "Completed"])
pending = len(df[df["Status"] == "Pending"])

today = str(date.today())

overdue = len(df[
    (df["Deadline"] < today) &
    (df["Status"] == "Pending")
])

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Tasks", total)
col2.metric("Completed Tasks", completed)
col3.metric("Pending Tasks", pending)
col4.metric("Overdue Tasks", overdue)

progress = completed / total if total > 0 else 0

st.subheader("Overall Study Progress")
st.progress(progress)
st.write(f"{progress * 100:.1f}% Completed")

if total > 0:
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Task Status")
        st.bar_chart(df["Status"].value_counts())

    with col2:
        st.subheader("Subject-wise Tasks")
        st.bar_chart(df["Subject"].value_counts())

st.divider()

# ---------------- DEADLINE ALERTS ----------------

st.header("🔔 Deadline Alerts")

if overdue > 0:
    st.error(f"You have {overdue} overdue task(s)!")

    overdue_tasks = df[
        (df["Deadline"] < today) &
        (df["Status"] == "Pending")
    ]

    st.dataframe(overdue_tasks, hide_index=True)
else:
    st.success("No overdue tasks!")

upcoming_date = str(
    date.today() + pd.Timedelta(days=3)
)

upcoming = df[
    (df["Deadline"] >= today) &
    (df["Deadline"] <= upcoming_date) &
    (df["Status"] == "Pending")
]

if not upcoming.empty:
    st.warning("Tasks due within the next 3 days!")
    st.dataframe(upcoming, hide_index=True)

st.divider()

# ---------------- ADD TASK ----------------

st.header("➕ Add a New Task")

with st.form("add_task_form", clear_on_submit=True):

    subject = st.text_input("Enter Subject")
    task = st.text_input("Enter Task")
    deadline = st.date_input("Select Deadline")

    priority = st.selectbox(
        "Priority", ["Low", "Medium", "High"]
    )

    submitted = st.form_submit_button("Add Task")

    if submitted:
        if subject.strip() and task.strip():
            add_task(subject, task, str(deadline), priority)
            st.rerun()
        else:
            st.warning("Please enter both subject and task.")

st.divider()

# ---------------- DISPLAY AND FILTER ----------------

st.header("📋 My Study Tasks")

if not df.empty:

    col1, col2, col3 = st.columns(3)

    with col1:
        subject_filter = st.selectbox(
            "Filter by Subject",
            ["All"] + sorted(df["Subject"].unique().tolist())
        )

    with col2:
        priority_filter = st.selectbox(
            "Filter by Priority",
            ["All", "Low", "Medium", "High"]
        )

    with col3:
        status_filter = st.selectbox(
            "Filter by Status",
            ["All", "Pending", "Completed"]
        )

    filtered_df = df.copy()

    if subject_filter != "All":
        filtered_df = filtered_df[
            filtered_df["Subject"] == subject_filter
        ]

    if priority_filter != "All":
        filtered_df = filtered_df[
            filtered_df["Priority"] == priority_filter
        ]

    if status_filter != "All":
        filtered_df = filtered_df[
            filtered_df["Status"] == status_filter
        ]

    st.dataframe(filtered_df, hide_index=True)

    st.divider()

    # ---------------- COMPLETE TASK ----------------

    st.header("✅ Complete a Task")

    pending_tasks = df[df["Status"] == "Pending"]

    if not pending_tasks.empty:

        task_id = st.selectbox(
            "Select Task ID",
            pending_tasks["ID"].tolist(),
            key="complete"
        )

        if st.button("Mark as Completed"):
            complete_task(task_id)
            st.rerun()

    else:
        st.success("All tasks are completed!")

    st.divider()

    # ---------------- EDIT TASK ----------------

    st.header("✏️ Edit a Task")

    edit_id = st.selectbox(
        "Select Task to Edit",
        df["ID"].tolist(),
        key="edit"
    )

    selected = df[df["ID"] == edit_id].iloc[0]

    new_subject = st.text_input(
        "Edit Subject",
        value=selected["Subject"],
        key=f"subject_{edit_id}"
    )

    new_task = st.text_input(
        "Edit Task",
        value=selected["Task"],
        key=f"task_{edit_id}"
    )

    new_deadline = st.date_input(
        "Edit Deadline",
        value=date.fromisoformat(selected["Deadline"]),
        key=f"deadline_{edit_id}"
    )

    priorities = ["Low", "Medium", "High"]

    new_priority = st.selectbox(
        "Edit Priority",
        priorities,
        index=priorities.index(selected["Priority"]),
        key=f"priority_{edit_id}"
    )

    if st.button("Save Changes"):

        if new_subject.strip() and new_task.strip():

            edit_task(
                edit_id,
                new_subject,
                new_task,
                str(new_deadline),
                new_priority
            )

            st.rerun()

        else:
            st.warning("Subject and task cannot be empty.")

    st.divider()

    # ---------------- DELETE TASK ----------------

    st.header("🗑️ Delete a Task")

    delete_id = st.selectbox(
        "Select Task to Delete",
        df["ID"].tolist(),
        key="delete"
    )

    confirm = st.checkbox("Confirm deletion")

    if st.button("Delete Task"):

        if confirm:
            delete_task(delete_id)
            st.rerun()
        else:
            st.warning("Please confirm deletion.")

else:
    st.info("No tasks added yet. Add your first study task!")

st.divider()

st.caption("Smart Study Planner | Built using Python, SQLite and Streamlit")