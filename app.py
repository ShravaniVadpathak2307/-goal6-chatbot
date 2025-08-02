import streamlit as st

# -------------------- Setup Page --------------------
st.set_page_config(page_title="JalBuddy 💧 - Goal 6 Chatbot", page_icon="💧", layout="centered")

# -------------------- Styling --------------------
st.markdown("""
    <style>
    .stApp {
        background-color: #f0fdfb;
        font-family: 'Segoe UI', sans-serif;
    }
    input[type="text"] {
        background-color: #ffffff;
        color: #000000;
        padding: 10px;
        border-radius: 10px;
        font-size: 16px;
    }
    button {
        background-color: #00796b !important;
        color: white !important;
        border-radius: 10px !important;
        font-size: 16px;
    }
    .chat-title {
        font-size: 40px;
        color: #004d40;
        text-align: center;
        margin-bottom: 30px;
        font-family: 'Comic Sans MS', cursive, sans-serif;
    }
    .chat-bubble {
        font-size: 16px;
    }
    .chat-container {
        display: flex;
        align-items: flex-start;
        gap: 10px;
        margin: 10px 0;
    }
    .user-icon, .bot-icon {
        font-size: 22px;
        margin-top: 5px;
    }
    </style>
""", unsafe_allow_html=True)

# -------------------- Title --------------------
st.markdown("<div class='chat-title'>💬 JalBuddy - Your Water Assistant</div>", unsafe_allow_html=True)

# -------------------- Sample Q&A --------------------
qa_pairs = {
    "why is handwashing important": "Handwashing is essential for maintaining hygiene. It removes germs and helps prevent the spread of infections like COVID-19, flu, and diarrhea.",
    "how can we save water": "There are many ways to save water: fix leaking taps, turn off water while brushing, reuse greywater for gardening, and use water-efficient appliances.",
    "what are sources of clean water": "Clean water can come from municipal supply, treated groundwater, rainwater harvesting, or filtered river/lake water.",
    "is it true that showers use a lot of water": "Yes, showers use 6–8 liters per minute. Reduce shower time or use buckets to save water.",
    "how to treat drinking water": "Treat water by boiling, filtering, using chlorine tablets, or UV purification to remove harmful germs.",
    "what diseases are caused by dirty water": "Diseases from dirty water include cholera, typhoid, diarrhea, hepatitis A, and dysentery.",
    "what is safe drinking water": "Safe drinking water is free from harmful contaminants like bacteria, viruses, chemicals, and is suitable for human consumption."
}

# -------------------- Response & Suggestions --------------------
def get_bot_response(user_input):
    input_lower = user_input.lower().strip()
    for question, answer in qa_pairs.items():
        if question in input_lower:
            return answer,[]
    return ("I'm still learning! Try asking about saving water, hygiene, clean water access, or water-borne diseases. 💧", [])

def get_suggestions():
    return [
        "How to treat drinking water?",
        "What diseases are caused by dirty water?",
        "How can we save water at home?"
    ]

# -------------------- Initialize Chat --------------------
if "chat" not in st.session_state:
    st.session_state.chat = []

# -------------------- Chat Display --------------------
for item in st.session_state.chat:
    if len(item) == 2:
        sender, msg = item
        suggestions = []
    else:
        sender, msg, suggestions = item

    if sender == "user":
        st.markdown(
            f"""
            <div class='chat-container' style='justify-content: flex-end;'>
                <div class='chat-bubble' style='text-align: right; background-color: #4db6ac; color: white;
                            padding: 10px; border-radius: 10px; max-width: 80%;'>
                    {msg}
                </div>
                <div class='user-icon'>🙋‍♀️</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f"""
            <div class='chat-container'>
                <div class='bot-icon'>💧</div>
                <div class='chat-bubble' style='text-align: left; background-color: #004d40; color: white;
                            padding: 10px; border-radius: 10px; max-width: 80%;'>
                    {msg}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    
# -------------------- User Input --------------------
user_input = st.text_input("", placeholder="Ask anything here...", key="user_input")

# -------------------- Buttons --------------------
col1, col2 = st.columns([1, 1])
with col1:
    if st.button("📨 Send"):
        if user_input.strip():
            st.session_state.chat.append(("user", user_input))
            bot_reply, suggestions = get_bot_response(user_input)
            st.session_state.chat.append(("bot", bot_reply, suggestions))
            st.rerun()

with col2:
    if st.button("🔄 Reset Chat"):
        st.session_state.chat = []
        st.rerun()
