import datetime

def log_action(action):
    with open("actions.log", "a", encoding="utf-8") as f:
        f.write(f"{datetime.datetime.now()} — {action}\n")