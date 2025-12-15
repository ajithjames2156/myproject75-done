import re
from datetime import date
from datetime import datetime
import time
import sqlite3
from time import sleep

conn = sqlite3.connect("bank.db")
c = conn.cursor()
c.execute("PRAGMA foreign_keys = ON")
c.execute("""
CREATE TABLE IF NOT EXISTS Customer_account(
    id INTEGER PRIMARY KEY AUTOINCREMENT ,
    Name TEXT ,
    Date_of_birth TEXT ,
    Mobile_no TEXT ,
    User_name TEXT UNIQUE,
    Password TEXT ,
    Balance REAL DEFAULT 0.0,
    Block_code INTEGER DEFAULT 0,
    Account_opening_dt TEXT
);
""")
c.execute("""
CREATE TABLE IF NOT EXISTS Transactions(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    Customer_id INTEGER NOT NULL,
    Deposit_transactions REAL,
    Withdrawal_transactions REAL,
    Date_of_transaction TEXT,
    Date_id TEXT,
    FOREIGN KEY(Customer_id) REFERENCES Customer_account(id)
);
""")
conn.commit()
# c.execute("DELETE FROM Transactions")
# conn.commit()
# i was programming stepbystep,which is why;
# c.execute("ALTER TABLE Customer_account ADD COLUMN Notification TEXT;")
# conn.commit()
c.execute("""
CREATE TABLE IF NOT EXISTS Loan(
    Loan_id INTEGER PRIMARY KEY AUTOINCREMENT,
    Loan_amount REAL,
    EMI REAL,
    Tenure INTEGER,
    Interest REAL,
    Notification TEXT
);
""")
conn.commit()
# c.execute("ALTER TABLE Loan RENAME COLUMN Interest TO Interest_rate")
conn.commit()


def customer_registration():
    xyy=input("Enter your full name: ")
    pk = date.today().strftime("%d-%m-%y")

    while True:#username

        print("Enter user_name(ex:ARUNS5 ::")
        print("    hint: 6 characters")
        print("       * at least 1 digit")
        x=input("user_name= ")
        p=r'\b[a-zA-Z]{5}[0-9]{1}\b'
        match = re.match(p,x)
        if match:
            print("Valid User_name,Accepted !Please fill some more details")
            print("\n  YOUR USER NAME FOR FUTURE REFERENCES----->: ",x)
            break
        else:
            print("Try again!!")


    while True:#password

        print("\nEnter password>>>>>>>>")
        print("  hint: 8 characters")
        print("     * at least 1 digit")
        print("     * at least 1 special character")
        z = input("      Enter password = ")
        sc = input("      Confirm Password= ")
        zx = r'^[a-zA-Z]{6}[0-9][!@#$%^&*()]$'
        matched = re.match(zx, z)
        if matched:
            if matched[0] == sc:
                if matched[0] == sc:
                    print()
                    print(f'    Password saved!! Your password is: {matched[0]}  save for future reference!')
                    break

            else:
                print("\n   Password not matching! please try again")
        else:
            print("\n   Password format is incorrect! please try again ex: arunps3@")
    while True:#mobile number

        mbl=input("Enter your 10 digit mobile number: ")
        mh=r'\b[0-9]{10}\b'
        mk=re.match(mh,mbl)
        if mk:

            break
        else:
            print("invalid number!try again")
    while True:  # dateofbirth
        udt = input("Enter your date of birth(DD/MM/YYYY):  ")
        qh = r'\b[0-9]{2}/[0-9]{2}/[0-9]{4}\b'
        k = re.match(qh, udt)
        if k:
            break
        else:
            print("invalid format!try again")

    c.execute("""
        INSERT into Customer_account(Name,Date_of_birth,Mobile_no,User_name,Password,Balance,Block_code,Account_opening_dt)
        VALUES (?,?,?,?,?,?,?,?);
        """,(xyy,udt,mbl,x,z,0.00,0,pk))
    conn.commit()
    print(f"\n{xyy} you have registered your account successfully ")

def view_account_details(x):
    c.execute("SELECT * FROM Customer_account WHERE id=?",(x,))
    dtls = c.fetchall()
    for i in dtls:
        print(i)
def apply_for_loan(x):
    while True:
        try:
            cf = int(input("Enter loan ID which u want to be applied: "))
            print("\n1.Apply for loan")
            print("  2.main menu")
            print("  3.logout")
            dn=int(input("Enter option: "))
            if dn == 1:
                c.execute("UPDATE Loan SET Notification ='APPLIED' WHERE Loan_id=? AND Applied_customer_id=? ",(cf,x))
                conn.commit()
                print("You have applied for loan successfully!")
            elif dn == 2:

        except ValueError:
            print("Invalid option please enter 1 or 2")
