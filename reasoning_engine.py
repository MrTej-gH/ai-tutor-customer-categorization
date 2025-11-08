import pandas as pd
from rules import rule_classify
from embeddings import search_similar

# Load dataset (handle £ or special symbols)
df = pd.read_csv("data/transactions.csv", encoding="latin1")

def classify_with_reasoning(text):
    reasoning_steps = []

    # Step 1 — Rule-based classification
    rule_cat, rule_expl = rule_classify(text)
    if rule_cat:
        reasoning_steps.append(f"Step 1: {rule_expl}")
        return {
            "category": rule_cat,
            "reasoning": reasoning_steps,
            "examples": search_similar(text, df)
        }

    # Step 2 — Embedding similarity fallback
    reasoning_steps.append("Step 1: No rule matched.")
    reasoning_steps.append("Step 2: Used embedding-based similarity search.")

    examples = search_similar(text, df)
    if not examples.empty:
        category_guess = "similar_products"
    else:
        category_guess = "uncategorized"

    reasoning_steps.append(f"Step 3: Predicted '{category_guess}' from similarity pattern.")
    return {"category": category_guess, "reasoning": reasoning_steps, "examples": examples}
