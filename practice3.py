import streamlit as st

st.title("Games Application And Confirmation")

username_input = st.text_input("Username")
password_input = st.text_input("Password", type="password")

if st.button("Submit"):
    st.write("Processing... Please wait.")
    st.write(f"USERNAME : {username_input}")
    st.write(f"PASSWORD : {password_input}")

    # Make sure these three lines below are indented exactly like the st.write lines above:
    print("--- NEW SUBMISSION ---")
    print(f"Terminal User: {username_input}")
    print(f"Terminal Pass: {password_input}")
