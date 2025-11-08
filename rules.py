def rule_classify(text):
    text = text.lower()

    # Simple keyword-based classification
    rules = {
        "home_decor": ["candle", "holder", "frame", "mirror", "vase", "lamp", "light"],
        "gifts": ["gift", "heart", "ornament", "decor", "set", "christmas", "bag"],
        "kitchenware": ["cup", "mug", "plate", "bottle", "cutlery", "box", "storage"],
        "stationery": ["pen", "notebook", "paper", "card", "pencil"],
        "toys": ["toy", "puzzle", "game", "train", "doll"],
        "fashion_accessories": ["scarf", "sock", "tote", "bag", "purse", "hanger"]
    }

    for category, keywords in rules.items():
        if any(word in text for word in keywords):
            return category, f"Matched keyword(s) in rule for '{category}'"

    return None, None
