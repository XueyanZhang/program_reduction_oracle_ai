# Please install OpenAI SDK first: `pip3 install openai`
import os
import argparse
from openai import OpenAI

# Parse command-line arguments
parser = argparse.ArgumentParser(description='Generate C-Reduce interestingness test')
parser.add_argument('--compiler', required=True, help='Absolute path to compiler')
parser.add_argument('--command', required=True, help='Compilation command')
parser.add_argument('--error', required=True, help='Error message or property of interest')
args = parser.parse_args()

# Read the system prompt from your markdown file
def get_sys_prompt():
    with open('system_prompt.md', 'r', encoding='utf-8') as f:
        system_prompt = f.read()
    return system_prompt

def get_user_prompt(compiler, command, error):
    user_prompt = """
    Generate a C-Reduce interestingness test for the following compiler bug:

    **Compiler:**
    {COMPILER_PATH_ABSOLUTE}

    **Command:**
    {COMPILE_COMMAND}

    **Property of Interest Output:**
    {ERROR_MESSAGE}
    """

    return user_prompt.format(COMPILER_PATH_ABSOLUTE=compiler, COMPILE_COMMAND=command, ERROR_MESSAGE=error)

def generate_oracle():
    client = OpenAI(
        api_key=os.environ.get('DEEPSEEK_API_KEY'),
        base_url="https://api.deepseek.com"
    )

    system_prompt = get_sys_prompt()
    user_prompt = get_user_prompt(args.compiler, args.command, args.error)

    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        stream=False
    )

    print(response.choices[0].message.content)

if __name__ == "__main__":
    generate_oracle()