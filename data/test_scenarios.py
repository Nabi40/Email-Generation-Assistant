TEST_SCENARIOS = [
    {
        "intent": "Follow up after a project meeting",
        "facts": [
            "Meeting was held yesterday",
            "Discussed website redesign",
            "Proposal will be sent by Friday"
        ],
        "tone": "formal",
        "reference": """Subject: Follow-Up on Website Redesign Meeting

Dear [Recipient],

Thank you for meeting with me yesterday to discuss the website redesign project. I appreciated the opportunity to review your goals and requirements.

As discussed, I will prepare and send the proposal by Friday.

Best regards,
[Your Name]"""
    },
    {
        "intent": "Request missing invoice details",
        "facts": [
            "Invoice number is INV-2045",
            "Payment date is missing",
            "Need updated copy by tomorrow"
        ],
        "tone": "polite",
        "reference": "Subject: Request for Updated Invoice Details\n\nDear [Recipient],\n\nI hope you are well. I noticed that invoice INV-2045 is missing the payment date. Could you please send an updated copy by tomorrow?\n\nBest regards,\n[Your Name]"
    },
    {
        "intent": "Apologize for delayed response",
        "facts": [
            "Response was delayed due to internal review",
            "Documents are now attached",
            "Available for questions"
        ],
        "tone": "empathetic",
        "reference": "Subject: Apology for the Delayed Response\n\nDear [Recipient],\n\nI apologize for the delay in getting back to you. The response took longer than expected due to an internal review process.\n\nThe requested documents are now attached, and I am available to answer any questions.\n\nBest regards,\n[Your Name]"
    },
    {
        "intent": "Schedule a client demo",
        "facts": [
            "Demo is for AI dashboard",
            "Available on Tuesday or Thursday",
            "Session will take 30 minutes"
        ],
        "tone": "professional",
        "reference": "Subject: Scheduling AI Dashboard Demo\n\nDear [Recipient],\n\nI would like to schedule a demo of the AI dashboard. I am available on Tuesday or Thursday, and the session should take approximately 30 minutes.\n\nPlease let me know which option works best for you.\n\nBest regards,\n[Your Name]"
    },
    {
        "intent": "Urgent reminder for contract signature",
        "facts": [
            "Contract must be signed today",
            "Project starts tomorrow",
            "Delay may affect onboarding"
        ],
        "tone": "urgent",
        "reference": "Subject: Urgent: Contract Signature Required Today\n\nDear [Recipient],\n\nThis is a reminder that the contract must be signed today, as the project is scheduled to begin tomorrow.\n\nAny delay may affect the onboarding process, so your prompt attention would be appreciated.\n\nBest regards,\n[Your Name]"
    },
    {
        "intent": "Thank a recruiter after interview",
        "facts": [
            "Interview was for AI Engineer role",
            "Enjoyed discussing LLM evaluation",
            "Excited about the opportunity"
        ],
        "tone": "warm",
        "reference": "Subject: Thank You for the Interview\n\nDear [Recipient],\n\nThank you for the opportunity to interview for the AI Engineer role. I enjoyed discussing LLM evaluation and learning more about the team’s work.\n\nI am excited about the opportunity and look forward to hearing from you.\n\nBest regards,\n[Your Name]"
    },
    {
        "intent": "Request proposal details",
        "facts": [
            "Need pricing breakdown",
            "Need delivery timeline",
            "Decision will be made next week"
        ],
        "tone": "formal",
        "reference": "Subject: Request for Proposal Details\n\nDear [Recipient],\n\nCould you please share the pricing breakdown and delivery timeline for the proposal? We plan to make a decision next week.\n\nBest regards,\n[Your Name]"
    },
    {
        "intent": "Notify client about maintenance",
        "facts": [
            "Maintenance is scheduled for Saturday",
            "Expected downtime is 2 hours",
            "Services will resume automatically"
        ],
        "tone": "clear",
        "reference": "Subject: Scheduled Maintenance Notice\n\nDear [Recipient],\n\nPlease note that maintenance is scheduled for Saturday. The expected downtime is approximately 2 hours, and services will resume automatically once maintenance is complete.\n\nBest regards,\n[Your Name]"
    },
    {
        "intent": "Ask professor for recommendation letter",
        "facts": [
            "Applying for MSc in AI and Data Science",
            "Deadline is 20 July",
            "CV and transcript are attached"
        ],
        "tone": "respectful",
        "reference": "Subject: Request for Recommendation Letter\n\nDear Professor,\n\nI hope you are doing well. I am applying for an MSc in AI and Data Science, and I would be grateful if you could provide a recommendation letter.\n\nThe deadline is 20 July. I have attached my CV and transcript for your reference.\n\nBest regards,\n[Your Name]"
    },
    {
        "intent": "Inform team about project completion",
        "facts": [
            "Backend API is completed",
            "Testing passed successfully",
            "Deployment is planned for Monday"
        ],
        "tone": "positive",
        "reference": "Subject: Project Completion Update\n\nDear Team,\n\nI am pleased to share that the backend API has been completed, and testing has passed successfully.\n\nDeployment is planned for Monday.\n\nBest regards,\n[Your Name]"
    }
]