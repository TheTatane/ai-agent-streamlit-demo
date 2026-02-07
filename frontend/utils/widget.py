import streamlit as st
from utils.time import get_timestamp

ICON = {
    "assistant": ":material/network_intel_node:",
    "user": ":material/person:",
}


def clear_chat_history():
    """
    Clears the chat history and starts a new session.

    This function resets the chat history by setting the session state's history to an empty list
    and generating a new session ID based on the current timestamp. It also displays a success notification.

    Parameters:
    None

    Returns:
    None
    """
    t = get_timestamp()
    st.session_state.session = f"session_{t}"
    st.session_state.history = []
    call_notification("Suppression réussite !", "✅")


def call_notification(message: str, icon):
    st.toast(message, icon=icon)


@st.dialog("Team credits")
def dialogue_credit():
    """Show popup credit team"""
    credit_info = [
        "🇫🇷  **Antoine** - AI Enginner",
    ]
    for c in credit_info:
        st.markdown(c)


def display_chat_history():
    """
    Displays the chat history stored in the session state.

    Iterates over each message in `st.session_state.history` and displays the message content.
    For messages from the user, if an image is present, it is displayed as well.
    Additional information stored in the "info" key is displayed as HTML.

    Note:
    - `st.session_state.history` should be a list of dictionaries with keys: "role", "content", "image", and "info".
    - The "role" key should be either "user" or "assistant".
    - The "image" key is optional and only applicable if the role is "user".
    - The "info" key contains additional information formatted as HTML.

    Parameters:
    None

    Returns:
    None
    """
    for message in st.session_state.history:
        with st.chat_message(message["role"], avatar=ICON.get(message["role"])):
            st.markdown(message["content"])
            if message["role"] == "user":
                if message["image"] is not None:
                    st.image(message["image"])
            st.markdown(message["info"], unsafe_allow_html=True)


def display_user_message(query: str, info_message: str, file):
    """
    Displays a user message in the chat interface.

    This function displays a user message with the given query and additional information.
    If a file is provided, it displays the image contained in the file.

    Parameters:
    - query (str): The text content of the user's message.
    - info_message (str): Additional information to be displayed, formatted as HTML.
    - file (optional): The image file to be displayed, if any. Can be None.

    Returns:
    None
    """
    with st.chat_message("user", avatar=ICON.get("user")):
        st.markdown(query, unsafe_allow_html=False)
        if file is not None:
            st.image(file)
        st.markdown(info_message, unsafe_allow_html=True)


def callback_disable_widget():
    """
    Disables certain widgets in the chat interface.

    This function sets the session state variables `disable_pills` and `disable_chat_input` to True,
    effectively disabling the pills widget and the chat input widget.

    Parameters:
    None

    Returns:
    None
    """
    st.session_state.disable_pills = True
    st.session_state.disable_chat_input = True
