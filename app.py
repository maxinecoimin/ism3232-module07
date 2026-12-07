# app.py
# Author: Maxine Coimin

import streamlit as st

st.set_page_config(page_title="BabyCakes Books", page_icon="🧁", layout="wide")

st.markdown(
    """
<style>
    /* Import a cute rounded font */
    @import url('https://fonts.googleapis.com/css2?family=Quicksand:wght@400;700&display=swap');

    /* Change the main font */
    html, body, [class*="css"] {
        font-family: 'Quicksand', sans-serif;
    }

    /* Soft pink background */
    .stApp {
        background-color: #FFF0F5; /* Lavender Blush */
    }

    /* Make the sidebar a slightly darker pink */
    [data-testid="stSidebar"] {
        background-color: #FFE4E1; /* Misty Rose */
    }

    /* Style the buttons to be rounded and pink */
    .stButton>button {
        background-color: #FF69B4; /* Hot Pink */
        color: white;
        border-radius: 20px;
        border: none;
        padding: 10px 24px;
        font-weight: bold;
        transition: 0.3s;
    }
    
    .stButton>button:hover {
        background-color: #FF1493; /* Deep Pink */
        color: white;
    }

    /* Style the chat messages */
    [data-testid="stChatMessage"] {
        background-color: #FFFAFA; /* Snow */
        border-radius: 15px;
        padding: 10px;
        margin-bottom: 10px;
        box-shadow: 0px 4px 6px rgba(255, 182, 193, 0.2);
    }
</style>
""",
    unsafe_allow_html=True,
)

from agent import SupportChatbot
from database import (
    all_orders,
    approve_request,
    create_tables,
    product_names,
    reject_request,
    restock,
    status_report,
    waiting_requests,
)
from fallback_model import FallbackModel
from keyword_model import KeywordModel
from ollama_model import OllamaModel
from settings import DB_FILE, INSTRUCTIONS, MODEL_NAME
from tools import BabyCakesTools

# --- MODEL SWITCH ---
COURSE_MODEL = "Course model, keyword rules if it is down"
KEYWORDS_ONLY = "Keyword rules only (no AI)"


def make_model(choice):
    if choice == KEYWORDS_ONLY:
        return KeywordModel()
    return FallbackModel(OllamaModel(MODEL_NAME), KeywordModel())


def show(text):
    st.markdown(text.replace("$", "\\$"))


# --- SIDEBAR & SETUP ---
create_tables(DB_FILE)
col1, col2 = st.columns([1, 4])

with col1:
    st.image("BCB Books Logo.png", width=100)
    with col2:
        st.markdown(
            "<h1 style='margin-top: 10px;'>BabyCakes Books</h1>", unsafe_allow_html=True
        )
choice = st.sidebar.radio("Model", [COURSE_MODEL, KEYWORDS_ONLY])
st.sidebar.caption(
    "If Ollama is not running, the keyword rules answer instead. "
    "They can look things up but cannot file an address change."
)

# --- CREATE CHATBOT ONCE ---
if "bot" not in st.session_state:
    tools = BabyCakesTools(DB_FILE)
    st.session_state.bot = SupportChatbot("Coco", INSTRUCTIONS, tools, KeywordModel())
bot = st.session_state.bot
bot.model = make_model(choice)

# --- TABS ---
chat_tab, staff_tab = st.tabs(["💬 Chat with Coco", "📚 Team Dashboard"])

# --- CHAT TAB ---
with chat_tab:
    for message in bot.history:
        if message["role"] != "tool":
            with st.chat_message(message["role"]):
                show(message["content"])

    user_message = st.chat_input("Ask Coco about an order, stock, or an address change")

    if user_message:
        with st.spinner("Coco is thinking..."):
            bot.respond(user_message)
        st.rerun()

# --- STAFF TAB ---
with staff_tab:
    st.header("Team Dashboard")
    if "notice" in st.session_state:
        st.success(st.session_state.notice)
        del st.session_state.notice
    st.subheader("Waiting for approval")
    waiting = waiting_requests(DB_FILE)

    if waiting == []:
        st.write("Nothing is waiting.")

    for request in waiting:
        number = request["number"]
        text_col, approve_col, reject_col = st.columns([4, 1, 1])

        text_col.text(
            f"Request {number}: {request['order_id']} to {request['new_address']}"
        )

        if approve_col.button("Approve", key=f"approve{number}"):
            st.session_state.notice = approve_request(DB_FILE, number)
            st.rerun()

        if reject_col.button("Reject", key=f"reject{number}"):
            st.session_state.notice = reject_request(DB_FILE, number)
            st.rerun()

    st.subheader("Orders")
    st.dataframe(all_orders(DB_FILE))

    st.subheader("Orders by status")
    st.dataframe(status_report(DB_FILE))

    st.subheader("Restock a product")
    with st.form("restock"):
        name = st.selectbox("Product", product_names(DB_FILE))
        stock = st.number_input("New stock", min_value=0, step=1)

        if st.form_submit_button("Save"):
            restock(DB_FILE, name, int(stock))
            st.session_state.notice = f"The {name} now has {int(stock)} in stock."
            st.rerun()
