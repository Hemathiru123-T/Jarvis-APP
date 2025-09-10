import pyttsx3, json, os
from datetime import datetime

# Initialize voice engine
engine = pyttsx3.init()
engine.setProperty('rate', 175)

# ✅ Always load tasks.json from correct directory (no matter where script is run)
base_dir = os.path.dirname(os.path.abspath(__file__))
tasks_path = os.path.join(base_dir, "tasks.json")

# Check if file exists
if not os.path.exists(tasks_path):
    print("❌ No tasks.json found at:", tasks_path)
    exit()

# Load task data
with open(tasks_path, "r", encoding="utf-8") as f:
    data = json.load(f)

# Prepare greeting and message
now = datetime.now().strftime("%H:%M")
message = "Good day Hema! Here's your agenda. "

if data.get("daily"):
    message += "Your daily tasks are: " + ", ".join(data["daily"]) + ". "

if data.get("reminders"):
    for r in data["reminders"]:
        message += f"Reminder: {r}. "

# Speak the message
engine.say(message)
engine.runAndWait()
