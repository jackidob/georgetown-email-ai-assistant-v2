from __future__ import annotations
import os, re
from typing import Optional
import httpx
from dotenv import load_dotenv

load_dotenv()

MODEL = os.getenv("MODEL", "gpt-4o-mini")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_API_BASE = os.getenv("OPENAI_API_BASE", "https://api.openai.com/v1")
REQUEST_TIMEOUT_SECS = float(os.getenv("OPENAI_TIMEOUT_SECS", "30"))

def clean_text(t: Optional[str]) -> str:
    t = re.sub(r"\s+", " ", (t or "")).strip()
    return t[:8000]

def _fallback_summary(subject: str, body: str) -> str:
    lines = (body or "").splitlines()
    sample = " ".join(lines[:6]).strip()[:400]
    return f"Subject: {subject}\nSummary: {sample}..."

async def llm_summary(subject: str, body: str) -> str:
    # No key → always fallback
    if not OPENAI_API_KEY:
        return _fallback_summary(subject, body)

    prompt = (
        "Summarize the email in exactly 3 concise bullet points, then list any action "
        "items with deadlines. Keep total under 120 words.\n\n"
        f"Subject: {subject}\nBody: {clean_text(body)}"
    )

    try:
        async with httpx.AsyncClient(timeout=REQUEST_TIMEOUT_SECS) as client:
            r = await client.post(
                f"{OPENAI_API_BASE}/chat/completions",
                headers={"Authorization": f"Bearer {OPENAI_API_KEY}"},
                json={
                    "model": MODEL,
                    "messages": [{"role": "user", "content": prompt}],
                    "temperature": 0.2,
                },
            )
            r.raise_for_status()
            data = r.json()
            content = data.get("choices", [{}])[0].get("message", {}).get("content", "")
            return content.strip() or _fallback_summary(subject, body)
    except Exception:
        return _fallback_summary(subject, body)

TEMPLATES = {
    "polite_followup": (
        "Hi {name},\n\n"
        "Just following up on the note below. Happy to provide anything else you need.\n\n"
        "Best,\nJack"
    ),
    "schedule": (
        "Hi {name},\n\n"
        "Thanks for reaching out—happy to connect. I’m free {slots}. Do any of these work for you?\n\n"
        "Best,\nJack"
    ),
    "thanks_decline": (
        "Hi {name},\n\n"
        "Thank you for considering me. I’m going to pass this time, but I appreciate the opportunity and hope to keep in touch.\n\n"
        "Best,\nJack"
    ),
}
