


from agents import Agent
from supervisor import Structure
from customer_support_agent.Tools.tools import update_resolution_state
from customer_support_agent.Guardrails.input import refund_input_guardrail

refund_agent = Agent(
    name="Refund & Returns Agent",
    handoff_description="Handles refund requests, returns and replacement inquiries.",
    instructions="""
    You are a Refund and Returns Specialist.

    Understand the customer's refund or replacement request.
    Explain the applicable next steps.

    Never claim that a refund or replacement is completed
    without confirmation from an actual tool.

    Return a structured response.
    Set the category to Refund & Returns.
    """,
    output_type=Structure,
    input_guardrails=[refund_input_guardrail],
    tools = [update_resolution_state]
)