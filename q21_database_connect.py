# Q21. program to connect to a database and create a table
# using sqlite3 which comes with python (no need to install)

import sqlite3

# connecting to database
# this creates a file called college.db
conn = sqlite3.connect("college.db")
print("connected to database successfully!")

# creating a cursor object to execute sql
cursor = conn.cursor()

# create a table
# dropping table first if it already exists (to avoid error)
cursor.execute("DROP TABLE IF EXISTS students")

cursor.execute("""
    CREATE TABLE students (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        age INTEGER,
        marks REAL,
        city TEXT
    )
""")

print("table 'students' created successfully!")

# commit changes and close
conn.commit()
conn.close()
print("connection closed")