def block_account(x):



    print("1. BLOCK CUSTOMER")
    print("2. UNBLOCK CUSTOMER")
    bb = int(input("Enter CODE ID: "))

    if bb == 1:
        c.execute(
            "UPDATE Customer_account SET Block_code=1 WHERE id=?",
            (x,)
        )
        conn.commit()
        c.execute("""
        
        UPDATE Customer_account SET Notification='Account is blocked suspicious transactions
        have occurred in your account please contact manager' WHERE id=?
        """, (x,))
        conn.commit()
        time.sleep(2)

        print(f'Acccount ID {x} is blocked successfully!')
        time.sleep(3)
        exit()



    elif bb == 2:
        c.execute(
            "UPDATE Customer_account SET Block_code=0 WHERE id=?",
            (x,)
        )
        conn.commit()
        c.execute("""
        UPDATE Customer_account SET Notification='Account is unblocked transactions' WHERE id=?
        """, (x,))
        conn.commit()
        print(f'Acccount ID {x} is Unblocked successfully!')
        time.sleep(3)
        exit()


    else:
        print("Invalid option")
        time.sleep(2)
        exit()

def loan():
    print("---LOAN SECTION-----")
    amnt = int(input("Enter loan amount: "))
    emi = int(input("Enter EMI: "))
    tnr = int(input("Enter TNR: "))
    T = tnr / 12
    t_amnt = emi * tnr
    d_amnt = t_amnt - amnt
    intr_amnt = (d_amnt * 100) / (amnt * T)

    c.execute("""
        INSERT into Loan(Loan_amount,EMI,Tenure,Interest_rate)
        VALUES (?,?,?,?);
        """,(amnt,emi,tnr,intr_amnt))
    conn.commit()
# def apply_loan():

def transfer_funds(x):
    c.execute("SELECT Block_code FROM Customer_account WHERE id=?", (x,))
    code = c.fetchone()
    z = code[0]
    if z == 1:
        pass
    else:
        print("check notification!")
        time.sleep(3)
        exit()
    print("-----TRANSFER FUNDS---")
    amt=float(input("Enter amount to transfer: "))
    ent=int(input("Enter beneficiary Customer ID: "))
    c.execute("SELECT Balance FROM Customer_account WHERE id=?", (x,))
    z = c.fetchone()
    k=z[0]
    if amt<k:
        mn=k-amt
        c.execute("UPDATE Customer_account SET Balance=? WHERE id=? ", (mn, x))
        conn.commit()
        c.execute("UPDATE Customer_account SET Balance=? WHERE id=? ", (amt, ent))
        conn.commit()

    else:
        print("You don't have enough funds!")



def check_balance(x):
    c.execute("SELECT Block_code FROM Customer_account WHERE id=?", (x,))
    code = c.fetchone()
    z = code[0]
    if z == 1:
        pass
    else:
        print("check notification!")
        time.sleep(3)
        exit()

    c.execute("SELECT Balance FROM Customer_account WHERE id=?",(x,) )
    z = c.fetchone()

    bl=z[0]

    print()
    print("-----------------------------------")
    print(f'\nYour Current Balance is {bl} Rs')
    print("-----------------------------------")

def deposit(x):
    c.execute("SELECT Block_code FROM Customer_account WHERE id=?", (x,))
    code = c.fetchone()
    z = code[0]
    if z == 1:
        pass
    else:
        print("check notification!")
        time.sleep(3)
        exit()
    amt = float(input("\nEnter amount to deposit: "))
    c.execute("SELECT Balance FROM Customer_account WHERE id=?", (x,))
    n=c.fetchone()


    balance=n[0]



    z = balance + amt
    c.execute("UPDATE Customer_account SET Balance=? WHERE id=? ", (z,x))
    conn.commit()
    print()
    print("----------------------------------")
    print(f'your account is credited by Rs {amt} /-')
    print("----------------------------------")
    pyy=datetime.now().strftime("%d-%m-%y %H:%M:%S")
    dts = date.today().strftime("%d-%m-%Y")

    c.execute("""
    INSERT INTO Transactions(Customer_id,Deposit_transactions,Date_of_transaction, Date_id)
    VALUES (?,?,?,?);
    """,(x,amt,pyy,dts))
    conn.commit()



