# 🧠 AI Tutor for Customer Segmentation & Product Categorization

### 💡 Project Overview
This Agentic AI Tutor classifies retail products into meaningful categories (e.g., *gifts*, *home decor*, *kitchenware*) and explains its reasoning using **Google Gemini 2.5 Flash**.

Users type a product name or description, and the app:
1. Predicts the most likely category.
2. Explains step-by-step reasoning.
3. Lets users ask “Why not another category?”
4. Learns corrections through memory.

---

### 🧱 Tech Stack
- **Frontend:** Streamlit  
- **Backend:** Python (FastAPI – optional)  
- **LLM:** Google Gemini 2.5 Flash  
- **ML:** Sentence-Transformers + FAISS  
- **Data:** Customer Segmentation & Recommendation System (CSV)

---

### ⚙️ Setup & Run
```bash
# 1️⃣ Install requirements
pip install -r requirements.txt

# 2️⃣ Add your Gemini API key (PowerShell example)
setx GOOGLE_API_KEY "your_actual_key_here"

# 3️⃣ Run Streamlit app
streamlit run app.py
