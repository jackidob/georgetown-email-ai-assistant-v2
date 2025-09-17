from fastapi import FastAPI
from pydantic import BaseModel
from gmail_client import fetch_messages
from triage import classify
from summarize import llm_summary

app = FastAPI()

class Query(BaseModel):
    query: str

@app.post('/api/digest')
def api_digest(q: Query):
    msgs = fetch_messages(q.query, max_results=20)
    out = []
    for m in msgs:
        subj = m.headers.get('subject','(no subject)')
        frm = m.headers.get('from','')
        cat = classify(subj, m.body_text or m.snippet)
        out.append({'id': m.id, 'from': frm, 'subject': subj, 'category': cat})
    return {'count': len(out), 'items': out}

class DraftReq(BaseModel):
    subject: str
    body: str

@app.post('/api/summarize')
async def api_summarize(d: DraftReq):
    s = await llm_summary(d.subject, d.body)
    return {'summary': s}
