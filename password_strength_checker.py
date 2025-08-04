import streamlit as st
import re

# ----- Custom Page Setup -----
st.set_page_config(page_title="Password Strength Checker", page_icon="🔒")

# ----- Custom CSS Styling -----
st.markdown("""
    <style>
        .stApp {
            background-color:#rgb(14, 17, 23);  
        }
    </style>
""", unsafe_allow_html=True)


# ----- Title and Intro -----
st.title("🔒 Password Strength Checker")
st.markdown("""
## Welcome to the ultimate password strength checker! 👋  
Use this simple tool to check your password strength and get suggestions on how to make it stronger.  
We will give you helpful tips to create a **Strong Password** 🔐.
""")

# ----- Input -----
with st.container():
    password = st.text_input("🔑 Enter your Password", type="password")

feedback = []
score = 0

# ----- Password Analysis -----
if password:
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("❌ Password should be at least 8 characters long.")

    if re.search(r'[A-Z]', password) and re.search(r'[a-z]', password):
        score += 1
    else:
        feedback.append("❌ Include both UPPERCASE and lowercase characters.")

    if re.search(r'\d', password):
        score += 1
    else:
        feedback.append("❌ Include at least one number (0–9).")

    if re.search(r'[!@#$%&*]', password):
        score += 1
    else:
        feedback.append("❌ Add at least one special character (!@#$%&*).")

    # Strength label
    strength_labels = ["Very Weak", "Weak", "Moderate", "Strong", "Very Strong"]
    colors = ["#ff4d4d", "#ff944d", "#ffd11a", "#99e699", "#33cc33"]

    st.markdown(f"### 🧠 Password Strength: <span style='color:{colors[score]}'><b>{strength_labels[score]}</b></span>", unsafe_allow_html=True)

    # Strength Bar
    st.progress(score / 4)

    # Show feedback
    st.markdown("## 🛠️ Improvement Suggestions:")
    for tip in feedback:
        if tip.startswith("❌"):
            st.error(tip)
    if score == 4:
        st.success("✅ Your password is strong! Great job! 🎉")
        st.balloons()
    elif score == 3:
        st.warning("🟡 Your password is okay, but can be stronger.")
    elif score < 3:
        st.error("🔴 Your password is weak. Please improve it.")
else:
    st.info("Please enter your password above to begin checking.")
