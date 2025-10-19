import json
import os

class StorageService:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))  # services/
    DATA_FILE = os.path.join(BASE_DIR, "..", "data", "tasks.json")

    def save_to_json(self, data):
        os.makedirs(os.path.dirname(self.DATA_FILE), exist_ok=True)
        with open(self.DATA_FILE, "w") as file:
            json.dump(data, file, indent=4)

    def read_from_json(self):
        if not os.path.exists(self.DATA_FILE):
            return []
        with open(self.DATA_FILE, "r") as file:
            return json.load(file)
