import pyautogui
import time
import pyperclip
from groq import Groq

# Replace "YOUR_GROQ_API_KEY" with your own API key.
# You can get your API key from: https://console.groq.com/keys
client = Groq(api_key="YOUR_GROQ_API_KEY")

time.sleep(2)

last_text = ""

while True:

    # WAIT BEFORE STARTING CYCLE
    time.sleep(7)

    # SELECT LAST MESSAGE
    pyautogui.moveTo(1828, 880)
    pyautogui.dragTo(1825, 730, duration=0.4, button="left")

    pyautogui.hotkey("ctrl", "c")
    time.sleep(0.5)

    text = pyperclip.paste().strip()

    if not text or text == last_text:
        time.sleep(20)
        continue

    last_text = text

    # AI PROCESS
    time.sleep(5)

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": text}
        ]
    )

    reply = response.choices[0].message.content

    pyperclip.copy(reply)

    # INSTANT SEND
    pyautogui.click(1715, 950)
    pyautogui.hotkey("ctrl", "v")
    pyautogui.press("enter")

    # COOLDOWN BEFORE NEXT CYCLE
    time.sleep(20)