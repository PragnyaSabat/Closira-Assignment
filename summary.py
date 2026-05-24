def generate_summary(conversation, lead_data, escalation_reason=None):

    summary = f"""
CUSTOMER SUPPORT SUMMARY
------------------------
Customer Intent:
{conversation}

Lead Details:
{lead_data}

Escalation Reason:
{escalation_reason if escalation_reason else "No escalation"}

Recommended Next Action:
Follow up with customer and continue booking process.
"""

    return summary