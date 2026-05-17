# llm.py — общение с LM Studio через OpenAI-совместимый API
import requests
from config import LM_STUDIO_URL, TEMPERATURE, MAX_TOKENS

# Загружаем system prompt из файла
with open("prompts/interviewer.txt", encoding="utf-8") as f:
    SYSTEM_PROMPT = f.read()

conversation_history = []

def ask_interviewer(user_text: str) -> str:
    conversation_history.append({
        "role": "user",
        "content": user_text
    })

    payload = {
        "model": "local-model",
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT}
        ] + conversation_history,
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS,
        "stream": False
    }

    response = requests.post(LM_STUDIO_URL, json=payload, timeout=60)
    response.raise_for_status()

    reply = response.json()["choices"][0]["message"]["content"]
    conversation_history.append({
        "role": "assistant",
        "content": reply
    })
    return reply

def reset_history():
    """Сбросить историю диалога (новое собеседование)"""
    conversation_history.clear()