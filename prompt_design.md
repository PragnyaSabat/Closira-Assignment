# Prompt Design

## System Prompt Design

The system prompt defines the AI assistant as a customer support agent for Bloom Aesthetics Clinic. The prompt instructs the model to:
- Answer only from SOP data
- Avoid hallucinating information
- Escalate uncertain queries
- Maintain a professional tone

## Hallucination Prevention

The workflow prevents hallucinations by:
- Injecting structured SOP data into prompts
- Using explicit instructions to avoid guessing
- Returning escalation responses for unavailable information
- Keeping temperature low and responses grounded

## Confidence-Based Escalation

Escalation is triggered when:
- The user expresses frustration
- Medical questions appear
- Pricing negotiations occur
- The AI lacks SOP information

Keyword-based escalation detection is implemented for reliability.

## Tone and Persona

The AI uses:
- Warm tone
- Professional SMB communication style
- Concise and polite responses
- Customer-friendly language