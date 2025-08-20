import openai
import os
from dotenv import load_dotenv
import sys

# Load the API key from the .env file
load_dotenv()
client = openai.OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

def analyze_code(file_path):
    """
    Reads a code file and uses the OpenAI API to analyze it for security vulnerabilities.
    """
    try:
        with open(file_path, 'r') as file:
            code_content = file.read()
    except FileNotFoundError:
        print(f"Error: File {file_path} not found.")
        return None

    # Craft a precise, chain-of-thought style prompt
    prompt = f"""
    ACT AS A SENIOR CYBERSECURITY CODE REVIEWER.

    TASK: Analyze the following Python code for security vulnerabilities.

    CODE FOR ANALYSIS:
    ```python
    {code_content}
    ```

    INSTRUCTIONS:
    1.  **THINK STEP-BY-STEP:** Trace the flow of user input. Identify dangerous functions (e.g., `exec`, `eval`, `os.system`, string-based SQL queries, `open()` with user input).
    2.  **CLASSIFY:** Clearly state the type of any vulnerability found (e.g., SQL Injection, Path Traversal, Command Injection, XSS).
    3.  **EXPLAIN THE RISK:** Provide a 1-sentence explanation of the potential impact.
    4.  **PROVIDE A FIX:** Output a corrected version of the code snippet that fixes the most critical vulnerability. Ensure the fix is syntactically correct and secure.
    5.  **OUTPUT FORMAT:** Structure your final answer clearly under the headings: 
        - VULNERABILITY FOUND: 
        - TYPE: 
        - RISK: 
        - FIXED CODE:
    """

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",  # Cost-effective and capable
            messages=[
                {"role": "system", "content": "You are a precise and helpful security auditing assistant. You provide clear, actionable fixes."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.1  # Low temperature for more deterministic, factual outputs
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"An error occurred with the API: {e}"

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python scanner.py <path_to_python_file>")
        sys.exit(1)

    file_path = sys.argv[1]
    print(f"🔍 Analyzing {file_path} for security vulnerabilities...\n")
    print("="*50)
    result = analyze_code(file_path)
    print(result)
    print("="*50)