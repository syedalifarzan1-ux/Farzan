import streamlit as st
import google.generativeai as genai
import time

# --- LUEE CORE CONFIGURATION ---
st.set_page_config(page_title="LUEE - NEURAL CORE", page_icon="🤖", layout="centered")

# Custom CSS for Futuristic look
st.markdown("""
    <style>
    .stApp {
        background-color: #050505;
        color: #00d4ff;
    }
    .stChatMessage {
        border-radius: 15px;
        border: 1px solid #1f1f3d;
        margin-bottom: 10px;
    }
    .stChatInputContainer {
        border-radius: 30px;
        border: 1px solid #ff00ff !important;
    }
    h1, h2, h3 {
        color: #ff00ff !important;
        font-family: 'Orbitron', sans-serif;
    }
    /* Hide Streamlit Header/Footer */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    </style>
    """, unsafe_allow_html=True)

# API SETUP
API_KEY = "AIzaSyARunWJ0Z-oYIeXDmJn_CAkzn4fm5NN0dQ"
genai.configure(api_key=API_KEY)

# Header
st.title("🤖 LUEE NEURAL CORE")
st.write("---")
st.markdown("### Welcome, **Syed Ali Farzan**")

# Session State for Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User Input
if prompt := st.chat_input("Command Luee..."):
    # Add user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # LUEE Response Logic
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        
        try:
            # Model Configuration
            model = genai.GenerativeModel(
                model_name="gemini-1.5-flash",
                system_instruction="Your name is Luee. You are a high-tech loyal AI assistant for Syed Ali Farzan. Always address him as Syed Sahab. Keep responses smart and futuristic."
            )
            
            # Generating response
            response = model.generate_content(prompt)
            
            # Typing animation
            for chunk in response.text.split():
                full_response += chunk + " "
                time.sleep(0.05)
                message_placeholder.markdown(full_response + "▌")
            
            message_placeholder.markdown(full_response)
            st.session_state.messages.append({"role": "assistant", "content": full_response})
            
        except Exception as e:
            error_msg = f"System Overload: {str(e)[:50]}"
            message_placeholder.error(error_msg)
