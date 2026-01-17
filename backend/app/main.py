from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from app.email_graph import email_agent
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI()

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class DraftRequest(BaseModel):
    text: str
    to: str


class ApproveRequest(BaseModel):
    user_input: str
    email_to: str
    subject: str
    body: str
    approved: bool


@app.on_event("startup")
async def startup_event():
    """Validate environment variables on startup"""
    print("\n🚀 Starting AI Email Agent Backend...")
    email_user = os.getenv("EMAIL_USER")
    email_pass = os.getenv("EMAIL_PASS")
    groq_api = os.getenv("GROQ_API_KEY")

    print(f"✓ EMAIL_USER: {email_user if email_user else '❌ NOT SET'}")
    print(f"✓ EMAIL_PASS: {'✓ SET' if email_pass else '❌ NOT SET'}")
    print(f"✓ GROQ_API_KEY: {'✓ SET' if groq_api else '❌ NOT SET'}")

    if not email_user or not email_pass:
        print("\n⚠️  WARNING: Email credentials not configured!")
        print("   Email sending will fail until you set EMAIL_USER and EMAIL_PASS in .env")
    print("")


@app.post("/email/draft")
def draft_email(req: DraftRequest):
    try:
        result = email_agent.invoke({
            "user_input": req.text,
            "email_to": req.to,
            "approved": False
        })
        return result
    except Exception as e:
        error_message = str(e)
        print(f"Error in draft_email: {error_message}")
        return {
            "status": "error",
            "message": error_message
        }


@app.post("/email/approve")
def approve_email(req: ApproveRequest):
    try:
        result = email_agent.invoke({
            "user_input": req.user_input,
            "email_to": req.email_to,
            "subject": req.subject,
            "body": req.body,
            "approved": req.approved
        })
        return {
            "status": "success",
            "message": "Email sent successfully" if req.approved else "Draft saved",
            "result": result
        }
    except Exception as e:
        error_message = str(e)
        print(f"Error in approve_email: {error_message}")
        return {
            "status": "error",
            "message": error_message,
            "details": "Check server logs for more information"
        }
