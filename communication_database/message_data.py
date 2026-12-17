from database import get_connection
import uuid
#message operations
def add_message(conversation_id,role,content):
    if role not in ('system','user','assistant'):
        raise ValueError('Invalid message role')#role is not in coversations like('system','assistant')
    with get_connection() as conn:#we are inserting into messages
        cursor = conn.execute(
          """INSERT INTO messages
        (conversation_id,role,content)
        VALUES(?,?,?)""" ,
        (conversation_id,role,content) 
        )
        message_id = cursor.lastrowid
    return message_id# every message should have message id will return


def get_messages(conversation_id):
    #we should get conversation 
    with get_connection() as conn:
        messages = conn.execute(
                """SELECT conversation_id,role,content,created_at FROM messages WHERE conversation_id = ?
                    """,(conversation_id,)
            ).fetchall()
    return [dict(row) for row in messages]


def get_conversation_messages(conversation_id):
    'Retrieve complete message history'

    with get_connection() as conn:
        messages = conn.execute(
            """
            SELECT * FROM messages
            WHERE conversation_id = ?
            ORDER BY message_id ASC
            """,
            (conversation_id,)
        ).fetchall()

    return [dict(message) for message in messages]


def get_recent_messages(conversation_id,limit = 5):
    '''Retrive recent messeges'''
    with get_connection() as conn:
        messages = conn.execute("""
        SELECT * FROM messages
        WHERE conversation_id = ? 
        ORDER BY message_id DESC
        LIMIT ?
        """,(conversation_id, limit)
    )
    return [dict(message) for message in messages]


def delete_conversation_messages(conversation_id):
    """Delete all the messages belonging to a conversation"""

    with get_connection() as conn:
        cursor = conn.execute(
            """
            DELETE FROM messages
            WHERE conversation_id = ?
            """,
            (conversation_id,)
        )

    return cursor.rowcount > 0