from database import get_connection
import uuid

#user operations
def get_user(user_id):
    print("get_user received:", user_id)
    # Check all records in the users table
    with get_connection() as conn:
        # all_users = conn.execute(
        #     "SELECT * FROM users"
        # ).fetchall()

        # print("2. All users in database:")
        # for row in all_users:
        #     print(dict(row))
    
        user = conn.execute("""SELECT * from users WHERE user_id = ? """,(user_id,)
                            ).fetchone()
        print("user:", user)
    return dict(user) if user else None

    
#create user
def create_user(user_id,name):
    print("create_user received:", user_id, name)
    with get_connection() as conn:
        conn.execute("""INSERT OR IGNORE INTO users(user_id,name)
                    VALUES(?,?)""",(user_id,name)
        )
        print("user created successfully",user_id,name)
    return get_user(user_id)


def get_all_users():
    with get_connection() as conn:
        users = conn.execute(
            """SELECT * from users order BY
            created_at Desc"""
        ).fetchall()
    return [dict(row)for row in users]


def update_user(user_id,new_name):
    '''update user name'''
    with get_connection() as conn:
        cursor = conn.execute(
            """UPDATE users SET name = ?
            WHERE user_id = ?""",(user_id,new_name)
        )
    return get_user(user_id = user_id if cursor.rowcount > 0 else None)
#need to update for if there are more than 1 user


def delete_user(user_id):
    '''Delete a user'''

    with get_connection() as conn:
        cursor = conn.execute(
            """
            DELETE FROM users
            WHERE user_id = ?
            """,
            (user_id,)
        )
    return cursor.rowcount>0