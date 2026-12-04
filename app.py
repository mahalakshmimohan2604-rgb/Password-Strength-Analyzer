import streamlit as st
import string

st.set_page_config(page_title="Password Analyzer")

st.title("Password Strength Analyzer")
st.write("Check how strong your password is.")

password = st.text_input(
    "Enter your password",
    type="password"
)

if st.button("Analyze Password"):

    score = 0
    suggestions = []

    if len(password) >= 12:
        score += 1
    else:
        suggestions.append("Use at least 12 characters")

    if any(c.isupper() for c in password):
        score += 1
    else:
        suggestions.append("Add uppercase letters")

    if any(c.islower() for c in password):
        score += 1
    else:
        suggestions.append("Add lowercase letters")

    if any(c.isdigit() for c in password):
        score += 1
    else:
        suggestions.append("Add numbers")

    if any(c in string.punctuation for c in password):
        score += 1
    else:
        suggestions.append("Add special symbols")

    common = ["password", "123456", "qwerty", "admin"]

    if password.lower() not in common:
        score += 1
    else:
        suggestions.append("Avoid common passwords")

    if score == 6:
        st.success("Strong Password!")
    elif score >= 4:
        st.warning("Medium Password!")
    else:
        st.error("Weak Password!")

    st.write("Score:", score, "/ 6")

    st.subheader("Suggestions")

    for item in suggestions:
        st.write("•", item)
