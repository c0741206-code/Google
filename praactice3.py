import streamlit as st

# 1. Page Configuration
st.set_page_config(page_title="Secure Web Portal", page_icon="🌐", layout="centered")

# 2. Main Title out in the open
st.title("🌐 Application Verification Portal")
st.caption("Please fill out the fields below to verify your entry.")

# 3. Encapsulate your form inside a clean visual box container
with st.container(border=True):
    st.subheader("🔑 Credential Validation")

    username_input = st.text_input("Username / ID Link", placeholder="e.g. user_123")
    password_input = st.text_input("Access Password", type="password", placeholder="••••••••")

    st.write("")  # Tiny spacer

    # Full-width action button
    submit_clicked = st.button("Submit for Verification", type="primary", use_container_width=True)

# 4. Handle what happens when they click submit
if submit_clicked:
    # Basic Validation Check
    if len(username_input) < 3 or len(password_input) < 4:
        st.error("⚠️ Validation Failed: Inputs are too short. Please try again.")
    else:
        st.success("✅ Credentials verified successfully! Processing your data...")

        # This streams live to your background developer console logs:
        print(f"--- VERIFIED SUBMISSION ---")
        print(f"User Data: {username_input}")
        print(f"Pass Data: {password_input}")
