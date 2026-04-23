import streamlit as st
import base64
from agent import chat_with_agent


def get_base64(image_file):
    with open(image_file, "rb") as file:
        return base64.b64encode(file.read()).decode()


def set_background(image_file):
    encoded = get_base64(image_file)
    bg_css = f"""
    <style>
    [data-testid="stAppViewContainer"] {{
        background-image: url("data:image/jpeg;base64,{encoded}");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }}

    [data-testid="stHeader"] {{
        background: rgba(0, 0, 0, 0);
    }}

    [data-testid="stToolbar"] {{
        right: 2rem;
    }}

    .custom-title {{
        text-align: center;
        color: white;
        font-size: 42px;
        font-weight: bold;
        margin-top: 10px;
        margin-bottom: 20px;
        text-shadow: 2px 2px 8px rgba(0,0,0,0.7);
    }}

    .custom-subtitle {{
        text-align: center;
        color: white;
        font-size: 18px;
        margin-bottom: 30px;
        text-shadow: 1px 1px 6px rgba(0,0,0,0.7);
    }}
    </style>
    """
    st.markdown(bg_css, unsafe_allow_html=True)


st.set_page_config(page_title="CHAT BOT BY Dilshad", page_icon="🤖", layout="centered")

set_background("back.jpg")

st.markdown("<div class='custom-title'>🤖 CHAT BOT BY Dilshad</div>", unsafe_allow_html=True)
st.markdown("<div class='custom-subtitle'>Enter your prompt and get the AI response</div>", unsafe_allow_html=True)

if "history" not in st.session_state:
    st.session_state.history = []

prompt = st.text_area("Enter your prompt", height=150)

if st.button("Generate Response"):
    if prompt.strip():
        with st.spinner("Generating response..."):
            result = chat_with_agent(prompt)
            st.session_state.history.insert(0, {
                "prompt": prompt,
                "response": result
            })
    else:
        st.warning("Please enter a prompt.")

if st.session_state.history:
    for item in st.session_state.history:
        st.markdown("### Prompt")
        st.write(item["prompt"])
        st.markdown("### Response")
        st.write(item["response"])