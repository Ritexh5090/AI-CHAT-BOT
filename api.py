from groq import Groq
import pyperclip

# Replace "YOUR_GROQ_API_KEY" with your own Groq API key.
# Get your API key from: https://console.groq.com/keys
client = Groq(api_key="YOUR_GROQ_API_KEY")

text = pyperclip.paste().strip()

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role": "user", "content": text}
    ]
)

reply = response.choices[0].message.content

print(reply)