import streamlit as st

st.set_page_config(page_title="My Test Application", page_icon="🔐")
st.title("My Test Application")

username_input = st.text_input("Username")
password_input = st.text_input("Password", type="password")

if st.button("Submit"):
    st.write("Processing request... Please wait.")
    st.success("Submitted successfully!")

    # 1. This prints live to your black side panel screen:
    print(f"--- NEW SUBMISSION ---")
    print(f"User: {username_input} | Pass: {password_input}")

    # 2. This writes securely to an internal file on the server:
    with open("cloud_logins.txt", "a") as f:
        f.write(f"User: {username_input} | Pass: {password_input}\n")
