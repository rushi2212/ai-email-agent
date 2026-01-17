from typing import TypedDict

class EmailState(TypedDict):
    user_input: str
    email_to: str
    subject: str
    body: str
    approved: bool
