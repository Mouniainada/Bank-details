import streamlit as st
import os

FILE_NAME = "account_details.txt"

# ----------------------------
# Helper Functions
# ----------------------------
def read_accounts():
    accounts = []
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            for line in file:
                accounts.append(line.strip().split(","))
    return accounts


def write_accounts(accounts):
    with open(FILE_NAME, "w") as file:
        for acc in accounts:
            file.write(",".join(acc) + "\n")


# ----------------------------
# UI TITLE
# ----------------------------
st.title("🏦 Multi-User ATM System")

menu = ["Add Account", "View Accounts", "Login"]
choice = st.sidebar.selectbox("Menu", menu)

# ----------------------------
# ADD ACCOUNT
# ----------------------------
if choice == "Add Account":
    st.subheader("➕ Create New Account")

    acc_no = st.text_input("Account Number")
    pin = st.text_input("Create PIN", type="password")
    name = st.text_input("Account Holder Name")
    branch = st.text_input("Branch")
    balance = st.number_input("Initial Balance", min_value=0.0)

    if st.button("Create Account"):
        with open(FILE_NAME, "a") as file:
            file.write(f"{acc_no},{pin},{name},{branch},{balance}\n")
        st.success("✅ Account Created Successfully")


# ----------------------------
# VIEW ALL ACCOUNTS
# ----------------------------
elif choice == "View Accounts":
    st.subheader("📄 All Accounts")

    accounts = read_accounts()

    if not accounts:
        st.warning("No records found")
    else:
        for acc in accounts:
            st.info(f"""
            🆔 Account: {acc[0]}  
            👤 Name: {acc[2]}  
            🏢 Branch: {acc[3]}  
            💰 Balance: ₹{acc[4]}
            """)


# ----------------------------
# LOGIN
# ----------------------------
elif choice == "Login":
    st.subheader("🔐 Login")

    acc_no = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Login"):
        accounts = read_accounts()
        for acc in accounts:
            if acc[0] == acc_no and acc[1] == pin:
                st.success("✅ Login Successful")
                st.session_state["user"] = acc_no
                break
        else:
            st.error("❌ Invalid credentials")

# ----------------------------
# AFTER LOGIN MENU
# ----------------------------
if "user" in st.session_state:
    st.sidebar.subheader("💳 Account Menu")
    action = st.sidebar.radio("Select Action", ["Deposit", "Withdraw", "Logout"])

    accounts = read_accounts()

    # ------------------------
    # DEPOSIT
    # ------------------------
    if action == "Deposit":
        st.subheader("💰 Deposit Money")

        amount = st.number_input("Enter Amount", min_value=0.0)

        if st.button("Deposit"):
            for acc in accounts:
                if acc[0] == st.session_state["user"]:
                    acc[4] = str(float(acc[4]) + amount)
                    st.success("✅ Deposit Successful")
                    break

            write_accounts(accounts)

    # ------------------------
    # WITHDRAW
    # ------------------------
    elif action == "Withdraw":
        st.subheader("💸 Withdraw Money")

        amount = st.number_input("Enter Amount", min_value=0.0)

        if st.button("Withdraw"):
            for acc in accounts:
                if acc[0] == st.session_state["user"]:
                    balance = float(acc[4])

                    if amount > balance:
                        st.error("❌ Insufficient Balance")
                    else:
                        acc[4] = str(balance - amount)
                        st.success("✅ Withdraw Successful")
                    break

            write_accounts(accounts)

    # ------------------------
    # LOGOUT
    # ------------------------
    elif action == "Logout":
        st.session_state.pop("user")
        st.warning("👋 Logged out")