# import sqlite3
# from contextlib import contextmanager
# from pathlib import Path
# import uuid
# db_path = Path(__file__).with_name('chatbot.db')
# # print(db_conn)
# @contextmanager
# def get_connection():
#     connection = sqlite3.connect(db_path)
#     connection.row_factory = sqlite3.Row
#     connection.execute("PRAGMA foreign_keys = ON")
#     try:
#         yield connection
#         connection.commit()
#     except Exception:
#         connection.rollback()
#         raise
#     finally:
#         connection.close()
        
        
# #create tables
# # def initialize_database():
# #     with get_connection() as conn:
# #         conn.executescript("""
# # CREATE TABLE IF NOT EXISTS users(
# #     user_id TEXT PRIMARY KEY,
# #     name TEXT NOT NULL,
# #     created_at TEXT DEFAULT CURRENT_TIMESTAMP
# # );
# # CREATE TABLE IF NOT EXISTS conversations(
# #     conversation_id TEXT PRIMARY KEY,
# #     user_id TEXT NOT NULL,
# #     title TEXT NOT NULL,
# #     created_at TEXT DEFAULT CURRENT_TIMESTAMP, 

# #     FOREIGN KEY (user_id)
# #     REFERENCES users(user_id)
# #     ON DELETE CASCADE
# # );
# # CREATE TABLE IF NOT EXISTS messages(
# #     message_id INTEGER PRIMARY KEY AUTOINCREMENT, 
# #     conversation_id TEXT NOT NULL, 
# #     role TEXT NOT NULL
# #         CHECK(role IN ('system','user','assistant')),
# #     content TEXT NOT NULL,
# #     created_at TEXT DEFAULT CURRENT_TIMESTAMP,

# #     FOREIGN KEY(conversation_id)
# #     REFERENCES conversations(conversation_id)
# #     ON DELETE CASCADE
# # );
# # CREATE TABLE IF NOT EXISTS converstion_memory(
# #     memory_id INTEGER PRIMARY KEY AUTOINCREMENT,
# #     conversation_id TEXT NOT NULL UNIQUE,
# #     summary TEXT NOT NULL DEFAULT '',
# #     created_at TEXT DEFAULT CURRENT_TIMESTAMP,

# #     FOREIGN KEY (conversation_id)
# #     REFERENCES conversations(conversation_id)
# #     ON DELETE CASCADE
# # );
# # """)

# # print("Database initialized successfully")


# #create tables
# def initialize_database():
#     with get_connection() as conn:
#         conn.executescript("""
#         CREATE TABLE IF NOT EXISTS users (
#             user_id TEXT PRIMARY KEY,
#             name TEXT NOT NULL,
#             created_at TEXT DEFAULT CURRENT_TIMESTAMP
#         );

#         CREATE TABLE IF NOT EXISTS conversations (
#             conversation_id TEXT PRIMARY KEY,
#             user_id TEXT NOT NULL,
#             title TEXT NOT NULL,
#             created_at TEXT DEFAULT CURRENT_TIMESTAMP,
#             FOREIGN KEY (user_id)
#                 REFERENCES users(user_id)
#                 ON DELETE CASCADE
#         );

#         CREATE TABLE IF NOT EXISTS messages (
#             message_id INTEGER PRIMARY KEY AUTOINCREMENT,
#             conversation_id TEXT NOT NULL,
#             role TEXT NOT NULL
#                 CHECK(role IN ('system', 'user', 'assistant')),
#             content TEXT NOT NULL,
#             created_at TEXT DEFAULT CURRENT_TIMESTAMP,
#             FOREIGN KEY (conversation_id)
#                 REFERENCES conversations(conversation_id)
#                 ON DELETE CASCADE
#         );

#         CREATE TABLE IF NOT EXISTS conversation_memory (
#             memory_id INTEGER PRIMARY KEY AUTOINCREMENT,
#             conversation_id TEXT NOT NULL UNIQUE,
#             summary TEXT NOT NULL DEFAULT '',
#             created_at TEXT DEFAULT CURRENT_TIMESTAMP,
#             FOREIGN KEY (conversation_id)
#                 REFERENCES conversations(conversation_id)
#                 ON DELETE CASCADE
#         );
#         """)

#     print("Database initialized successfully")



    






# database.py

import sqlite3

from contextlib import contextmanager
from pathlib import Path

import uuid

DB_PATH = Path(__file__).with_name('chatbot.db')

@contextmanager
def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")

    try:
          yield connection
          connection.commit()
    except Exception:
         connection.rollback()
         raise
    finally:
         connection.close()


# Create Tables
def initialize_database():
    with get_connection() as conn:
        conn.executescript("""
CREATE TABLE IF NOT EXISTS users(
    user_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS conversations(
    conversation_id TEXT PRIMARY KEY,
    user_id TEXT NOT NULL,
    title TEXT NOT NULL,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id)
        REFERENCES users(user_id)
        ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS messages(
    message_id INTEGER PRIMARY KEY AUTOINCREMENT,
    conversation_id TEXT NOT NULL,
    role TEXT NOT NULL
        CHECK(role IN ('system', 'user', 'assistant')),
    content TEXT NOT NULL,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (conversation_id)
        REFERENCES conversations(conversation_id)
        ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS conversation_memory(
    memory_id INTEGER PRIMARY KEY AUTOINCREMENT,
    conversation_id TEXT NOT NULL UNIQUE,
    summary TEXT NOT NULL DEFAULT '',
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (conversation_id)
        REFERENCES conversations(conversation_id)
        ON DELETE CASCADE
);
""")
        
