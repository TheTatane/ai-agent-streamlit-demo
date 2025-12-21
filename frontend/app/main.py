import os

import streamlit as st
from utils.widget import clear_chat_history, dialogue_credit

ICON_BLUE = os.path.join("app", "assets", "image", "logo.jpg")


def main():
    st.logo(ICON_BLUE, size="large", icon_image=ICON_BLUE)
    with st.sidebar:
        # Section "settings"
        st.sidebar.header("⚙️ :blue[Parameters]")
        # Button
        col1, col2 = st.sidebar.columns(2)
        col1.button("Erase chat", on_click=clear_chat_history)
        # col2.button("Stop chat", type="primary", on_click=clear_chat_history)

        # Section "credit"
        st.sidebar.divider()
        st.sidebar.header("ℹ️ :blue[Informations]")
        st.sidebar.markdown(
            "🇫🇷 [Mistral AI models](https://docs.mistral.ai/getting-started/models)"
        )
        st.sidebar.markdown("🇪🇺 [EuroLLM models](https://allenai.org/language-models)")
        st.sidebar.markdown("🇺🇸 [Allen AI models](https://allenai.org/language-models)")

        st.sidebar.button("Team credits", type="tertiary", on_click=dialogue_credit)
    pages = {
        "Apps": [
            st.Page("pages/chatbot.py", title="Chatbot"),
            st.Page("pages/pdf.py", title="Preview PDF"),
        ],
    }

    pg = st.navigation(pages)
    pg.run()


if __name__ == "__main__":
    main()
