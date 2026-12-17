"""it will handle summarization part"""
# (IMPORT STATEMENT):
#1) WE WILL BE PASSING SUMMARRY FROM DATABASE COMMEUNICATION BECAUSE WE WANT TO GET EXISTING SUMMARY 
# OR WE WILL BE JUST SAVING SUMMARY 
from communication_database.summary_data import(
    get_summary,
    save_summary_conversation
)
#2) WE NEED MESSAGE ALSO RIGHT
from communication_database.message_data import (
    get_conversation_messages,
    get_recent_messages
)
#3)FOR SUMMARIZATION WE NEED LLM ALSO
from services.llm_service import generate_response
from config import(CONVERSATION_MESSAGES,SUMMARY_LIMIT) 
#4)WE FROM CONFIG ALSO SUMMARY,LIMIT


# FUNCTION CALLING WE NEED FOR A PARTICULAR CONVERSATION WE NEED A SUMMARRY

##CONTEXT WHY WE REQUIRE SUMMARRIZATION
"""Instructor: Think about the messages table. It will keep all the messages from the user. 
Let's say there are 100,200, or even 1,000 messages. We will not delete anything from this table.
Instructor: But we cannot send all the messages to the LLM because the number of tokens will keep 
increasing, right? So, what do we do?
Instructor: We summarize the conversation after some time and discard the previous messages from the
context we send to the LLM, right?
Instructor: Here, we won't be deleting the original messages. The messages table will keep all the 
messages. After a certain limit of messages, we will keep summarizing the conversation, and we will 
store those summaries in the memory table."""
def get_conversation_summary(conversation_id):
    '''retrive existing summary'''
    memory = get_summary(conversation_id=conversation_id)
    if memory:
        return memory['summary']
    return "" 


def update_conversation_memory(conversation_id):
    '''summarize older messages and save the updated summary'''
    messages = get_conversation_messages(conversation_id=conversation_id)#we are not discarding messages
    if len(messages) < SUMMARY_LIMIT:
        return None
    old_messages = messages[:CONVERSATION_MESSAGES]
    if not old_messages:
        return None
    # Retrive previously stored messages
    existing_summary = get_conversation_summary(conversation_id=conversation_id)
    #prepare content for summarization
    conversation_text = ''
    for messages in old_messages:
        conversation_text += (
            f"{messages['role']}:{messages['context']}"
        )
    summary_prompt = [
        {'role' : 'system',
        'content' :'''you are a conversation summarizer 
        Always keep the relavant information about summary.
        do not invent anything'''
        },
        {'role':'user',
         'content':f"""Previous Summary:\n{existing_summary if existing_summary else 'No previous summary is there'}
         conversation messages :{conversation_text}"""
        }
    ]
    updated_summary = generate_response(messages = summary_prompt)
    #save_memory
    save_summary_conversation(conversation_id=conversation_id,summary=updated_summary)

