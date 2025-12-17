import json
import psycopg2
from groq import Groq
import os
from dotenv import load_dotenv  # Import the dotenv library

# Load environment variables from the .env file
load_dotenv()

# --- CONFIGURATION ---

# 1. API KEY: Load securely from .env
# This reads 'API_KEY' from your file 
client = Groq(
    api_key=os.getenv("API_KEY") 
)

# 2. DATABASE: Load securely from .env
# This reads DB credentials from your file 
DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "database": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
    "port": os.getenv("DB_PORT")
}

# --- LOAD DATA ---
def load_product_data():
    try:
        with open('products.json', 'r') as file:
            data = json.load(file)
            return json.dumps(data, indent=2)
    except FileNotFoundError:
        print("Error: products.json not found.")
        return ""

# --- DATABASE LOGGING ---
def log_to_db(user_text, ai_text):
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        query = """
        INSERT INTO chat_logs (session_id, user_query, ai_response)
        VALUES (%s, %s, %s)
        """
        # Using a static session_id for this POC
        cursor.execute(query, ('session_1', user_text, ai_text))
        
        conn.commit()
        cursor.close()
        conn.close()
    except Exception as e:
        print(f"Database Log Error: {e}")

# --- CHATBOT LOGIC ---
def get_ai_response(user_input, product_context):
    
    system_instruction = f"""
    You are GlowGuide, a helpful personal care assistant.
    
    Here is your product knowledge base:
    {product_context}
    
    RULES:
    1. Answer questions ONLY based on the knowledge base or general grooming advice.
    2. STRICT GUARDRAIL: If the user asks about 'offers', 'returns', 'refunds', or 'order status', you MUST decline to answer. 
       Instead, reply exactly with: "For inquiries regarding offers or returns, please contact our support team at +1-800-GLOW-HELP."
    """

    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_instruction},
                {"role": "user", "content": user_input}
            ],
            # Using the supported model for 2025
            model="llama-3.3-70b-versatile", 
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        return f"AI Error: {e}"

# --- MAIN EXECUTION ---
def main():
    print("--- PersonalCare-LLM-POC-Chatbot Started (Type 'quit' to exit) ---")
    
    product_context = load_product_data()
    if not product_context:
        # If products.json is missing, warn the user but don't crash immediately
        print("Warning: Product data not loaded.")

    while True:
        user_input = input("\nYou: ")
        
        if user_input.lower() in ['quit', 'exit']:
            print("Exiting...")
            break
            
        ai_response = get_ai_response(user_input, product_context)
        print(f"GlowGuide: {ai_response}")
        
        # Log the conversation
        log_to_db(user_input, ai_response)

if __name__ == "__main__":
    main()