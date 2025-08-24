# sqllite connection
import sqlite3
connection = sqlite3.connect('database.db')
print("Opened database successfully")
conn = connection.cursor()
conn.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    password TEXT NOT NULL
);
''')

print("Ueser Table created successfully")

conn.execute('''
INSERT INTO users (name, email, password)
VALUES ('Pasang Lama', 'pasang@example.com', 'password123'),
       ('Jane Doe', 'y7k5C@example.com', 'password456');    
''')
print("Data inserted successfully")

conn.execute('''
SELECT * FROM users;
''')
print("Data fetched successfully")

results = conn.fetchall()
for result in results:
    print(result)

conn.close()
connection.close()







