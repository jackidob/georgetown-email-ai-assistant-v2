#!/usr/bin/env python3
"""
Georgetown Email AI Assistant - Demo Script
Shows the capabilities without requiring Gmail authentication
"""

import asyncio
from triage import classify
from summarize import llm_summary, _fallback_summary

def demo_triage():
    """Demonstrate email triage functionality"""
    print("🔍 EMAIL TRIAGE DEMO")
    print("=" * 50)
    
    demo_emails = [
        {
            "subject": "Meeting Request - Project Discussion",
            "body": "Hi Jack, can we schedule a meeting next week to discuss the project timeline? I'm available Tuesday or Wednesday afternoon.",
            "from": "sarah.johnson@company.com"
        },
        {
            "subject": "Software Engineer Position at TechCorp",
            "body": "We have an exciting opportunity for a software engineer. Please find the job description attached. The role includes competitive salary and benefits.",
            "from": "hr@techcorp.com"
        },
        {
            "subject": "Monthly Invoice - $299.00",
            "body": "Your monthly subscription invoice is ready. Payment due by the 15th. Thank you for your business!",
            "from": "billing@service.com"
        },
        {
            "subject": "Weekly Tech Newsletter",
            "body": "This week in tech: AI breakthroughs, startup funding, and industry trends. Unsubscribe here if you no longer wish to receive these updates.",
            "from": "newsletter@technews.com"
        },
        {
            "subject": "URGENT: Document Review Needed",
            "body": "Can you please review the attached contract by Friday? This is time-sensitive and needs your approval.",
            "from": "legal@company.com"
        },
        {
            "subject": "Policy Update - Remote Work",
            "body": "Just wanted to let you know about our updated remote work policy. No action required on your part.",
            "from": "hr@company.com"
        }
    ]
    
    for email in demo_emails:
        category = classify(email["subject"], email["body"])
        print(f"[{category:>10}] {email['subject']}")
        print(f"            From: {email['from']}")
        print()
    
    print(f"Total emails processed: {len(demo_emails)}")
    print()

async def demo_summaries():
    """Demonstrate AI summary functionality"""
    print("🤖 AI SUMMARY DEMO")
    print("=" * 50)
    
    demo_email = {
        "subject": "Project Update and Next Steps",
        "body": """
        Hi Jack,
        
        I hope this email finds you well. I wanted to provide you with an update on our Q4 project progress.
        
        We've successfully completed the initial research phase and have identified three key areas for improvement:
        1. User interface optimization
        2. Performance enhancements
        3. Security updates
        
        The development team has been working diligently and we're currently 60% complete with the implementation. 
        We're on track to meet our December 15th deadline.
        
        Next steps:
        - Complete user testing by November 30th
        - Finalize documentation by December 5th
        - Deploy to production by December 15th
        
        I'd like to schedule a meeting next week to discuss any concerns or questions you might have. 
        Please let me know your availability.
        
        Best regards,
        Sarah Johnson
        Project Manager
        """
    }
    
    print(f"Original Email:")
    print(f"Subject: {demo_email['subject']}")
    print(f"Body: {demo_email['body'][:200]}...")
    print()
    
    # Try AI summary first, fallback if no API key
    try:
        summary = await llm_summary(demo_email["subject"], demo_email["body"])
        print("AI-Generated Summary:")
        print(summary)
    except Exception as e:
        print("Using fallback summary (no OpenAI API key):")
        summary = _fallback_summary(demo_email["subject"], demo_email["body"])
        print(summary)
    
    print()

def demo_templates():
    """Demonstrate response templates"""
    print("📝 RESPONSE TEMPLATES DEMO")
    print("=" * 50)
    
    from summarize import TEMPLATES
    
    print("Available response templates:")
    print()
    
    for template_name, template_content in TEMPLATES.items():
        print(f"Template: {template_name}")
        print(template_content.format(name="Sarah", slots="Mon 2-4pm, Tue 10-12pm"))
        print("-" * 30)
        print()

def demo_gmail_queries():
    """Show example Gmail queries"""
    print("🔍 GMAIL QUERY EXAMPLES")
    print("=" * 50)
    
    queries = [
        ("Recent unread emails", "in:inbox is:unread newer_than:7d"),
        ("Georgetown emails only", "from:@georgetown.edu"),
        ("Job opportunities", "subject:(job OR interview OR career) newer_than:14d"),
        ("Emails with attachments", "has:attachment -category:promotions"),
        ("High priority emails", "is:important is:unread"),
        ("Specific sender", "from:recruiter@company.com"),
        ("Calendar invitations", "subject:(meeting OR schedule OR calendar)"),
        ("Finance related", "subject:(invoice OR payment OR billing)"),
    ]
    
    for description, query in queries:
        print(f"{description:25} → {query}")
    
    print()

async def main():
    """Run the complete demo"""
    print("🎓 GEORGETOWN EMAIL AI ASSISTANT - DEMO")
    print("=" * 60)
    print("This demo shows the capabilities without requiring Gmail access")
    print()
    
    demo_triage()
    await demo_summaries()
    demo_templates()
    demo_gmail_queries()
    
    print("🚀 READY TO USE!")
    print("=" * 50)
    print("To get started with your actual Gmail:")
    print("1. Follow the setup instructions in USER_GUIDE.md")
    print("2. Run: python cli.py auth")
    print("3. Run: python cli.py digest")
    print("4. Run: python cli.py draft")
    print()
    print("Happy email organizing! 📧✨")

if __name__ == "__main__":
    asyncio.run(main())
