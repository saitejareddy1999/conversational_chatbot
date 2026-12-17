import sys
from pathlib import Path
# from communication_database.user_data import *
# from communication_database.conversation_data import *
# from communication_database.message_data import *

# Add the project folder to Python's import search path
project_path = str(Path(__file__).resolve().parent)

if project_path not in sys.path:
    sys.path.insert(0, project_path)
# import database
from database import (
    initialize_database,
    create_user,
    get_user,
    create_conversation,
    get_conversation)
print("Database imported successfully")

# Initialise Database

initialize_database()

# Create Users

create_user('user_A', 'Sai')
create_user('user_B', 'teja')

# Get a user
print("\nUsers Created:\n")
get_user("user_A")
get_user("user_B")

# Create Conversations
conversation_1 = create_conversation(user_id="user_A",
                                              title="learning", 
                                              conversation_id="con_SAI_A")

conversation_2 = create_conversation(user_id="user_B",
                                              title="presentation", 
                                              conversation_id="con_TEJA_B")


print("\nConversations created\n")
get_conversation(conversation_id='con_SAI_A')
get_conversation(conversation_id='con_TEJA_B')

print(conversation_1)
print(conversation_2)