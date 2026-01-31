import numpy as np
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st
import base64


st.title(" **  Welcome to Coding World !  **")
st.sidebar.title("Profile")

intro = st.sidebar.selectbox("View :",["Name","Contact number","Email","College Name"])
if st.sidebar.selectbox =="Name":
    st.text_input("")
    st.write("ENetr Your name")
    st.success("Thanks")
st.title("What You want to learn ?")
fav_lang = st.radio("Select your Language",["Python","java","java script","C++","C"])
if fav_lang == "C++":
    st.success("Good choice")
else:
    st.success("Unique choice")
add_lang = st.checkbox("Language")
if add_lang:
    st.write(f"Wow! I think your favourite language is {fav_lang} .")
# Local image or URL
image_path = "pic.jpg"  # or a URL like "https://example.com/pic.jpg"

# Show image in sidebar
st.sidebar.image(image_path, use_column_width=True)

# Main content
st.title("Main Content")


st.markdown("""
    <style>
    body {
      background-color: #ffffff;
      font-family: Arial, sans-serif;
      display: flex;
      justify-content: center;
      align-items: center;
      height: 100dvh;
      margin: 0;
    }

    .login-container {
      background: #fff;
      padding: 3rem;
      border-radius: 12px;
      box-shadow: 0 2px 10px rgba(0,0,0,0.1);
      width: 300px;
      text-align: center;
      animation: fadeIn 2s ease;
      margin: auto;
    }

    .avatar {
      width: 100px;
      height: 100px;
      border-radius: 50%;
      margin-bottom: 1rem;
      transition: 0.3s ease;
    }

    .login-form {
      text-align: left;
    }

    .login-form label {
      display: block;
      font-weight: bold;
      margin-bottom: 5px;
    }

    .login-form input[type="email"],
    .login-form input[type="password"] {
      width: 100%;
      padding: 10px;
      margin-bottom: 15px;
      border: 2px solid #ccc;
      border-radius: 5px;
      box-sizing: border-box;
      transition: border 0.3s;
    }

    .login-form input:focus {
      border-color: #007bff;
      outline: none;
    }

    .password-wrapper {
      display: flex;
      justify-content: space-between;
      align-items: center;
    }

    .show-password {
      font-size: 0.9rem;
      display: flex;
      align-items: center;
      gap: 5px;
    }

    .login-button {
      width: 100%;
      padding: 10px;
      background-color: #007bff;
      color: white;
      font-weight: bold;
      border: none;
      border-radius: 5px;
      cursor: pointer;
      transition: background-color 0.3s, transform 0.2s;
    }

    .login-button:hover {
      background-color: #0056b3;
      transform: scale(1.02);
    }

    @keyframes fadeIn {
      from { opacity: 0; transform: translateY(20px); }
      to { opacity: 1; transform: translateY(0); }
    }
    </style>
""", unsafe_allow_html=True)

# -------- Avatar Logic with Session State --------
if "show_open_eye" not in st.session_state:
    st.session_state.show_open_eye = True

# Sample avatars: replace with your own URLs or local base64
avatar_open_url = "avatar-open.png"
avatar_closed_url = "avatar-closed.png"
avatar_to_use = avatar_open_url if st.session_state.show_open_eye else avatar_closed_url

# -------- Layout --------
st.markdown('<div class="login-container">', unsafe_allow_html=True)
st.markdown(f'<img src="{avatar_to_use}" class="avatar">', unsafe_allow_html=True)
st.markdown('<div class="login-form">', unsafe_allow_html=True)

# Email field
email = st.text_input("Email", placeholder="domain@gmail.com")

# Password field
show = st.checkbox("Show Password")
st.session_state.show_open_eye = not show
password = st.text_input("Password", type="default" if show else "password")

# Login button
login = st.button("Log In")
if login:
    if email and password:
        st.success("✅ Login successful!")
    else:
        st.error("❌ Please fill in both fields.")

st.markdown('</div>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)
