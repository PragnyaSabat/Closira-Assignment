import json
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# pyrefly: ignore [missing-import]
from workflow.faq_handler import answer_question
# pyrefly: ignore [missing-import]
from workflow.escalation import detect_escalation
# pyrefly: ignore [missing-import]
from workflow.lead_qualification import ask_lead_questions
# pyrefly: ignore [missing-import]
from workflow.summary import generate_summary

# Load SOP
with open("data/sop.json", "r") as file:
    sop_data = json.load(file)

# Load system prompt
with open("prompts/system_prompt.txt", "r") as file:
    system_prompt = file.read()

print("=== Closira AI Support Assistant ===")

conversation_history = []

escalate = False
reason = None

while True:

    user_message = input("\nCustomer: ")

    # Exit Conversation
    if user_message.lower() == "exit":
        print("\nEnding customer conversation...")
        break

    conversation_history.append(f"Customer: {user_message}")

    # Escalation Check
    escalate, reason = detect_escalation(user_message)

    if escalate:
        print("\nAI: I’m escalating this conversation to a human agent.")
        print(f"Reason: {reason}")

        conversation_history.append(
            f"Escalated: {reason}"
        )

        break

    # FAQ Response
    response = answer_question(
        user_message,
        sop_data,
        system_prompt
    )

    print(f"\nAI: {response}")

    conversation_history.append(f"AI: {response}")

lead_data = {}

if conversation_history:

    print("\n=== Lead Qualification ===")

    lead_data = ask_lead_questions()

# Summary
summary = generate_summary(
    "\n".join(conversation_history),
    lead_data,
    reason if escalate else None
)

print("\n=== Conversation Summary ===")
print(summary)