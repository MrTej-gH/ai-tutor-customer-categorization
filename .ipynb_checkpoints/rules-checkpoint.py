# rules.py
def rule_classify(text: str):
    text = text.lower()
    if any(k in text for k in ['electric', 'power', 'bill', 'electricity']):
        return 'utilities', "Rule matched keywords: ['electric', 'bill', 'power']"
    elif any(k in text for k in ['office', 'stationery', 'staples']):
        return 'office_expenses', "Rule matched keywords: ['office', 'stationery']"
    elif any(k in text for k in ['fuel', 'petrol', 'diesel']):
        return 'transport', "Rule matched keywords: ['fuel', 'petrol']"
    else:
        return None, None
