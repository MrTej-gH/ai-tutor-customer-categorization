# app.py
import streamlit as st
import requests
import os

# ----------------- STREAMLIT UI -----------------
st.set_page_config(page_title="🛍️ AI Tutor", layout="centered")
st.title("🧠 AI Tutor for Customer Segmentation & Product Categorization")

API_URL = "http://127.0.0.1:8000"  # Backend URL

# ----------------- CATEGORY NORMALIZATION -----------------
category_map = {
    "kitchen": "kitchenware",
    "kitchenware": "kitchenware",
    "home": "home_decor",
    "home_decor": "home_decor",
    "gifts": "gifts",
    "food": "food"
}

# ----------------- CLASSIFY -----------------
query = st.text_input("Enter a product description:")

if st.button("Classify"):
    if not query.strip():
        st.warning("Please enter a product or transaction description.")
    else:
        response = requests.post(f"{API_URL}/classify", json={"text": query})
        if response.status_code == 200:
            result = response.json()
            st.subheader("Predicted Category")
            st.success(result['category'])

            st.subheader("Reasoning Steps")
            for step in result['reasoning']:
                st.write("•", step)

            st.subheader("Similar Examples")
            st.dataframe(result['examples'])
        else:
            st.error("Error fetching classification from backend.")

# ----------------- WHY NOT -----------------
alt_cat = st.text_input("Why not another category? (example: kitchenware, home_decor, etc.)")

if st.button("Why Not"):
    if not query.strip():
        st.warning("Please classify first.")
    elif not alt_cat.strip():
        st.warning("Please enter another category to compare.")
    else:
        # Normalize user input to match backend categories
        normalized_cat = category_map.get(alt_cat.lower(), alt_cat.lower())

        response = requests.post(f"{API_URL}/why_not", json={"text": query})
        if response.status_code == 200:
            data = response.json()
            explanation = data.get("why_not", {}).get(
                normalized_cat, "No explanation for this category."
            )
            st.subheader(f"🤖 Gemini Explanation for '{alt_cat}'")
            st.info(explanation)
        else:
            st.error("Error getting explanation from backend.")
