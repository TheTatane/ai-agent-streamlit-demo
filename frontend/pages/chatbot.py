import streamlit as st
from utils.curl import get_response_agent
from utils.file import check_image_upload
from utils.time import epoch_to_hm, get_timestamp
from utils.utils import get_info_message
from utils.widget import (
    ICON,
    callback_disable_widget,
    display_chat_history,
    display_user_message,
)

if "history" not in st.session_state:
    st.session_state.history = []

if "agent" not in st.session_state:
    st.session_state.agent = ""

if "session" not in st.session_state:
    t = get_timestamp()
    st.session_state.session = f"session_{t}"

if "disable_pills" not in st.session_state:
    st.session_state.disable_pills = False

if "disable_chat_input" not in st.session_state:
    st.session_state.disable_chat_input = False

# Map agents to option pills
option_agent = {
    None: "chatbot-local-basic",
    0: "chatbot-local-tool",
    1: "chatbot-local-vibecode",
    2: "chatbot-local-mcp",
}

# Display name for each tool buttons
option_map = {0: "🔍Search", 1: "📟 Code", 2: "🔧 MCP"}

# Initialize pills
selection = st.pills(
    "Tools",
    options=option_map.keys(),
    format_func=lambda option: option_map[option],
    key="pills",
    disabled=st.session_state.disable_pills,
    selection_mode="single",
    width="stretch",
)

display_chat_history()

# Initialize chat input
prompt = st.chat_input(
    "Ask something",
    key="chat_input",
    accept_file=True,
    file_type=["jpg", "jpeg", "png"],
    accept_audio=False,
    on_submit=callback_disable_widget,
    disabled=st.session_state.disable_chat_input,
)

if prompt:
    query = ""
    type_query = "text"
    file = None
    if prompt.text:
        query = prompt.text
    else:
        query = "Décris l'image"

    # Get message timestamp (hours and minutes)
    info_user_message = get_info_message()

    # Get image upload in the prompt (by user)
    if prompt["files"]:
        file = check_image_upload(prompt["files"])
        print(file.name)
        type_query = "image"

    # Store user message in session_state for chat history
    st.session_state.history.append(
        {
            "role": "user",
            "content": query,
            "image": file,
            "info": info_user_message,
        }
    )

    # Display user message in chat message container
    display_user_message(query, info_user_message, file)

    # Processing the user query
    if len(st.session_state.history) > 0 and prompt:
        content = ""
        duration = intput_tokens = output_tokens = created_at_value = 0
        if st.session_state.history[-1]["role"] != "assistant":
            with st.chat_message("assistant", avatar=ICON.get("assistant")):
                with st.spinner(show_time=True):
                    response_placeholder = st.empty()

                    # Send resquet to AgentOS
                    result = get_response_agent(
                        option_agent[selection],  # option selected by user
                        query,  # user query
                        st.session_state.session,  # Conversation session
                        type_query,  # soon (image or audio)
                        [file],  # file (image or soon audio)
                    )

                    # Get data for agent response
                    content = result["content"]
                    duration = result["metrics"]["duration"]
                    intput_tokens = result["metrics"]["output_tokens"]
                    output_tokens = result["metrics"]["output_tokens"]
                    last_message = result["messages"][-1]
                    created_at_value = last_message["created_at"]

                    # Display agent response
                    response_placeholder.markdown(content, unsafe_allow_html=False)

        hour_minute_ai = epoch_to_hm(created_at_value)
        info_assistant_message = f"<small> Generated at {hour_minute_ai}  ⚡{round(duration, 2)}s ({round(output_tokens / duration, 2)} t/s)</small>"

        # Store agent response in session_state for chat history
        st.session_state.history.append(
            {
                "role": "assistant",
                "content": content,
                "info": info_assistant_message,
            }
        )
        st.markdown(info_assistant_message, unsafe_allow_html=True)

        # Unlock chat input and tools pills
        st.session_state.disable_pills = False
        st.session_state.disable_chat_input = False
        st.rerun()
