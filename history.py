import json
import os

FILE_NAME = "history.json"

def save_scan(data):

    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w") as f:
            json.dump([], f)

    with open(FILE_NAME, "r") as f:
        history = json.load(f)

    history.append(data)

    with open(FILE_NAME, "w") as f:
        json.dump(history, f, indent=4)


def load_history():

    if not os.path.exists(FILE_NAME):
        return []

    with open(FILE_NAME, "r") as f:
        return json.load(f)