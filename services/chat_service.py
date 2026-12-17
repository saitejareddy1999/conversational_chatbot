'''
Import: Brings the required functions from another Python file.
Validate user message: Checks whether the user entered a message.
Get conversation: Checks whether the conversation exists in the database.
Save user message: Stores the user's message in the database.
Get summary: Retrieves the previous conversation summary.
Get recent messages: Fetches the latest messages from the conversation.
Prepare messages: Combines the system prompt, previous summary, and recent messages.
Generate response: Sends the messages to the LLM and gets its response.
Save assistant response: Stores the LLM's response in the database.
Update memory: Checks whether the conversation needs a new summary.
Return response: Sends the assistant's answer back to the user.
'''
#1) need to get the conversation_data
from communication_database.conversation_data import (
    get_conversation
)

#2) need to get the message_data
from communication_database.message_data import (
    add_message,
    get_recent_messages
)
# need to add messages
from services.memory_service import (
    get_conversation_summary,
    update_conversation_memory
)
from config import CONVERSATION_MESSAGES
from services.llm_service import generate_response
#flow
# from database_communication -> services -> app
SYSTEM_PROMPT = """You are a helpful conversation assistant.
ALways answer the user queries precisely and politely in mo more than 50 words"""


def send_message(conversation_id,user_message):
    '''process one user and generate the assistant message'''
    if not user_message:
        raise ValueError('User message cannot be empty')
    
    conversation = get_conversation(conversation_id=conversation_id)
    #we will get the conversation exists or not
    # if there is no conversation
    if not conversation:
        raise ValueError('conversation does not exist')
    add_message(conversation_id=conversation_id,role='user',content=user_message.strip())

    #get existing summary
    summary = get_conversation_summary(conversation_id=conversation_id)

    recent_messages = get_recent_messages(conversation_id=conversation_id,
                                          limit = CONVERSATION_MESSAGES)
    messages = [
        {'role':'system','content':SYSTEM_PROMPT}
    ]

    if summary:
        messages.append({'role':'system',
                        'content':f"the previous summary:\n{summary}"})
    for messages in recent_messages:
        messages.append({'role':messages['role'],
                         'content':messages['content']})
    assistant_response = generate_response(messages = messages)

    if not assistant_response:
        return RuntimeError("LLM returned an empty response or api call failed")

    add_message(conversation_id = conversation_id,role='assistant',content=assistant_response)

    #require to update the memory
    update_conversation_memory(conversation_id=conversation_id)
    #so it will check every time,if it is reaching threshold,then 
    # how many messages or there it willm update the summary
 

    return assistant_response

    
    

    