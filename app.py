import streamlit as st
import json
import psycopg2
import os
from groq import Groq
from dotenv import load_dotenv

# SETUP & CONFIGURATION ---
load_dotenv()

# Page Config (Tab Title & Icon)
st.set_page_config(page_title="Lili", page_icon="🙋‍♀️")

# Load API Key & DB Credentials
client = Groq(api_key=os.getenv("API_KEY"))

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "database": os.getenv("DB_NAME", "chatbot_db"),
    "user": os.getenv("DB_USER", "postgres"),
    "password": os.getenv("DB_PASSWORD", "Suryadip@123"), # Fallback if .env fails
    "port": os.getenv("DB_PORT", "5432")
}

# HELPER FUNCTIONS ---

@st.cache_data # Caches this function so we don't reload the file every second
def load_product_data():
    """Loads the dummy product knowledge base."""
    try:
        with open('products.json', 'r') as file:
            data = json.load(file)
            return json.dumps(data, indent=2)
    except FileNotFoundError:
        return ""

def log_to_db(user_text, ai_text):
    """Saves conversation to PostgreSQL."""
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        cursor = conn.cursor()
        query = "INSERT INTO chat_logs (session_id, user_query, ai_response) VALUES (%s, %s, %s)"
        # We use 'streamlit_session' as the ID for now
        cursor.execute(query, ('streamlit_session', user_text, ai_text))
        conn.commit()
        cursor.close()
        conn.close()
    except Exception as e:
        st.error(f"Database Log Error: {e}")

def get_ai_response(user_input, product_context):
    """Sends prompt to Groq LLM with guardrails."""
    system_instruction = f"""
    You are Lili, a helpful personal care assistant.
    
    Here is your product knowledge base:
    {product_context}
    
    RULES:
    1. Answer questions ONLY based on the knowledge base or general grooming advice.
    2. STRICT GUARDRAIL: If the user asks about 'offers', 'returns', 'refunds', or 'order status', you MUST decline to answer. 
       Instead, reply exactly with: "For inquiries regarding offers or returns, please contact our support team at +91-9547197329-HELP."
    """
    
    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_instruction},
                {"role": "user", "content": user_input}
            ],
            model="llama-3.3-70b-versatile", 
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        return f"I encountered an error: {e}"

# --- 3. STREAMLIT UI LAYOUT ---

st.title("✨ GlowGuide AI")
st.markdown("Your personal assistant for grooming and skincare advice.")

# Load Data
product_context = load_product_data()

# Initialize Chat History in Session State
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --- 4. HANDLE USER INPUT ---
if prompt := st.chat_input("Ask about face wash, serums, or grooming tips..."):
    
    # Display User Message
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Save to history
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Generate AI Response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = get_ai_response(prompt, product_context)
            st.markdown(response)
    
    # Save AI Response to history
    st.session_state.messages.append({"role": "assistant", "content": response})
    
    # Log to Database (happens in background)
    log_to_db(prompt, response)