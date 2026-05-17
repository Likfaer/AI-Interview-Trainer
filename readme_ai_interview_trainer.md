# AI Interview Trainer

Голосовой тренажёр технических собеседований с использованием локальной LLM, распознавания речи через Whisper и синтеза речи через Silero TTS.

Проект позволяет:
- проводить имитацию технического интервью;
- отвечать голосом через микрофон;
- получать вопросы от AI-интервьюера;
- получать финальный фидбек после завершения сессии;
- запускать всё локально без облачных API.

---

## Возможности

- Голосовой ввод через микрофон
- Распознавание речи через `faster-whisper`
- AI-интервьюер через LM Studio
- Озвучка ответов через Silero TTS
- История диалога и контекст интервью
- Команды для сброса и завершения интервью

---

## Структура проекта

```text
ai-interview-trainer/
│
├── main.py                 # Основной цикл приложения
├── asr.py                  # Запись и распознавание речи
├── llm.py                  # Работа с LM Studio API
├── tts.py                  # Синтез речи через Silero
├── config.py               # Конфигурация проекта
├── requirements.txt        # Зависимости
│
└── prompts/
    ├── interviewer.txt     # System prompt интервьюера
    └── interviewer2.txt
```

---

## Требования

- Python 3.10+
- Установленный и запущенный LM Studio
- Загруженная локальная модель в LM Studio
- Рабочий микрофон

---

## Установка

### 1. Клонирование проекта

```bash
git clone <repo-url>
cd ai-interview-trainer
```

### 2. Создание виртуального окружения

Linux / macOS:

```bash
python -m venv venv
source venv/bin/activate
```

Windows:

```powershell
python -m venv venv
venv\Scripts\activate
```

### 3. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 4. Установка PyTorch

CPU версия:

```bash
pip install torch torchvision torchaudio
```

CUDA версия (пример):

```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
```

---

## Настройка LM Studio

### 1. Установите LM Studio

Сайт:

```text
https://lmstudio.ai
```

### 2. Загрузите модель

Подойдут, например:

- Mistral
- Llama
- DeepSeek
- Qwen

### 3. Запустите локальный сервер

В LM Studio:

```text
Developer → Local Server → Start Server
```

По умолчанию используется:

```text
http://localhost:1234
```

---

## Конфигурация

Файл `config.py`:

```python
LM_STUDIO_URL  = "http://localhost:1234/v1/chat/completions"
WHISPER_MODEL  = "medium"
WHISPER_DEVICE = "cpu"
SAMPLE_RATE    = 16000
TEMPERATURE    = 0.7
MAX_TOKENS     = 300
```

### Параметры

| Параметр | Описание |
|---|---|
| `LM_STUDIO_URL` | URL локального API LM Studio |
| `WHISPER_MODEL` | Модель Whisper (`base`, `medium`, `large-v2`) |
| `WHISPER_DEVICE` | Устройство для Whisper (`cpu` / `cuda`) |
| `TEMPERATURE` | Креативность ответов интервьюера |
| `MAX_TOKENS` | Максимальная длина ответа |

---

## Запуск

```bash
python main.py
```

После запуска:

```text
🚀 Начинаем собеседование...
```

AI-интервьюер представится и задаст первый вопрос.

---

## Управление

| Команда | Действие |
|---|---|
| `Enter` | Начать / остановить запись |
| `стоп` | Завершить интервью и получить фидбек |
| `сброс` | Начать новое интервью |
| `Ctrl+C` | Выход из программы |

---

## Как это работает

### 1. Запись речи

Модуль `asr.py`:
- записывает аудио через `sounddevice`;
- сохраняет временный `.wav` файл;
- отправляет аудио в Whisper.

### 2. Распознавание речи

Используется:

```python
from faster_whisper import WhisperModel
```

### 3. Генерация вопросов

`llm.py`:
- хранит историю диалога;
- отправляет сообщения в LM Studio;
- получает ответы интервьюера.

### 4. Озвучка ответов

`tts.py` использует:

```python
snakers4/silero-models
```

Ответы интервьюера озвучиваются автоматически.

---

## Кастомизация интервьюера

Промпт находится в:

```text
prompts/interviewer.txt
```

Можно изменить:
- стиль интервью;
- строгость интервьюера;
- уровень вопросов;
- специализацию (Python, Frontend, DevOps и т.д.).

Пример:

```text
Ты senior Python interviewer.
Задавай только backend-вопросы.
Будь строгим и задавай follow-up вопросы.
```

---

## Возможные улучшения

- Поддержка английского языка
- Streaming ответов
- GUI интерфейс
- Оценка soft skills
- Сохранение истории интервью
- Поддержка нескольких ролей
- Автоматический анализ резюме

---

## Возможные проблемы

### Нет звука

Проверьте:
- подключение микрофона;
- системное аудио;
- разрешения ОС.

### LM Studio недоступен

Убедитесь, что:
- сервер запущен;
- URL корректный;
- модель загружена.

### Медленное распознавание

Попробуйте:

```python
WHISPER_MODEL = "base"
```

или использовать GPU:

```python
WHISPER_DEVICE = "cuda"
```

---

## Технологии

- Python
- LM Studio
- faster-whisper
- Silero TTS
- PyTorch
- sounddevice

---

## Лицензия

MIT

