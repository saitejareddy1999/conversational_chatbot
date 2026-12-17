import sys
import streamlit as st
from pathlib import Path
project_path = str(Path(__file__).resolve().parent)

if project_path not in sys.path:
    sys.path.insert(0, project_path)
from database import initialize_database

from communication_database.user_data import(
    get_all_users,
    create_user,
    delete_user
)

from communication_database.conversation_data import(
    create_conversation,
    get_user_conversation,
    update_conversation_title,
    delete_conversation
)

from communication_database.message_data import(
    get_conversation_messages
)

from services.chat_service import send_message


# Page Configuration

st.set_page_config(
    page_title = "Conversational AI Assistant!",
    page_icon = '',
    layout = 'wide'
)


# Initialise Database
initialize_database()

# Initialise sesstion state
if 'user_id' not in st.session_state:
    st.session_state.user_id = None


if 'conversation_id' not in st.session_state:
    st.session_state.conversation_id = None


# Application Title
st.title("Conversational AI Assistant")
st.caption("A multi-user chatbot with persistent memory")

# Sidebar
with st.sidebar:
    st.header("User Profile")

    users = get_all_users()

    # Create a user
    with st.expander("+ Create a new user"):
        new_user_id = st.text_input(
            "User ID",
            key = "new_user_id"
        )

        new_user_name = st.text_input(
            "User Name",
            key = "new_user_name"
        )
        # print()

        if st.button("Create User", use_container_width = True):
            try:
                user = create_user(
                    user_id = new_user_id,
                    name = new_user_name
                )
                # print(user['user_id'], user['name'])

                st.session_state.user_id = user['user_id']
                st.session_state.conversation_id = None

                st.success("User created successfully!")
                st.rerun()

            except Exception as e:
                st.error(str(e))

    st.divider()


    # Select User
    users = get_all_users()

    if not users:
        st.warning("No user found. Please create a user")

    else:
        users_options = {
            user['name'] + "(" + user['user_id'] +")":
            user['user_id']
            for user in users
        }

        selected_user_label = st.selectbox(
            'Select User',
            list(users_options.keys())
        )

        selected_user_id = users_options[selected_user_label]

        if st.session_state.user_id != selected_user_id:
            st.session_state.user_id = selected_user_id
            st.session_state.conversation_id = None

    st.divider()

    # Delete a user

    if st.session_state.user_id:
        with st.expander(" Delete the selected user"):
            st.warning("Delete this user will also delete its conversation and memory")

        confirm_delete_user = st.checkbox(
            "I confirm that I want to delete the user",
            key = "confirm_delete_user"
        )

        if st.button("Delete User", use_container_width = True):
            if confirm_delete_user:
                try:
                    delete_user(user_id=st.session_state.user_id)

                    st.session_state.user_id = None
                    st.session_state.conversation_id = None

                    st.success("User deleted successfully!")
                    st.rerun()
                except Exception as e:
                    st.error(e)
        else:
            st.warning("Please confirm the user")


# Create new conversation

if st.session_state.user_id:
    if st.button("+ New Conversation", use_container_width = True):
        conversation = create_conversation(user_id=st.session_state.user_id, 
                                            title="New Conversation")
        print(conversation,type(conversation))
        st.session_state.conversation_id = conversation['conversation_id']
        print(st.session_state.conversation_id)
        st.rerun()

    st.subheader("Your Conversations")

    conversations = get_user_conversation(user_id=st.session_state.user_id)

    if not conversations:
        st.caption("No conversations yet")

    for conversation in conversations:
        conversation_id = conversation['conversation_id']
        title = conversation['title']

        is_selected = (
            st.session_state.conversation_id == conversation_id
        )

        if st.button(
            f"{'▶︎' if is_selected else ''}{title}",
            key = f"conversation_{conversation_id}",
            use_container_width = True
        ):
            st.session_state.conversation_id = conversation_id
            st.rerun()

        # Rename the conversation
        if is_selected:
            with st.expander("Rename Conversation"):
                new_title = st.text_input(
                    "conversation title",
                    value = title,
                    key = f"rename_input_{conversation_id}"
                )

                if st.button(
                    "Save Title",
                    key = f"save_title_{conversation_id}"
                ):
                    if new_title.strip():

                        update_conversation_title(
                            conversation_id=conversation_id,
                            new_title=new_title.strip()
                        )

                        st.success("Conversation renamed")
                        st.rerun()
                else:
                    st.warning("Title can not be empty.")

        # Delete a conversation

        if st.session_state.conversation_id == conversation_id:
            if st.button(
                "Delete this conversation",
                key = f"delete_{conversation_id}"
            ):
                delete_conversation(conversation_id=conversation_id)

                st.session_state.conversation_id = None

                st.rerun()


