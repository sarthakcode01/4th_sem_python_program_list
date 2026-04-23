# Q22. program to perform INSERT, UPDATE, DELETE, and SELECT operations

import sqlite3

conn = sqlite3.connect("college.db")
cursor = conn.cursor()

# create table again (in case q21 wasn't run)
cursor.execute("DROP TABLE IF EXISTS students")
cursor.execute("""
    CREATE TABLE students (
        id INTEGER PRIMARY KEY,
        name TEXT,
        age INTEGER,
        marks REAL,
        city TEXT
    )
""")

# INSERT operation
print("--- INSERT ---")
cursor.execute("INSERT INTO students VALUES (1, 'Rahul', 20, 85.5, 'Bhopal')")
cursor.execute("INSERT INTO students VALUES (2, 'Priya', 21, 90.0, 'Indore')")
cursor.execute("INSERT INTO students VALUES (3, 'Amit', 22, 75.0, 'Gwalior')")
cursor.execute("INSERT INTO students VALUES (4, 'Neha', 20, 88.5, 'Bhopal')")
conn.commit()
print("4 records inserted")

# SELECT operation
print("\n--- SELECT (all records) ---")
cursor.execute("SELECT * FROM students")
rows = cursor.fetchall()
for row in rows:
    print(row)

# SELECT with condition
print("\n--- SELECT (where city = Bhopal) ---")
cursor.execute("SELECT * FROM students WHERE city = 'Bhopal'")
rows = cursor.fetchall()
for row in rows:
    print(row)

# UPDATE operation
print("\n--- UPDATE ---")
cursor.execute("UPDATE students SET marks = 95.0 WHERE name = 'Rahul'")
conn.commit()
print("marks updated for Rahul")

# verify update
cursor.execute("SELECT * FROM students WHERE name = 'Rahul'")
print("after update:", cursor.fetchone())

# DELETE operation
print("\n--- DELETE ---")
cursor.execute("DELETE FROM students WHERE id = 3")
conn.commit()
print("record with id=3 deleted")

# final select to see all records
print("\n--- FINAL SELECT ---")
cursor.execute("SELECT * FROM students")
for row in cursor.fetchall():
    print(row)

conn.close()
print("\nall operations done!")
