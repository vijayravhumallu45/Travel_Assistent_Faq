import streamlit as st
from data import travel_faqs

st.set_page_config(page_title="Travel FAQ Assistant", page_icon="✈️")

st.title("✈️ Travel FAQ Assistant")
st.write("Ask me anything about travel!")

user_question = st.text_input("Enter your travel question:")

def get_answer(question):
    question = question.lower()
    for key in travel_faqs:
        if key in question:
            return travel_faqs[key]
    return "Sorry, I couldn't find an answer. Please try asking differently."

if st.button("Get Answer"):
    if user_question.strip() == "":
        st.warning("Please enter a question.")
    else:
        answer = get_answer(user_question)
        st.success(answer)

st.markdown("---")
st.info("💡 Did you know? Traveling during weekdays is usually cheaper than weekends.")