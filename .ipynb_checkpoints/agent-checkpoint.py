# agent.py
from reasoning_engine import ReasoningEngine
from memory_manager import MemoryManager

class AgenticTutor:
    def __init__(self, reasoning_engine):
        self.reasoner = reasoning_engine
        self.memory = MemoryManager('memory/user_memory.json')

    def process_query(self, query):
        # Step 1: Check user memory for prior correction
        memory_cat = self.memory.check_memory(query)
        if memory_cat:
            return {
                'category': memory_cat,
                'reasoning': ["Found prior correction in memory."],
                'examples': None
            }

        # Step 2: Run reasoning engine
        result = self.reasoner.classify_with_reasoning(query)
        return result

    def handle_feedback(self, query, correct_category):
        self.memory.update_memory(query, correct_category)
        return f"✅ Stored correction: '{query}' → '{correct_category}'"

    def answer_why_not(self, query, predicted, alternative):
        return (f"This transaction fits '{predicted}' because of its keywords and pattern. "
                f"'{alternative}' usually includes different types of vendors or keywords.")
