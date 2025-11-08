# api.py
from fastapi import FastAPI
from pydantic import BaseModel
from reasoning_engine import classify_with_reasoning
from agent import answer_why_not
import logging
import os

# ----------------- CONFIGURE LOGGING -----------------
logging.basicConfig(level=logging.INFO)

# ----------------- FASTAPI APP -----------------
app = FastAPI()

# ----------------- SCHEMA -----------------
class Transaction(BaseModel):
    text: str

# ----------------- HELPER -----------------
def serialize_examples(examples):
    """Convert examples (DataFrame, list, or object) into JSON-serializable list of dicts"""
    try:
        if hasattr(examples, "to_dict"):
            return examples.to_dict(orient="records")
        elif isinstance(examples, list):
            return [dict(x) if isinstance(x, dict) else str(x) for x in examples]
        else:
            return [str(examples)]
    except Exception as e:
        logging.warning(f"Failed to serialize examples: {e}")
        return [str(examples)]

# ----------------- ENDPOINTS -----------------
@app.post("/classify")
def classify(transaction: Transaction):
    try:
        result = classify_with_reasoning(transaction.text)
        logging.info(f"Raw result from reasoning engine: {result}")

        return {
            "category": str(result.get("category", "Unknown")),
            "reasoning": [str(x) for x in result.get("reasoning", [])],
            "examples": serialize_examples(result.get("examples", [])),
        }

    except Exception as e:
        logging.error(f"Error during classification: {e}")
        return {"error": f"Internal Error: {str(e)}"}


@app.post("/why_not")
def why_not(transaction: Transaction):
    try:
        # Get actual classification
        result = classify_with_reasoning(transaction.text)
        category = result.get("category", "Unknown")

        # Alternative categories
        all_categories = ["gifts", "kitchenware", "home_decor", "food"]
        alternative_categories = [cat for cat in all_categories if cat != category]

        why_not_reasons = {}
        for alt_cat in alternative_categories:
            try:
                why_not_reasons[alt_cat] = answer_why_not(transaction.text, category, alt_cat)
            except Exception as e:
                why_not_reasons[alt_cat] = f"Error generating explanation: {str(e)}"

        return {
            "input": transaction.text,
            "actual_category": category,
            "reasoning": result.get("reasoning", []),
            "examples": serialize_examples(result.get("examples", [])),
            "why_not": why_not_reasons
        }

    except Exception as e:
        logging.error(f"Error in why_not: {e}")
        return {"error": f"Internal Error: {str(e)}"}
