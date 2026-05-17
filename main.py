# main.py
import config
from asr import record_audio, transcribe
from llm import ask_interviewer, reset_history
from tts import speak

BANNER = """
╔══════════════════════════════════════╗
║     ТРЕНАЖЁР СОБЕСЕДОВАНИЙ  v1.0    ║
╚══════════════════════════════════════╝
Команды:
  'стоп'   → завершить и получить фидбек
  'сброс'  → начать новое собеседование
  Ctrl+C   → выйти
"""

def start_session():
    print("\n🚀 Начинаем собеседование...\n")
    opening = ask_interviewer(
        "Начни собеседование. Представься коротко и задай первый технический вопрос."
    )
    print(f"\n👔 Интервьюер: {opening}\n")
    speak(opening)

def request_feedback():
    print("\n📋 Запрашиваю финальный фидбек...\n")
    feedback = ask_interviewer(
        "Дай структурированный фидбек по нашему собеседованию: "
        "сильные стороны кандидата, зоны роста, общее впечатление. "
        "Будь конкретным и честным."
    )
    print(f"\n📊 Фидбек:\n{feedback}\n")
    speak(feedback)

def main():
    print(BANNER)
    start_session()

    while True:
        try:
            cmd = input("\n'стоп' → фидбек | 'сброс' → новое | Enter → ответить\n> ").strip().lower()

            if cmd == "стоп":
                request_feedback()
                break

            if cmd == "сброс":
                reset_history()
                print("\n🔄 Начинаем заново.\n")
                start_session()
                continue

            # Пустой Enter — начинаем запись
            audio = record_audio()
            user_text = transcribe(audio)

            if not user_text:
                print("⚠️  Ничего не записано — попробуйте ещё раз")
                continue

            print(f"\n👤 Вы: {user_text}")

            reply = ask_interviewer(user_text)
            print(f"\n👔 Интервьюер: {reply}\n")
            speak(reply)

        except KeyboardInterrupt:
            print("\n\n👋 Выход. Удачи на реальном собеседовании!")
            break

if __name__ == "__main__":
    main()