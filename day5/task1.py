# Task
# -------
# Create a new table - emp
#                         |->empID,empName,empDept,empPlace,empCost
# open an existing emp.csv file - read a file content line by line
#  -> split each line into multiple values
#  -> insert splitted output data into DB(Database)
#  -> commit DB
#
# create an interactive user input - read an emp dept from <STDIN>
# search input emp dept details ->fetch the matched records from <DB>
#
# -> Create a new r1.log file - append mode
# -> write empName,empDept,empCost to r1.log file - each field sep by :
# -> close the DB and file.

import sqlite3

conn = sqlite3.connect('empss.db')
sth = conn.cursor()

# Create table
sth.execute("""
CREATE TABLE IF NOT EXISTS emp(
    empID INT,
    empName TEXT,
    empDept TEXT,
    empPlace TEXT,
    empCost INT
)
""")

# Remove old records to avoid duplicates
sth.execute("DELETE FROM emp")

# Read CSV file
with open('emp.csv', 'r') as f:
    next(f)  # Skip header

    for line in f:
        empID, empName, empDept, empPlace, empCost = line.strip().split(',')

        sth.execute(
            "INSERT INTO emp(empID,empName,empDept,empPlace,empCost) VALUES(?,?,?,?,?)",
            (empID, empName, empDept, empPlace, empCost)
        )

conn.commit()

# Get department from user
empDept = input("Enter emp dept to search: ")

# Search records
sth.execute(
    "SELECT empName,empDept,empCost FROM emp WHERE LOWER(empDept)=LOWER(?)",
    (empDept,)
)

# Write results into log file
with open('r1.log', 'a') as log_file:
    records = sth.fetchall()

    for row in records:
        print(row)  # Display output in terminal
        log_file.write(':'.join(map(str, row)) + '\n')

conn.close()

print("Data written successfully into r1.log")




