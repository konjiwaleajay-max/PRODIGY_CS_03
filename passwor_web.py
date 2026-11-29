import streamlit as st
import re

st.title("🔐 Password Strength Checker")

password = st.text_input("Enter your password", type="password")

def check_password(password):
    strength = 0

    # Conditions
    if len(password) >= 8:
        strength += 1
    if re.search(r"[a-z]", password):
        strength += 1
    if re.search(r"[A-Z]", password):
        strength += 1
    if re.search(r"[0-9]", password):
        strength += 1
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        strength += 1

    # Result
    if strength <= 2:
        return "❌ Weak"
    elif strength <= 4:
        return "⚠️ Medium"
    else:
        return "✅ Strong"


if st.button("Check Strength"):
    if password:
        result = check_password(password)
        st.success("Password Strength: " + result)
    else:
        st.warning("Please enter a password")