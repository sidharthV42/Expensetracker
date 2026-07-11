import sqlite3
conn = sqlite3.connect("expense_tracker.db")
cursor = conn.cursor()
cursor.execute("""CREATE TABLE IF NOT EXISTS expense_tracker(id INTEGER PRIMARY KEY AUTOINCREMENT,title TEXT NOT NULL,amount REAL NOT NULL,category TEXT NOT NULL,date TEXT NOT NULL)""")
conn.commit()
def Add():
    title = input("Expense title:").upper()
    while True:
        try:
            amount = float(input("Amount:"))
            if amount<=0:
                print("Invalid Amount!")
            else:
                break
        except ValueError:
            print("Enter a number")
    category = input("Category:").upper()
    date = input("Date(YYYY-MM-DD):")
    cursor.execute("INSERT INTO expense_tracker(title,amount,category,date)VALUES(?,?,?,?)", (title,amount,category,date))
    conn.commit()
    print("Expense Added Succesfully-_-\n")
def View():
    cursor.execute("SELECT * FROM expense_tracker ORDER BY DATE DESC")
    rows=cursor.fetchall()
    if not rows:
        print("\nNo Expenses Found!\n")
    else:
        print("\nIn new to old date")
        print("---------------------")
        for row in rows:
            print("\n======================")
            print(f"No      :{row[0]}")
            print(f"Title   :{row[1]}")
            print(f"Amount  :₹{row[2]:.2f}")
            print(f"Category:{row[3]}")
            print(f"Date    :{row[4]}")
            print("======================\n")
def Search():
    category = input("Enter the category:").upper()
    cursor.execute("SELECT * FROM expense_tracker WHERE category=? ORDER BY DATE DESC",(category,))
    rows=cursor.fetchall()
    if not rows:
        print("\nNo Expenses Found!\n")
    else:
        for row in rows:
            print("\n======================")
            print(f"No      :{row[0]}")
            print(f"Title   :{row[1]}")
            print(f"Amount  :₹{row[2]:.2f}")
            print(f"Category:{row[3]}")
            print(f"Date    :{row[4]}")
            print("\n======================")
def Total():
    cursor.execute("SELECT SUM(amount) FROM expense_tracker")
    row=cursor.fetchone()
    cursor.execute("SELECT COUNT(*) FROM expense_tracker")
    total_records=cursor.fetchone()
    cursor.execute("SELECT AVG(amount) FROM expense_tracker")
    avgamount=cursor.fetchone()
    if row[0] == None:
        print("\nNo Expenses Found!\n")
    else:
        print("\n==============STATISTICS==============")
        print(f"\nTotal Expenses  :₹{row[0]:.2f}")
        print(f"Total Records   :{total_records[0]}")
        print(f"Average Expenses:₹{avgamount[0]:.2f}\n")
        print("=====================================\n")
def Delete():
    No=int(input("Enter the expense number to be deleted:"))
    cursor.execute("SELECT * FROM expense_tracker WHERE id=?",(No,))
    rows=cursor.fetchone()
    if not rows:
        print("\nNo Expenses Found!\n")
    else:
         print("\n======================")
         print(f"No      :{rows[0]}")
         print(f"Title   :{rows[1]}")
         print(f"Amount  :₹{rows[2]:.2f}")
         print(f"Category:{rows[3]}")
         print(f"Date    :{rows[4]}")
         print("======================\n")
         choice=input("DELETE?(Y/N)").upper()
         if choice=="Y":
             cursor.execute("DELETE FROM expense_tracker WHERE id=?",(No,))
             conn.commit()
             print("Expense Deleted Succesfully!")
         elif choice=="N":
             print("OK-_-")
         else:
             print("Invalid Choice")
print("------ExpenseTracker------")
while True:
    try:
        print("1.Add Expense\n2.View Expenses\n3.Search by Category\n4.View Expenses Statistics\n5.Delete Expenses\n6.Exit")
        choice = int(input("Enter your choice:"))
        if choice == 1:
            Add()
        elif choice == 2:
            View()
        elif choice == 3:
            Search()
        elif choice == 4:
            Total()
        elif choice == 5:
            Delete()
        elif choice == 6:
            print("Exiting...")
            print("Thank you for using Expense Tracker-_-")
            break
        else:
            print("Invalid Choice")
    except ValueError:
        print("Please enter a number between 1 and 6")
conn.close()