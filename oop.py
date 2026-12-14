

import streamlit as st
import json
import random
import string
from pathlib import Path


# =========================================================
# BANK CLASS
# =========================================================

class Bank:

    database = "data.json"
    data = []

    # -----------------------------------------------------
    # Load existing data
    # -----------------------------------------------------
    @classmethod
    def load_data(cls):
        try:
            if Path(cls.database).exists():

                with open(cls.database, "r") as file:
                    content = file.read().strip()

                    if content:
                        cls.data = json.loads(content)
                    else:
                        cls.data = []

            else:
                cls.data = []

        except Exception as error:
            st.error(f"Error loading data: {error}")
            cls.data = []

    # -----------------------------------------------------
    # Save data
    # -----------------------------------------------------
    @classmethod
    def update_database(cls):

        try:
            with open(cls.database, "w") as file:
                json.dump(cls.data, file, indent=4)

        except Exception as error:
            st.error(f"Error saving data: {error}")

    # -----------------------------------------------------
    # Generate account number
    # -----------------------------------------------------
    @classmethod
    def account_generate(cls):

        while True:

            letters = random.choices(string.ascii_uppercase, k=3)
            numbers = random.choices(string.digits, k=3)

            account_number = "".join(letters + numbers)

            # Make sure account number is unique
            if not any(
                user["accountNO."] == account_number
                for user in cls.data
            ):
                return account_number

    # -----------------------------------------------------
    # Find account
    # -----------------------------------------------------
    @classmethod
    def find_account(cls, account_number, pin):

        for user in cls.data:

            if (
                user["accountNO."] == account_number
                and user["pin"] == pin
            ):
                return user

        return None

    # -----------------------------------------------------
    # Create account
    # -----------------------------------------------------
    @classmethod
    def create_account(cls, name, age, email, pin):

        if age < 18:
            return False, "You must be at least 18 years old."

        if len(str(pin)) != 4:
            return False, "PIN must contain exactly 4 digits."

        account_number = cls.account_generate()

        user = {
            "name": name,
            "age": age,
            "email": email,
            "pin": pin,
            "accountNO.": account_number,
            "balance": 0
        }

        cls.data.append(user)
        cls.update_database()

        return True, account_number

    # -----------------------------------------------------
    # Deposit
    # -----------------------------------------------------
    @classmethod
    def deposit(cls, account_number, pin, amount):

        user = cls.find_account(account_number, pin)

        if user is None:
            return False, "Invalid account number or PIN."

        if amount <= 0:
            return False, "Amount must be greater than 0."

        if amount > 10000:
            return False, "Maximum deposit allowed is 10,000."

        user["balance"] += amount

        cls.update_database()

        return True, user["balance"]

    # -----------------------------------------------------
    # Withdraw
    # -----------------------------------------------------
    @classmethod
    def withdraw(cls, account_number, pin, amount):

        user = cls.find_account(account_number, pin)

        if user is None:
            return False, "Invalid account number or PIN."

        if amount <= 0:
            return False, "Amount must be greater than 0."

        if amount > user["balance"]:
            return False, "Insufficient balance."

        user["balance"] -= amount

        cls.update_database()

        return True, user["balance"]

    # -----------------------------------------------------
    # Get account details
    # -----------------------------------------------------
    @classmethod
    def get_details(cls, account_number, pin):

        return cls.find_account(account_number, pin)

    # -----------------------------------------------------
    # Update account
    # -----------------------------------------------------
    @classmethod
    def update_account(
        cls,
        account_number,
        pin,
        name,
        email,
        new_pin
    ):

        user = cls.find_account(account_number, pin)

        if user is None:
            return False, "Invalid account number or PIN."

        if name:
            user["name"] = name

        if email:
            user["email"] = email

        if new_pin:

            if len(str(new_pin)) != 4:
                return False, "New PIN must contain exactly 4 digits."

            user["pin"] = new_pin

        cls.update_database()

        return True, "Account details updated successfully."

    # -----------------------------------------------------
    # Delete account
    # -----------------------------------------------------
    @classmethod
    def delete_account(cls, account_number, pin):

        user = cls.find_account(account_number, pin)

        if user is None:
            return False, "Invalid account number or PIN."

        if user["balance"] != 0:
            return False, "You can only delete an account with zero balance."

        cls.data.remove(user)

        cls.update_database()

        return True, "Account deleted successfully."


# =========================================================
# LOAD DATABASE
# =========================================================

Bank.load_data()


# =========================================================
# STREAMLIT PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Bank Management System",
    page_icon="🏦",
    layout="centered"
)


# =========================================================
# TITLE
# =========================================================

st.title("🏦 Bank Management System")

st.write(
    "A simple Bank Management System built with "
    "Python, JSON and Streamlit."
)


# =========================================================
# SIDEBAR MENU
# =========================================================

st.sidebar.title("Bank Menu")

option = st.sidebar.radio(
    "Choose an operation:",
    [
        "Create Account",
        "Deposit Money",
        "Withdraw Money",
        "Account Details",
        "Update Details",
        "Delete Account"
    ]
)


# =========================================================
# CREATE ACCOUNT
# =========================================================

