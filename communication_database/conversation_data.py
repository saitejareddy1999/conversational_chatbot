from database import get_connection
import uuid

#conversation operation
def create_conversation(user_id,title,conversation_id=None):
    if conversation_id is None:#this is first conversation
        conversation_id = str(uuid.uuid4())
        print(f" conversation data,{type(conversation_id)}")
    with get_connection() as conn:#CONNECTION WILL ESTABLISH
        print(".\--------------")
        user = conn.execute(
            """SELECT user_id FROM users WHERE user_id = ? """,
            (user_id,)
        ).fetchone() 
        #if there is no user edge case
        if user is None:
            raise ValueError(f"user {user_id} does not exist")
        #we should create the conversation for that user
        conn.execute("""INSERT OR IGNORE INTO conversations
        (conversation_id,user_id,title)
        VALUES(?,?,?)""",(conversation_id,user_id,title)
        )
        #FETCH THE CONVERSation going to get one coversation
        conversation = conn.execute(
            """SELECT * FROM conversations WHERE 
            conversation_id = ? """,
            (conversation_id,)
        ).fetchone()
        #this conversation doesn't have the user_id
        if conversation['user_id'] != user_id:#we are checking the conversation we 
        #are fetching belongs to the correct user or not so if u look 
        #into this function we are passing userid.so whatever user id
        #we are passing our conversation should match to that userid
        #otherwise it flags wrong conversation
            raise ValueError("this conversation belongs to some other user. ")
        #this function is going to create conversation and return conversation_id
    return dict(conversation)


def get_conversation(conversation_id):#now we have created the conversation, 
    #we should get conversation 
    with get_connection() as conn:
        conversation = conn.execute("""
        SELECT * FROM conversations WHERE conversation_id =?
        """,(conversation_id,)
        ).fetchone()
    return dict(conversation) if conversation else None
#this is based of the conversation id.we can fetch conversation based upon userid also



def get_user_conversation(user_id):#we can fetch conversation based upon userid also
    with get_connection() as conn:
        conversations = conn.execute(
            """SELECT * FROM conversations WHERE user_id = ?
              """,(user_id,)
        ).fetchall()
    return [dict(row) for row in conversations]


def update_conversation(conversation_id,new_title):
    '''update conversation tittle'''

    with get_connection() as conn:
        cursor = conn.execute(
            """UPDATE conversations
            SET title=?
            WHERE conversation_id = ?""",
            (new_title, conversation_id)
        )
    return get_conversation(conversation_id=conversation_id if cursor.rowcount > 0 else None)


def update_conversation_title(conversation_id, new_title):
    with get_connection() as conn:
        cursor = conn.execute(
            """
            UPDATE conversations
            SET title = ?
            WHERE conversation_id = ?
            """,
            (new_title, conversation_id)
        )

    return get_conversation(conversation_id) if cursor.rowcount > 0 else None


def delete_conversation(conversation_id):
    '''Delete Conversation'''

    with get_connection() as conn:
        cursor = conn.execute(
            """
            DELETE FROM conversations
            WHERE conversation_id = ?
            """,
            (conversation_id,)
            )

    return cursor.rowcount>0