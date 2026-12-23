import sqlite3

# Create database table
def create_table():
    conn = sqlite3.connect("study_planner.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            subject TEXT NOT NULL,
            task TEXT NOT NULL,
            deadline TEXT NOT NULL,
            priority TEXT NOT NULL,
            status TEXT DEFAULT 'Pending'
        )
    """)

    conn.commit()
    conn.close()


# Add a new task
def add_task(subject, task, deadline, priority):
    conn = sqlite3.connect("study_planner.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO tasks (subject, task, deadline, priority)
        VALUES (?, ?, ?, ?)
    """, (subject, task, deadline, priority))

    conn.commit()
    conn.close()


# Display saved tasks
def get_tasks():
    conn = sqlite3.connect("study_planner.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()

    conn.close()
    return tasks


# Mark a task as completed
def complete_task(task_id):
    conn = sqlite3.connect("study_planner.db")
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE tasks
        SET status = 'Completed'
        WHERE id = ?
    """, (task_id,))

    conn.commit()
    conn.close()


# Edit an existing task
def edit_task(task_id, subject, task, deadline, priority):
    conn = sqlite3.connect("study_planner.db")
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE tasks
        SET subject = ?, task = ?, deadline = ?, priority = ?
        WHERE id = ?
    """, (subject, task, deadline, priority, task_id))

    conn.commit()
    conn.close()


# Delete a task
def delete_task(task_id):
    conn = sqlite3.connect("study_planner.db")
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM tasks
        WHERE id = ?
    """, (task_id,))

    conn.commit()
    conn.close()


create_table()