import streamlit as st

st.title("Simple ATM Machine")

CORRECT_PIN = 2005

if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False

if not st.session_state.authenticated:
    pin = st.text_input("Enter your 4-digit PIN", type="password", max_chars=4)
    if st.button("Submit PIN"):
        if pin == str(CORRECT_PIN):
            st.session_state.authenticated = True
            st.success("Welcome to our Bank!")
        else:
            st.error("Incorrect pin!")

if st.session_state.authenticated:
    if 'balance' not in st.session_state:
        st.session_state.balance = 1000.0

    menu = ["Check Balance", "Deposit Money", "Withdraw Money"]
    choice = st.radio("Select an option:", menu)

    if choice == "Check Balance":
        st.info(f"Your current balance is: {st.session_state.balance}")

    elif choice == "Deposit Money":
        amount = st.number_input("Enter amount to deposit:", min_value=0, step=100)
        if st.button("Deposit"):
            if amount > 0:
                st.session_state.balance += amount
                st.success(f"Deposited {amount}. New balance: {st.session_state.balance}")
            else:
                st.error("Invalid deposit amount.")

    elif choice == "Withdraw Money":
        amount = st.number_input("Enter amount to withdraw:", min_value=0, format="%.2f", key="withdraw")
        if st.button("Withdraw"):
            if amount > 0 and amount <= st.session_state.balance:
                st.session_state.balance -= amount
                st.success(f"Withdrawn {amount}. New balance: {st.session_state.balance}")
            elif amount > st.session_state.balance:
                st.error("Insufficient balance.")
            else:
                st.error("Invalid withdrawal amount.")
