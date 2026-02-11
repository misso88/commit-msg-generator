from openai import OpenAI
from config import OPENAI_API_KEY, MODEL_NAME

def load_prompt() -> str:
    with open("prompt.txt", "r", encoding="utf-8") as f:
        return f.read()

def generate_commit_message(diff_text: str) -> str:
    prompt = load_prompt()
    client = OpenAI(api_key=OPENAI_API_KEY)

    # diff 너무 길면 잘라냄 (안전장치)
    diff_text = diff_text[:8000]

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": prompt},
            {
                "role": "user",
                "content": f"Here is the git diff:\n\n{diff_text}"
            }
        ],
        temperature=0.2,
        max_tokens=50
    )

    return response.choices[0].message.content.strip()
