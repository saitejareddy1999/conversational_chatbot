#by using conversation _memory we can get the summary of the conversation and we can store it in 
#the database so that we can use it for future reference
from database import get_connection

def get_summary(conversation_id):
    '''retrive(only one) summary based upon conversation'''
    with get_connection() as conn:
        summary = conn.execute(
            """SELECT * FROM conversation_memory
            WHERE conversation_id = ?""",(conversation_id,)
        ).fetchone()
    return dict(summary) if summary else None


def save_summary_conversation(conversation_id,summary):
    '''insert or update conversation memory or summary'''
    with get_connection() as conn:
        conn.execute(
            """INSERT INTO conversation_memory
            (conversation_id,summary)
            VALUES (?,?)

            ON CONFLICT(conversation_id)
            DO UPDATE SET
            summary = excluded_summary,
            updated_at = current_timestamp""",
            (conversation_id,summary)
        )
    return get_summary(conversation_id)


def delete_summary(conversation_id):
    '''delete summary for a converstion'''
    with get_connection() as conn:
        cursor = conn.execute(
          """DELETE FROM conversation_memory
          WHERE conversation_id = ?""" ,
          (conversation_id,) 
        )
        return cursor.rowcount>0

