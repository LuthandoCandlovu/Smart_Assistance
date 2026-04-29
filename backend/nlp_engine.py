import spacy
import json
from datetime import datetime
import os

nlp = spacy.load("en_core_web_sm")

HABITS_FILE = "habits.json"
LAST_SUGGESTION_FILE = "last_suggestion.json"

def load_habits():
    if os.path.exists(HABITS_FILE):
        with open(HABITS_FILE, "r") as f:
            return json.load(f)
    return {"frequent_actions": [], "last_command_time": None}

def save_habits(habits):
    with open(HABITS_FILE, "w") as f:
        json.dump(habits, f, indent=2)

def load_last_suggestion():
    if os.path.exists(LAST_SUGGESTION_FILE):
        with open(LAST_SUGGESTION_FILE, "r") as f:
            return json.load(f)
    return {"last_suggestion_time": None, "last_suggestion_type": None}

def save_last_suggestion(data):
    with open(LAST_SUGGESTION_FILE, "w") as f:
        json.dump(data, f)

def get_context():
    hour = datetime.now().hour
    if hour < 12:
        time_of_day = "morning"
    elif hour < 18:
        time_of_day = "afternoon"
    else:
        time_of_day = "evening"
    weekday = datetime.now().strftime("%A")
    return {"time_of_day": time_of_day, "hour": hour, "weekday": weekday}

def process_command(text: str) -> str:
    doc = nlp(text.lower())
    context = get_context()
    habits = load_habits()

    # Learn habits
    habits["last_command_time"] = datetime.now().isoformat()
    if "study" in text:
        if "study" not in habits.get("frequent_actions", []):
            habits.setdefault("frequent_actions", []).append("study")
    elif "weather" in text:
        if "weather" not in habits.get("frequent_actions", []):
            habits.setdefault("frequent_actions", []).append("weather")
    save_habits(habits)

    # Intent recognition
    if "remind" in text or "reminder" in text:
        reminder_text = text.replace("remind me to", "").strip()
        return f"Okay, I'll remind you to {reminder_text} later."

    elif "study" in text:
        if context["time_of_day"] == "evening":
            return "It's evening, great time to study. Want me to set a 2‑hour timer?"
        else:
            return f"Good {context['time_of_day']}! Try to study later in the evening."

    elif "weather" in text:
        return "Right now it's 22°C and partly cloudy. No rain expected today."

    elif "how are you" in text:
        return "I'm functioning perfectly! Ready to help."

    else:
        return f"I heard: '{text}'. Try 'remind me to...', 'study', or 'weather'."

def get_proactive_suggestion():
    habits = load_habits()
    context = get_context()
    last_sug = load_last_suggestion()

    # Limit to one suggestion every 10 minutes
    if last_sug["last_suggestion_time"]:
        last_time = datetime.fromisoformat(last_sug["last_suggestion_time"])
        if (datetime.now() - last_time).seconds < 600:
            return None

    if context["time_of_day"] == "evening" and "study" in habits.get("frequent_actions", []):
        save_last_suggestion({"last_suggestion_time": datetime.now().isoformat(), "last_suggestion_type": "study"})
        return "You usually study in the evening. Want me to start a study session?"

    if context["weekday"] == "Monday" and "study" not in last_sug.get("last_suggestion_type", ""):
        save_last_suggestion({"last_suggestion_time": datetime.now().isoformat(), "last_suggestion_type": "monday"})
        return "Happy Monday! Remember to plan your study goals for the week."

    return None
