questions = [
    "Which service are you interested in?",
    "Have you had aesthetic treatments before?",
    "What day or time works best for you?"
]

lead_data = {
    "service_interest": "",
    "experience": "",
    "preferred_time": ""
}

def ask_lead_questions():
    # Prompt the user for the lead qualification questions
    print(f"\nAI: {questions[0]}")
    lead_data["service_interest"] = input("Customer: ")
    
    print(f"\nAI: {questions[1]}")
    lead_data["experience"] = input("Customer: ")
    
    print(f"\nAI: {questions[2]}")
    lead_data["preferred_time"] = input("Customer: ")
    
    return lead_data