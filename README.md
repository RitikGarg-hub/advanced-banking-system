# Advanced Banking System

**Python Project | BTech 1st Year**
Made by: Radhika (1025180059), Ritik Garg (1025180068), Eashaan Singla (1025180056)

\---

## About the Project

This is a console-based banking system we built using Python. It lets users create accounts, deposit and withdraw money, and view their transaction history. All data is saved in a JSON file so nothing is lost when the program closes. We also added an admin panel to monitor accounts.

\---

## How to Run

Make sure Python 3 is installed, then just run:

```
python banking\_system.py
```

No extra libraries needed. Everything used is from Python's standard library.

\---

## Features

* Create a bank account with a unique ID and password
* Login securely and manage your account
* Deposit and withdraw money
* View full transaction history with timestamps
* Admin panel to view all accounts and system stats
* Data is saved permanently using a JSON file

\---

## Admin Login

```
Username: admin
Password: admin123
```

\---

## Project Structure

```
banking\_system.py   - main program file
bank\_data.json      - auto-created when first account is made
README.md           - this file
```

\---

## Modules Used

|Module|Why we used it|
|-|-|
|json|to save and load account data from a file|
|os|to check if the data file exists|
|datetime|to record timestamp on every transaction|

\---

## How Data is Stored

Each account is stored as a dictionary inside `bank\_data.json` like this:

```json
{
    "ACC001": {
        "name": "Radhika",
        "password": "pass123",
        "balance": 5000.0,
        "transactions": \[
            {
                "type": "Account Opened",
                "amount": 5000.0,
                "time": "2024-11-10 10:30:00"
            }
        ]
    }
}
```

\---

## Limitations

* Passwords are stored as plain text (we plan to add hashing later)
* No GUI, only console interface
* Admin credentials are hardcoded in the code

