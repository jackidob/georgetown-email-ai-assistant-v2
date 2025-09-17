import re
from typing import Dict

CATEGORY_PATTERNS: Dict[str, str] = {
    'Calendar': r'(?i)when|schedule|availability|calendar|meet|zoom|teams|invite',
    'Recruiter': r'(?i)recruit|interview|hirevue|assessment|role|position|resume|cv',
    'Finance': r'(?i)invoice|receipt|payment|statement|bank|treasury|wire|transfer',
    'Newsletter': r'(?i)unsubscribe|newsletter|digest|roundup|sale|promo',
    'Action': r'(?i)can you|please|deadlines?|due|asap|follow up|urgent',
    'FYI': r'(?i)fyi|for your information|heads up|just so you know'
}

def classify(subject: str, body: str) -> str:
    text = f"{subject}\n{body}"
    for cat, pat in CATEGORY_PATTERNS.items():
        if re.search(pat, text):
            return cat
    # fallback: action if addressed to you or has a question mark
    if '?' in text or re.search(r'(?i)Jack|jad447@university.edu', text):
        return 'Action'
    return 'FYI'
