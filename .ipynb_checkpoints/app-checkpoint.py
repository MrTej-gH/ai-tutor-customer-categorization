# app.py
import streamlit as st
import pandas as pd
from embeddings import EmbeddingSearch
from reasoning_engine import ReasoningEngine
from agent import AgenticTutor

# Load dataset
df = pd.read_csv("data/transactions.csv")
df['desc_clean'] = df['description'].str.lower().str.replace(r'[^a-z0-9 ]',' ', regex=True)

# Initialize components
searcher = EmbeddingSearch(df)
reasoner = ReasoningEngine(searcher)
agent = AgenticTutor(reasoner)

# Streamlit UI
st.title("💡 Agentic AI Financial Transaction Tutor")

query = st.text_input("Enter a transaction description:")
if st.button("Classify"):
    result = agent.process_query(query)
    st.write("### Predicted Category:", result['category'])
    st.write("#### Reasoning Steps:")
    for step in result['reasoning']:
        st.write("-", step)
    if result['examples'] is not None:
        st.write("#### Similar Examples:")
        st.dataframe(result['examples'])

feedback_cat = st.text_input("Correct category (optional):")
if st.button("Submit Feedback"):
    st.success(agent.handle_feedback(query, feedback_cat))

why_not = st.text_input("Ask: Why not another category?")
if st.button("Ask Why Not"):
    predicted = result['category']
    st.info(agent.answer_why_not(query, predicted, why_not))
