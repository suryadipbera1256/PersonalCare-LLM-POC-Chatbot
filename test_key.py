from groq import Groq

# PASTE KEY BELOW INSIDE THE QUOTES
# Make sure NO SPACES are before or after the key!
my_key = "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"

try:
    print("Testing key...")
    client = Groq(api_key=my_key)
    completion = client.chat.completions.create(
        messages=[{"role": "user", "content": "Say hello!"}],
        model="llama-3.3-70b-versatile",
    )
    print("✅ SUCCESS! The key works.")
    print("Response:", completion.choices[0].message.content)
except Exception as e:
    print("❌ FAILED. Error details:")
    print(e)