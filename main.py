import streamlit as st

st.set_page_config(page_title="Smart Q&A App", page_icon="🤖")

st.title("🤖 Smart Question Helper")
st.write("Ask a simple question and get a helpful answer")

# Input
question = st.text_input("Type your question here")

# Logic
def get_answer(q):
    q = q.lower()

    if "python" in q:
        return "Python is a simple and powerful programming language used in AI, web development, and automation."
    
    elif "streamlit" in q:
        return "Streamlit is a Python framework used to quickly build web apps for data and ML projects."
    
    elif "github" in q:
        return "GitHub is a platform to store, manage, and share code using Git version control."
    
    elif "fastapi" in q:
        return "FastAPI is a modern Python framework used to build fast and high-performance APIs."
    
    else:
        return "I can answer basic questions about Python, Streamlit, GitHub, and FastAPI."

# Button
if st.button("Get Answer"):
    if question.strip() == "":
        st.warning("Please enter a question first")
    else:
        answer = get_answer(question)
        st.success(answer)

st.markdown("---")
st.caption("Built using Python + Streamlit")