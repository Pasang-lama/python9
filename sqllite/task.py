import sqlite3

connection = sqlite3.connect('task.db')
conn = connection.cursor()
conn.execute('''
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    task TEXT NOT NULL,
    status TEXT Default "Pending"
);
''')
print("Task Table created successfully")

def add_task(task):
    conn.execute("INSERT INTO tasks (task) VALUES (?)", (task,))
    print("Task added successfully")

def view_tasks():
    conn.execute("SELECT * FROM tasks")
    results = conn.fetchall()
    for result in results:
        print(result)

def update_task(task_id, task, status):
    conn.execute("UPDATE tasks SET task=?, status=? WHERE id=?", (task, status, task_id))
    print("Task updated successfully")

def delete_task(task_id):
    conn.execute("DELETE FROM tasks WHERE id=?", (task_id,))
    print("Task deleted successfully")


heading = '''
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Exit
'''
while True:
    print(heading)
    choice = int(input("Enter your choice: "))
    if choice == 1:
        task = input("Enter task: ")
        add_task(task)
    elif choice == 2:
        view_tasks()
    elif choice == 3:
        task_id = int(input("Enter task id: "))
        task = input("Enter task: ")
        status = input("Enter status: ")
        update_task(task_id, task, status)
    elif choice == 4:
        task_id = int(input("Enter task id: "))
        delete_task(task_id)
    elif choice == 5:
        break
    else:
        print("Invalid choice")
