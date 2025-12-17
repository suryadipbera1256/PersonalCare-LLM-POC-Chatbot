import psycopg2

# Connect to your new database
try:
    conn = psycopg2.connect(
        host="localhost",
        database="chatbot_db",
        user="postgres",       # Default user
        password="Suryadip@123" # The password you set in Step 1
    )
    print("✅ Successfully connected to the database!")
    conn.close()
except Exception as e:
    print(f"❌ Connection failed: {e}")