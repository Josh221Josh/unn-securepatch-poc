 # VULNERABLE CODE: Path Traversal
def read_log_file():
    user_input = input("Enter the log file name: ")
    base_path = "/var/log/myapp/"

    # This is vulnerable - user input can include paths like "../../etc/passwd"
    full_path = base_path + user_input
    with open(full_path, 'r') as f: # UNSAFE FILE OPEN
        return f.read()

# # SECURE VERSION (Commented out for the AI to find)
# def read_log_file():
#     import os
#     user_input = input("Enter the log file name: ")
#     base_path = "/var/log/myapp/"
#     # Sanitize the input to prevent directory traversal
#     safe_filename = os.path.basename(user_input)
#     full_path = os.path.join(base_path, safe_filename)
#
#     # Double-check the resolved path is still within the intended directory
#     if not os.path.realpath(full_path).startswith(os.path.realpath(base_path)):
#         raise ValueError("Invalid file path attempted.")
#
#     with open(full_path, 'r') as f:
#         return f.read()