if option == "Create Account":

    st.header("📝 Create New Account")

    name = st.text_input("Enter your name")

    age = st.number_input(
        "Enter your age",
        min_value=1,
        max_value=120,
        step=1
    )

    email = st.text_input("Enter your email")

    pin = st.text_input(
        "Create 4-digit PIN",
        type="password",
        max_chars=4
    )

    if st.button("Create Account"):

        if not name:
            st.error("Please enter your name.")

        elif not email:
            st.error("Please enter your email.")

        elif len(pin) != 4 or not pin.isdigit():
            st.error("PIN must contain exactly 4 digits.")

        else:

            success, result = Bank.create_account(
                name,
                age,
                email,
                int(pin)
            )

            if success:

                st.success("🎉 Account created successfully!")

                st.info(
                    f"Your Account Number is: **{result}**"
                )

                st.warning(
                    "Please save your account number and PIN."
                )

            else:
                st.error(result)


# =========================================================
# DEPOSIT
# =========================================================

elif option == "Deposit Money":

    st.header("💰 Deposit Money")

    account_number = st.text_input(
        "Account Number"
    )

    pin = st.text_input(
        "PIN",
        type="password",
        max_chars=4
    )

    amount = st.number_input(
        "Deposit Amount",
        min_value=0.0,
        step=100.0
    )

    if st.button("Deposit Money"):

        if len(pin) != 4 or not pin.isdigit():

            st.error("Enter a valid 4-digit PIN.")

        else:

            success, result = Bank.deposit(
                account_number,
                int(pin),
                amount
            )

            if success:

                st.success(
                    "💰 Money deposited successfully!"
                )

                st.info(
                    f"New Balance: **{result}**"
                )

            else:
                st.error(result)


# =========================================================
# WITHDRAW
# =========================================================

elif option == "Withdraw Money":

    st.header("💸 Withdraw Money")

    account_number = st.text_input(
        "Account Number"
    )

    pin = st.text_input(
        "PIN",
        type="password",
        max_chars=4
    )

    amount = st.number_input(
        "Withdrawal Amount",
        min_value=0.0,
        step=100.0
    )

    if st.button("Withdraw Money"):

        if len(pin) != 4 or not pin.isdigit():

            st.error("Enter a valid 4-digit PIN.")

        else:

            success, result = Bank.withdraw(
                account_number,
                int(pin),
                amount
            )

            if success:

                st.success(
                    "💸 Money withdrawn successfully!"
                )

                st.info(
                    f"Remaining Balance: **{result}**"
                )

            else:
                st.error(result)


# =========================================================
# ACCOUNT DETAILS
# =========================================================

elif option == "Account Details":

    st.header("👤 Account Details")

    account_number = st.text_input(
        "Account Number"
    )

    pin = st.text_input(
        "PIN",
        type="password",
        max_chars=4
    )

    if st.button("Show Details"):

        if len(pin) != 4 or not pin.isdigit():

            st.error("Enter a valid 4-digit PIN.")

        else:

            user = Bank.get_details(
                account_number,
                int(pin)
            )

            if user is None:

                st.error(
                    "Account not found or incorrect PIN."
                )

            else:

                st.success("Account found!")

                st.write("### Personal Information")

                st.write(
                    f"**Name:** {user['name']}"
                )

                st.write(
                    f"**Age:** {user['age']}"
                )

                st.write(
                    f"**Email:** {user['email']}"
                )

                st.write(
                    f"**Account Number:** {user['accountNO.']}"
                )

                st.write(
                    f"**Balance:** {user['balance']}"
                )


# =========================================================
# UPDATE DETAILS
# =========================================================

elif option == "Update Details":

    st.header("✏️ Update Account Details")

    account_number = st.text_input(
        "Account Number"
    )

    pin = st.text_input(
        "Current PIN",
        type="password",
        max_chars=4
    )

    st.write("Leave a field empty if you don't want to change it.")

    new_name = st.text_input(
        "New Name"
    )

    new_email = st.text_input(
        "New Email"
    )

    new_pin = st.text_input(
        "New PIN",
        type="password",
        max_chars=4
    )

    if st.button("Update Account"):

        if len(pin) != 4 or not pin.isdigit():

            st.error("Enter a valid current PIN.")

        elif new_pin and (
            len(new_pin) != 4 or not new_pin.isdigit()
        ):

            st.error("New PIN must contain exactly 4 digits.")

        else:

            success, message = Bank.update_account(
                account_number,
                int(pin),
                new_name,
                new_email,
                int(new_pin) if new_pin else None
            )

            if success:

                st.success(message)

            else:

                st.error(message)


# =========================================================
# DELETE ACCOUNT
# =========================================================

elif option == "Delete Account":

    st.header("🗑️ Delete Account")

    st.warning(
        "⚠️ This action cannot be undone."
    )

    account_number = st.text_input(
        "Account Number"
    )

    pin = st.text_input(
        "PIN",
        type="password",
        max_chars=4
    )

    confirm = st.checkbox(
        "I understand that my account will be permanently deleted."
    )

    if st.button("Delete Account"):

        if not confirm:

            st.error(
                "Please confirm account deletion."
            )

        elif len(pin) != 4 or not pin.isdigit():

            st.error("Enter a valid 4-digit PIN.")

        else:

            success, message = Bank.delete_account(
                account_number,
                int(pin)
            )

            if success:

                st.success(message)

            else:

                st.error(message)