# Main Chat Interface

if st.session_state.user_id is None:
    st.info("Please select a user from the sidebar")

elif st.session_state.conversation_id is None:
    st.info("Select an existing conversation or create a new conversation")

else:
    conversation_id = st.session_state.conversation_id

    st.subheader("Chat")


    # Retrieving all the messages from a conversation
    messages = get_conversation_messages(conversation_id=conversation_id)

    # Display Existing Messages
    for message in messages:
        with st.chat_message(message['role']):
            st.markdown(message['content'])


    # Chat Input
    user_input = st.chat_input("Ask me....")

    if user_input:

        with st.chat_message('user'):
            st.markdown(user_input)

        # Generate LLM Response
        with st.chat_message('assistant'):
            with st.spinner("Thinking..."):
                try:
                    response = send_message(conversation_id=conversation_id,
                                            user_message=user_input)

                    st.markdown(response)

                except Exception as e:
                    st.error(f"An error occured: {e}")





# import streamlit as st
# from database import initialize_database
# from communication_database.user_data import(
#     get_all_users,
#     create_user
# )
# from communication_database.conversation_data import(
#     create_conversation,
#     get_user_conversation,
#     delete_conversation
# )
# from communication_database.message_data import(
#     get_conversation_messages
# )
# from services.chat_service import send_message
# #so whatever the user is going to enter on the interface 
# #that will be added to the messages and the send messages would
# #be request that we have to make to llm 
#

# #page configuration
# st.set_page_config(
#     page_title = "Conversational ai Assistant",
#     page_icon = '',
#     layout = 'wide'
# )
# #initialize session state
# if 'user_id' not in st.session_state:
#     st.session_state_user_id = None
# if 'conversation_id' not in st.session_state:
#     st.session_state_conversation_id = None

# #application title
# st.title("conversational ai assistant")
# st.caption("A multi-user chatbot with persistant memory")

# #sidebar
# with st.sidebasr:
#     st.header('user profile')
#     users = get_all_users()
#     if not users:
#         st.warning("No user found. please create user")
#     else:
#         user_options = {
#             user['name'] + "(" + user['user_id'] +")":
#             user['user_id']
#             for user in users
#         }
#         selected_user_label = st.selectbox('select user',
#                                            list(user_options.keys()))
#         selected_user_id = user_options[selected_user_label]
#         if st.session_state.user_id != selected_user_id:
#             st.session_state.user_id = selected_user_id
#             st.session_state.conversation_id =None

#     st.divider()

#     #create conversation

#     if st.session_state.user_id:
#         if st.button(+"New Conversation",use_container_width= True):
#             conversation = create_conversation(user_id = st.session_state.user_id,
#                                                title = "new conversation")
#             st.session_state.conversation_id = conversation['conversation_id']
#             st.rerun()
#         st.subheader("Your conversations")
#         conversations = get_user_conversation(user_id=st.session_state.user_id)
#         for conversation in conversations:
#             conversation_id = conversation['conversation_id']
#             if st.button(conversation['title'],
#                          key = f"conversation_{conversation_id}",
#                          use_container_width=True):
#                 st.session_state.conversation_id = conversation_id
#                 st.rerun()
#                 #suppose he have selected conversation
#                 if st.session_state.conversation_id == conversation_id:
#                     if st.button("Delete this conversation",
#                                  key =f"conversation_{conversation_id}"):
#                         st.session_state.conversation_id = None
#                         st.rerun()
                    

                

        




            

