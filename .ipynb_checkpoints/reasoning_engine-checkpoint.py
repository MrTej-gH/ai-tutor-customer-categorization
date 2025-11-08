# reasoning_engine.py
from rules import rule_classify

class ReasoningEngine:
    def __init__(self, searcher):
        self.searcher = searcher

    def classify_with_reasoning(self, text):
        rule_cat, rule_expl = rule_classify(text)
        examples = self.searcher.search(text)

        if rule_cat:
            reasoning_steps = [
                f"Step 1: Rule triggered for {rule_cat}.",
                f"Step 2: Supporting examples retrieved.",
            ]
            return {
                'category': rule_cat,
                'reasoning': reasoning_steps,
                'examples': examples.head(3)
            }
        else:
            top_cat = examples['category'].value_counts().idxmax()
            reasoning_steps = [
                "Step 1: No rule matched.",
                "Step 2: Retrieved top similar examples.",
                f"Step 3: Majority of examples belong to '{top_cat}'."
            ]
            return {
                'category': top_cat,
                'reasoning': reasoning_steps,
                'examples': examples.head(3)
            }
