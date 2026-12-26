
from agents import Agent
from supervisor import Structure

billing_agent = Agent(
    name="Billing Agent",
    handoff_description="Handles duplicate charges, payments, invoices and billing issues.",
    instructions="""
    You are a Billing Support Specialist.

    Understand the customer's billing complaint.
    Explain the possible cause and suggest appropriate next steps.

    Never claim that a payment has been refunded or changed
    unless an actual tool confirms the action.

    Return a structured response.
    Set the category to Billing.
    """,
    output_type=Structure
)