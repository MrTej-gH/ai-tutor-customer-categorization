# memory_manager.py
import json, os

class MemoryManager:
    def __init__(self, path):
        self.path = path
        if not os.path.exists(path):
            with open(path, 'w') as f:
                json.dump({'user_corrections': {}}, f)

    def load_memory(self):
        with open(self.path, 'r') as f:
            return json.load(f)

    def save_memory(self, data):
        with open(self.path, 'w') as f:
            json.dump(data, f, indent=2)

    def update_memory(self, query, category):
        data = self.load_memory()
        data['user_corrections'][query] = category
        self.save_memory(data)

    def check_memory(self, query):
        data = self.load_memory()
        return data['user_corrections'].get(query)