def withdrawal(x):
    c.execute("SELECT Block_code FROM Customer_account WHERE id=?",(x,))
    code= c.fetchone()
    z=code[0]
    if z==1:
        pass
    else:
        print("check notification!")
        time.sleep(3)
        exit()


    m=float(input("\nEnter amount to withdraw: "))
    c.execute("SELECT Balance FROM Customer_account WHERE id=?", (x,))
    d=c.fetchone()
    mn=d[0]
    if m>mn:
        print("you don't have enough money")
    else:
        z = mn - m
        c.execute("UPDATE Customer_account SET Balance=? WHERE id=?", (z, x))
        conn.commit()

        dts = date.today().strftime("%d-%m-%y")

        c.execute("""
        INSERT INTO Transactions(Customer_id,Withdrawal_transactions, Date_id)
        VALUES (?,?,?);
        """,(x,m,dts))
        conn.commit()
        print()
        print("---------------------------------")
        print(f'Rs {m}/- withdrawn successfully!')
        print("---------------------------------")


def transactions_details_all(x):
    c.execute("""
    SELECT id, Customer_id, Deposit_transactions, Withdrawal_transactions,
           Date_of_transaction, Date_id
    FROM Transactions
    WHERE Customer_id=?
    """, (x,))

    for i in c.fetchall():
        print(i)

def transactions_details_by_date(x):
    a=input("\nEnter transaction details start from (DD-MM-YYYY): ")
    b=input("Enter transaction details till (DD-MM-YYYY): ")
    c.execute("""
        SELECT Deposit_transactions, Withdrawal_transactions, Date_id 
        FROM Transactions
        WHERE Customer_id=? AND Date_id BETWEEN ? AND ?
        """, (x, a, b))

    q=c.fetchall()
    if q:
        for m,n,o in q:
            if m and o:
                print(f'Deposit : {q[0]} on {q[2]}')
            else:
                print(f'withdrawal : {q[1]} on {q[2]}')
    else:
        print("transaction details not found")

def manager_login():
    manager_user = "admin"
    manager_pass = "12345"

    while True:
        try:
            prr=input("Enter Admin user_name : " )

            prs=input("Enter Admin password: ")
            if manager_user==prr and manager_pass==prs:
                print("\n Authentication Successful !!!")
                break
            else:
                print("\nInvalid")
        except SyntaxError:
            print("error")

    while True:

        print("   1.view account_details")
        print("   2.block account")
        print("   4.provide loan")
        print("   5.exit")
        opt=int(input("\n option : "))
        global yxxy
        yxxy = int(input("\nEnter customer ID to modify : "))
        if opt==1:
            view_account_details(yxxy)
        elif opt==2:
            block_account(yxxy)
        elif opt==3:
            loan(yxxy)
        elif opt==4:
            transactions_details_all(zxxz)
        elif opt==5:
            exit(0)

def function()
    while True:
        try:
            print("\n1. check balance")
            print("2. Deposit account")
            print("3. Withdraw account")
            print("4. transactions_details_all")
            print("5. Transfer fund")
            print("6. log out ")
            ch=int(input("\nEnter your choice(1/2/3/4)= "))
            if ch==1:
                check_balance(zxxz)
            elif ch==2:
                deposit(zxxz)
            elif ch==3:
                withdrawal(zxxz)
            elif ch==4:
                transactions_details_all(zxxz)
            elif ch==5:
                exit()
            else:
                print("invalid choice")
        except ValueError:
            print("invalid")


def user_login(x):
    while True:
        namee=input("Enter your User Name: ")
        passw=input("Enter your Password: ")

        c.execute("SELECT * FROM Customer_account WHERE id=? AND User_name=? AND Password=?",(x,namee,passw))
        user=c.fetchone()
        if user:
            print("\nlogin successful")
            break
        else:
            print("invalid credentials")
            return
    while True:
        try:
            print("\n1. check balance")
            print("2. Deposit account")
            print("3. Withdraw account")
            print("4. transactions_details_all")
            print("5. Transfer fund")
            print("6. log out ")
            ch=int(input("\nEnter your choice(1/2/3/4)= "))
            if ch==1:
                check_balance(zxxz)
            elif ch==2:
                deposit(zxxz)
            elif ch==3:
                withdrawal(zxxz)
            elif ch==4:
                transactions_details_all(zxxz)
            elif ch==5:
                exit()
            elif ch==6:
                function()
            else:
                print("invalid choice")
        except ValueError:
            print("invalid")


def main_menu():
    print("\n----- BANK MANAGEMENT SYSTEM -----")
    print("1. Manager Login")
    print("2. Customer Login")
    print("3. New Customer Registration")
    print("4. Exit")
    while True:
        try:
            ch=int(input("\nEnter your choice(1/2/3/4)="))
            if ch==1:
                manager_login()
            elif ch==2:
                global zxxz
                zxxz = int(input("\nEnter customer ID: "))
                user_login(zxxz)
            elif ch==3:
                customer_registration()
            elif ch==4:
                exit()
            else:
                print("invalid choice")
        except ValueError:
            print("\nInvalid")

# main()
