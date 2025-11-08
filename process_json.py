import json
from reasoning_engine import classify_with_reasoning

with open("input.json") as f:
    data = json.load(f)

results = []
for item in data:
    query = item["transaction"]
    result = classify_with_reasoning(query)
    results.append({
        "transaction": query,
        "predicted_category": result["category"],
        "reasoning_steps": result["reasoning"]
    })

with open("output.json", "w") as f:
    json.dump(results, f, indent=2)

print("✅ Saved results to output.json")
