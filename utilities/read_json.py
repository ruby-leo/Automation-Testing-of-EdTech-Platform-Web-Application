import json
import os

# Utility helper that reads and parses JSON configuration data (like URLs and timeouts)
def get_config():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(current_dir, "..", "config", "config.json")
    with open(file_path, "r") as file:
        return json.load(file)