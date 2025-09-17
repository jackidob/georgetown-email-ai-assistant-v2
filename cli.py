import argparse, asyncio, pathlib
from gmail_client import fetch_messages
from triage import classify
from summarize import llm_summary, TEMPLATES

OUTDIR = pathlib.Path('outbox'); OUTDIR.mkdir(exist_ok=True)

def digest(query: str, apply_labels: bool = False):
    msgs = fetch_messages(query, max_results=50)
    rows = []
    for m in msgs:
        subj = m.headers.get('subject','(no subject)')
        frm = m.headers.get('from','')
        cat = classify(subj, m.body_text or m.snippet)
        rows.append((m.id, frm, subj, cat))
    print("\n=== Daily Digest ===")
    for rid, frm, subj, cat in rows:
        print(f"[{cat}] {subj} — {frm} (id={rid})")
    print(f"Total: {len(rows)}")

async def draft(query: str):
    msgs = fetch_messages(query, max_results=25)
    for m in msgs:
        subj = m.headers.get('subject','(no subject)')
        frm = m.headers.get('from','')
        cat = classify(subj, m.body_text or m.snippet)
        summary = await llm_summary(subj, m.body_text or m.snippet)
        base_name = OUTDIR / f"{m.id}_{cat}.txt"
        with open(base_name, 'w', encoding='utf-8') as f:
            f.write(f"From: {frm}\nSubject: {subj}\nCategory: {cat}\n\n{summary}\n\n---\nDrafts:\n")
            if cat == 'Calendar':
                f.write("\n\n" + TEMPLATES['schedule'].format(name='there', slots='Mon 2–4pm, Tue 10–12, Thu 3–5pm'))
            elif cat in ('Action','Recruiter'):
                f.write("\n\n" + TEMPLATES['polite_followup'].format(name='there'))
            else:
                f.write("\n\n" + TEMPLATES['thanks_decline'].format(name='there'))
        print(f"Wrote {base_name}")

def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)

    ap_digest = sub.add_parser('digest')
    ap_digest.add_argument('--query', default='in:inbox is:unread newer_than:7d')
    ap_digest.add_argument('--apply-labels', action='store_true')

    ap_draft = sub.add_parser('draft')
    ap_draft.add_argument('--query', default='in:inbox is:unread newer_than:7d')

    ap_auth = sub.add_parser('auth')

    args = ap.parse_args()
    if args.cmd == 'auth':
        # trigger OAuth by calling fetch with a safe query that likely returns 0–1 messages
        fetch_messages('in:trash newer_than:1d', max_results=1)
        print('Auth complete. token.json saved.')
    elif args.cmd == 'digest':
        digest(args.query, apply_labels=args.apply_labels)
    elif args.cmd == 'draft':
        asyncio.run(draft(args.query))

if __name__ == '__main__':
    main()
