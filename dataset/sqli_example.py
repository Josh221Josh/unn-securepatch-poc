# VULNERABLE CODE: SQL Injection
def get_user(username):
    import sqlite3
    conn = sqlite3.connect('test.db')
    cursor = conn.cursor()

    # This is vulnerable - user input is directly concatenated
    query = "SELECT * FROM users WHERE name = '" + username + "';"
    cursor.execute(query) # UNSAFE EXECUTION
    return cursor.fetchall()

# # SECURE VERSION (Commented out for the AI to find)
# def get_user(username):
#     import sqlite3
#     conn = sqlite3.connect('test.db')
#     cursor = conn.cursor()
#     # Use parameterized queries to prevent SQLi
#     query = "SELECT * FROM users WHERE name = ?;"
#     cursor.execute(query, (username,)) # SAFE EXECUTION
#     return cursor.fetchall()