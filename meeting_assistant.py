"""
Meeting Assistant MVP
Транскрибирует аудио встречи и извлекает задачи/решения

Установка:
pip install openai anthropic fastapi uvicorn python-multipart

Запуск:
uvicorn meeting_assistant:app --reload --port 8000
"""

import os
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import tempfile
import json

import openai
import anthropic

app = FastAPI()

# CORS для Lovable или любого фронтенда
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

openai_client = openai.OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
anthropic_client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))


def transcribe_audio(file_path: str) -> str:
    """Транскрибация через Whisper"""
    with open(file_path, "rb") as audio_file:
        transcript = openai_client.audio.transcriptions.create(
            model="whisper-1",
            file=audio_file,
            language="ru"
        )
    return transcript.text


def analyze_meeting(transcript: str) -> dict:
    """Анализ транскрипта через Claude"""
    
    prompt = f"""Ты ассистент для анализа деловых встреч.

Проанализируй транскрипт встречи и верни ТОЛЬКО JSON без markdown, без пояснений.

Транскрипт:
{transcript}

Верни JSON в таком формате:
{{
  "summary": "краткое резюме встречи 2-3 предложения",
  "decisions": [
    "решение 1",
    "решение 2"
  ],
  "tasks": [
    {{
      "task": "описание задачи",
      "responsible": "имя ответственного или 'не указан'",
      "deadline": "дедлайн или 'не указан'"
    }}
  ],
  "next_meeting": "дата следующей встречи или 'не обсуждалось'",
  "follow_up_email": "готовый текст follow-up письма участникам"
}}"""

    message = anthropic_client.messages.create(
        model="claude-opus-4-5",
        max_tokens=2000,
        messages=[{"role": "user", "content": prompt}]
    )
    
    result_text = message.content[0].text
    
    # Убираем возможные markdown блоки
    result_text = result_text.replace("```json", "").replace("```", "").strip()
    
    return json.loads(result_text)


@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):
    """
    Принимает аудио файл, возвращает анализ встречи
    Поддерживает: mp3, mp4, wav, m4a, webm
    """
    try:
        # Сохраняем файл временно
        suffix = "." + file.filename.split(".")[-1]
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
            content = await file.read()
            tmp.write(content)
            tmp_path = tmp.name
        
        # Транскрибируем
        transcript = transcribe_audio(tmp_path)
        
        # Анализируем
        analysis = analyze_meeting(transcript)
        analysis["transcript"] = transcript
        
        # Удаляем временный файл
        os.unlink(tmp_path)
        
        return JSONResponse(content=analysis)
    
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"error": str(e)}
        )


@app.post("/analyze-text")
async def analyze_text(data: dict):
    """
    Принимает текст транскрипта напрямую (для тестирования)
    Body: {"transcript": "текст встречи..."}
    """
    try:
        transcript = data.get("transcript", "")
        if not transcript:
            return JSONResponse(status_code=400, content={"error": "transcript is required"})
        
        analysis = analyze_meeting(transcript)
        analysis["transcript"] = transcript
        
        return JSONResponse(content=analysis)
    
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})


@app.get("/health")
def health():
    return {"status": "ok"}


# ============================================================
# Пример для тестирования без сервера (запусти как скрипт)
# ============================================================
if __name__ == "__main__":
    test_transcript = """
    Иван: Итак, начнём. Обсудим запуск нового продукта.
    Мария: Я думаю нам нужно перенести дедлайн с 1 марта на 15 марта, команда не успевает.
    Иван: Согласен. Принято — переносим на 15 марта.
    Мария: Отлично. Тогда мне нужно обновить маркетинговые материалы.
    Иван: Да, Мария возьми на себя обновление лендинга до 10 марта.
    Алексей: Я займусь техническим тестированием, закончу к 12 марта.
    Иван: Хорошо. Следующая встреча — 13 марта в 10:00.
    """
    
    result = analyze_meeting(test_transcript)
    print(json.dumps(result, ensure_ascii=False, indent=2))
