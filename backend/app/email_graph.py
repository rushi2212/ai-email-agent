from langgraph.graph import StateGraph, START, END
from langchain_groq import ChatGroq
from app.state import EmailState
from app.email_tool import send_email

llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0)

def draft_email(state: EmailState):
    prompt = f"""
Write a professional email for the following request.

Request: {state['user_input']}

You MUST format your response EXACTLY as follows:
Subject: [write subject here]
Body: [write email body here]

Do not include any other text or formatting.
"""
    res = llm.invoke(prompt).content
    
    # More robust parsing
    try:
        if "Body:" in res:
            parts = res.split("Body:", 1)
            subject = parts[0].replace("Subject:", "").strip()
            body = parts[1].strip()
        else:
            # Fallback if format is unexpected
            subject = "Email Request"
            body = res.strip()
    except Exception as e:
        subject = "Email Request"
        body = res.strip()

    return {"subject": subject, "body": body, "approved": False}

def send_email_node(state: EmailState):
    send_email(state["email_to"], state["subject"], state["body"])
    return state

def router(state: EmailState):
    # If approved is True and we have subject/body, send the email
    if state.get("approved") and state.get("subject") and state.get("body"):
        return "send"
    # If we don't have subject/body yet, draft the email
    elif not state.get("subject") or not state.get("body"):
        return "draft"
    else:
        return END

graph = StateGraph(EmailState)
graph.add_node("draft", draft_email)
graph.add_node("send", send_email_node)

graph.add_conditional_edges(START, router, {"draft": "draft", "send": "send", END: END})
graph.add_edge("draft", END)
graph.add_edge("send", END)

email_agent = graph.compile()
