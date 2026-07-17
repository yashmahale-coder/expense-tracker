#!/usr/bin/env python3
import json
import os
import sys
from datetime import datetime

FILE = "expenses.json"

if os.path.exists(FILE):
    f = open(FILE, "r")
    data = json.load(f)
    f.close()
else:
    data = []

def save():
    f = open(FILE, "w")
    json.dump(data, f, indent=2)
    f.close()

if len(sys.argv) < 2:
    print("Usage: python expense.py [add|list|summary|delete]")
    sys.exit()

cmd = sys.argv[1]

if cmd == "add":
    desc = sys.argv[sys.argv.index("--description") + 1]
    amt = float(sys.argv[sys.argv.index("--amount") + 1])

    new_id = 1
    if len(data) > 0:
        new_id = data[-1]["id"] + 1

    data.append({
        "id": new_id,
        "date": datetime.now().strftime("%Y-%m-%d"),
        "description": desc,
        "amount": amt
    })

    save()
    print("Expense added successfully.")

elif cmd == "list":
    print("ID  Date         Description      Amount")
    print("------------------------------------------")

    for expense in data:
        print(expense["id"], expense["date"], expense["description"], "$" + str(expense["amount"]))

elif cmd == "summary":
    total = 0

    if "--month" in sys.argv:
        month = int(sys.argv[sys.argv.index("--month") + 1])

        for expense in data:
            expense_month = int(expense["date"].split("-")[1])
            if expense_month == month:
                total += expense["amount"]

        print("Total expenses for month", month, "=$" + str(total))

    else:
        for expense in data:
            total += expense["amount"]

        print("Total expenses = $" + str(total))

elif cmd == "delete":
    expense_id = int(sys.argv[sys.argv.index("--id") + 1])

    found = False

    for expense in data:
        if expense["id"] == expense_id:
            data.remove(expense)
            found = True
            break

    if found:
        save()
        print("Expense deleted successfully.")
    else:
        print("Expense not found.")

else:
    print("Unknown command.")
