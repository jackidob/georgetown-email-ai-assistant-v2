# Georgetown Email AI Assistant - User Guide

## 🚀 Quick Start (5 minutes)

### 1. Setup
```bash
# Clone/download the project
cd georgetown-email-ai-assistant-v2

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Gmail Setup (One-time)
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing
3. Enable **Gmail API**
4. Go to **Credentials** → **Create Credentials** → **OAuth client ID**
5. Choose **Desktop application**
6. Download the JSON file and save as `credentials.json` in the project folder
7. Add your email as a test user in OAuth consent screen

### 3. Authenticate
```bash
python cli.py auth
```
This opens your browser for Gmail authorization. The app requests **read-only** access.

### 4. Use It!
```bash
# See your email digest
python cli.py digest

# Generate response drafts
python cli.py draft
```

---

## 📧 How It Works

### Email Categories
Your emails are automatically sorted into 6 categories:

- **📅 Calendar** - Meeting requests, scheduling, events
- **💼 Recruiter** - Job opportunities, interviews, assessments  
- **💰 Finance** - Invoices, payments, bank statements
- **📰 Newsletter** - Promotional emails, digests
- **⚡ Action** - Requires response (questions, deadlines, urgent)
- **ℹ️ FYI** - Informational only

### Smart Features
- **AI Summaries** - Uses OpenAI GPT-4o-mini for concise 3-bullet summaries
- **Auto-Drafting** - Generates personalized response templates
- **Gmail Integration** - Works with any Gmail account
- **Privacy-First** - Read-only access, all drafts saved locally

---

## 🛠️ Commands

### Email Digest
```bash
# Default: last 7 days of unread emails
python cli.py digest

# Custom query
python cli.py digest --query "from:@georgetown.edu newer_than:3d"

# Apply Gmail labels (requires modify scope)
python cli.py digest --apply-labels
```

### Generate Drafts
```bash
# Create response drafts for unread emails
python cli.py draft

# Custom query
python cli.py draft --query "in:inbox is:unread newer_than:7d"
```

### Web API
```bash
# Start web server
python app.py
# Visit http://localhost:8000/docs for API documentation
```

---

## 📝 Gmail Query Examples

```bash
# Georgetown emails only
python cli.py digest --query "from:@georgetown.edu"

# Recent job opportunities
python cli.py digest --query "subject:(job OR interview OR career) newer_than:14d"

# Emails with attachments
python cli.py digest --query "has:attachment -category:promotions"

# Specific sender
python cli.py digest --query "from:recruiter@company.com"

# High priority emails
python cli.py digest --query "is:important is:unread"
```

---

## 📁 Output Files

### Digest Output
Shows categorized emails in your terminal:
```
=== Daily Digest ===
[Action] Voter Registration Information — University Registrar (id=1995972ea3daffe8)
[Calendar] Meeting Invitation — John Smith (id=1995955aec0becbc)
[Recruiter] Software Engineer Role — Tech Corp (id=1995921b33bc857b)
Total: 3
```

### Draft Files
Generated in `outbox/` folder:
```
outbox/
├── 1995972ea3daffe8_Action.txt
├── 1995955aec0becbc_Calendar.txt
└── 1995921b33bc857b_Recruiter.txt
```

Each draft contains:
- Email details (From, Subject, Category)
- AI-generated summary
- Personalized response template

---

## ⚙️ Configuration

### OpenAI Integration (Optional)
```bash
# Set environment variable for AI summaries
export OPENAI_API_KEY="sk-your-key-here"

# Or create .env file
echo "OPENAI_API_KEY=sk-your-key-here" > .env
```

### Customize Templates
Edit `templates/cover.txt` or modify `TEMPLATES` in `summarize.py`:

```python
TEMPLATES = {
    "polite_followup": "Hi {name},\n\nYour custom message here...",
    "schedule": "Hi {name},\n\nMeeting response template...",
    "thanks_decline": "Hi {name},\n\nDecline template..."
}
```

### Enable Sending (Advanced)
1. Uncomment send scopes in `gmail_client.py`
2. Delete `token.json`
3. Re-run `python cli.py auth`

---

## 🔒 Privacy & Security

- **Read-Only by Default** - Cannot send emails without explicit configuration
- **Local Processing** - All data stays on your machine
- **OAuth Security** - Uses Google's secure authentication
- **No Data Collection** - No analytics or tracking

---

## 🆘 Troubleshooting

### Common Issues

**"ModuleNotFoundError"**
```bash
# Make sure virtual environment is activated
source .venv/bin/activate
pip install -r requirements.txt
```

**"Credentials not found"**
- Ensure `credentials.json` is in the project root
- Check that OAuth client ID is set to "Desktop application"

**"No emails found"**
- Try a broader query: `python cli.py digest --query "in:inbox"`
- Check Gmail filters aren't hiding emails

**"Permission denied"**
- Re-run authentication: `python cli.py auth`
- Check OAuth consent screen has your email as test user

### Getting Help
- Check the README.md for detailed setup
- Review Gmail API documentation
- Ensure all dependencies are installed

---

## 🎯 Pro Tips

1. **Start Small** - Use `--query "in:inbox is:unread newer_than:1d"` for recent emails
2. **Custom Queries** - Learn Gmail search operators for powerful filtering
3. **Review Drafts** - Always check generated responses before sending
4. **Backup Token** - Keep `token.json` secure and backed up
5. **Batch Processing** - Use the web API for processing multiple queries

---

## 📊 Example Workflow

```bash
# Morning routine
python cli.py digest --query "in:inbox is:unread newer_than:1d"

# Generate responses for urgent emails
python cli.py draft --query "in:inbox is:unread newer_than:1d"

# Check outbox folder for generated drafts
ls outbox/

# Review and edit drafts before sending
cat outbox/1995972ea3daffe8_Action.txt
```

---

*Best of luck to you. Keep in mind I put this out there for free so don't expect the world. Expect something smaller like a village.*
