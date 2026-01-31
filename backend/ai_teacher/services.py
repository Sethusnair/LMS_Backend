import os
import requests
from dotenv import load_dotenv

load_dotenv()

AI_PROVIDER = os.getenv("AI_PROVIDER", "ollama")
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3")


def generate_topics_from_syllabus(syllabus_text):
    if AI_PROVIDER == "ollama":
        return ollama_generate_topics(syllabus_text)
    else:
        return fallback_topics(syllabus_text)


def ollama_generate_topics(syllabus_text):
    prompt = f"""
You are a teacher.
Break this syllabus into ordered teaching topics.
Return only a numbered list.

Syllabus:
{syllabus_text}
"""

    response = requests.post(
        f"{OLLAMA_URL}/api/generate",
        json={
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False
        },
        timeout=120
    )

    data = response.json()
    text = data["response"]

    topics = []
    for line in text.split("\n"):
        line = line.strip()
        if "." in line:
            topics.append(line.split(".", 1)[1].strip())

    return topics


def fallback_topics(syllabus_text):
    lines = syllabus_text.replace("Unit", "").split("\n")
    topics = []
    for line in lines:
        parts = line.replace(":", "").split(",")
        for p in parts:
            if p.strip():
                topics.append(p.strip())
    return topics

def ollama_generate_lesson(topic_title):
    prompt = f"""
You are a school teacher.
Teach this topic in simple language.
Include:
1. Explanation
2. Examples
3. Key points

Topic: {topic_title}
"""

    response = requests.post(
        f"{OLLAMA_URL}/api/generate",
        json={
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False
        },
        timeout=120
    )

    data = response.json()
    return data["response"]

def ollama_generate_questions(topic_title, count=5):
    prompt = f"""
You are a strict exam question generator.

Generate exactly {count} multiple choice questions from this topic.

FORMAT RULES (MUST FOLLOW EXACTLY):
Do NOT write anything else.
Do NOT write explanations.
ONLY use this format:

Q: question text
A) option
B) option
C) option
D) option
Answer: A

Repeat for each question.

Topic: {topic_title}
"""

    response = requests.post(
        f"{OLLAMA_URL}/api/generate",
        json={
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False
        },
        timeout=120
    )

    return response.json()["response"]

def parse_questions(ai_text):
    questions = []
    blocks = ai_text.split("Q:")

    for block in blocks:
        block = block.strip()
        if not block:
            continue

        lines = [l.strip() for l in block.split("\n") if l.strip()]

        if len(lines) < 6:
            continue  # skip malformed question

        q_text = lines[0]

        opts = {}
        correct = None

        for line in lines[1:]:
            if line.startswith("A)"):
                opts["A"] = line[2:].strip()
            elif line.startswith("B)"):
                opts["B"] = line[2:].strip()
            elif line.startswith("C)"):
                opts["C"] = line[2:].strip()
            elif line.startswith("D)"):
                opts["D"] = line[2:].strip()
            elif line.lower().startswith("answer"):
                correct = line.split(":")[-1].strip()
                correct = correct.replace(")", "").strip()  # clean "B)"

        if len(opts) == 4 and correct in ["A", "B", "C", "D"]:
            questions.append({
                "question_text": q_text,
                "option_a": opts["A"],
                "option_b": opts["B"],
                "option_c": opts["C"],
                "option_d": opts["D"],
                "correct_option": correct
            })

    return questions



