
import streamlit as st
from chatbot import get_ai_response

# Page configuration
st.set_page_config(
    page_title="Universal AI Assistant",
    page_icon="🤖",
    layout="wide"
)

# Application heading
st.title("🤖 Universal AI Assistant")

st.write(
    "Your personal AI assistant for learning, "
    "coding, career guidance and problem solving."
)

st.markdown("---")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
with st.sidebar:

    st.header("⚙️ Chat Settings")

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.markdown("---")

    st.subheader("Available Assistance")

    st.write("📚 Education")
    st.write("💻 Programming")
    st.write("🐍 Python and SQL")
    st.write("🧠 AI and Machine Learning")
    st.write("📊 Data Science")
    st.write("📄 Resume and Interviews")
    st.write("🌎 General Knowledge")

    st.markdown("---")

    st.caption("Powered by Groq and Llama LLM")

# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
question = st.chat_input("Ask me anything...")

if question:

    # Add user question to history
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    # Display user question
    with st.chat_message("user"):
        st.markdown(question)

    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner("🤖 AI is thinking..."):

            answer = get_ai_response(
                st.session_state.messages
            )

            st.markdown(answer)

    # Save AI response
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
