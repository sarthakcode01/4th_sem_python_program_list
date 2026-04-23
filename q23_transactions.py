# Q23. demonstrate transaction control (commit and rollback)

import sqlite3

conn = sqlite3.connect("college.db")
cursor = conn.cursor()

# setup - create table
cursor.execute("DROP TABLE IF EXISTS accounts")
cursor.execute("""
    CREATE TABLE accounts (
        acc_no INTEGER PRIMARY KEY,
        name TEXT,
        balance REAL
    )
""")
cursor.execute("INSERT INTO accounts VALUES (101, 'Raj', 5000)")
cursor.execute("INSERT INTO accounts VALUES (102, 'Sita', 3000)")
conn.commit()

print("initial accounts:")
cursor.execute("SELECT * FROM accounts")
for row in cursor.fetchall():
    print(row)

# demonstrating COMMIT - successful transaction
print("\n--- COMMIT demo ---")
print("transferring 1000 from Raj to Sita")
try:
    cursor.execute("UPDATE accounts SET balance = balance - 1000 WHERE acc_no = 101")
    cursor.execute("UPDATE accounts SET balance = balance + 1000 WHERE acc_no = 102")
    conn.commit()  # save changes permanently
    print("transaction successful! changes committed")
except:
    conn.rollback()
    print("error occurred! rollback done")

cursor.execute("SELECT * FROM accounts")
print("after commit:")
for row in cursor.fetchall():
    print(row)

# demonstrating ROLLBACK - failed transaction
print("\n--- ROLLBACK demo ---")
print("trying to transfer 9999 (more than balance) from Sita")
try:
    cursor.execute("UPDATE accounts SET balance = balance - 9999 WHERE acc_no = 102")
    
    # check if balance goes negative - this is like a business rule
    cursor.execute("SELECT balance FROM accounts WHERE acc_no = 102")
    balance = cursor.fetchone()[0]
    
    if balance < 0:
        raise Exception("Insufficient balance!")
    
    conn.commit()
    print("transaction done")
    
except Exception as e:
    conn.rollback()  # undo all changes in this transaction
    print("Error:", e)
    print("rollback done - no changes made")

cursor.execute("SELECT * FROM accounts")
print("after rollback (same as before):")
for row in cursor.fetchall():
    print(row)

conn.close()
