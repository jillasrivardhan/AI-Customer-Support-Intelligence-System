

from agents import Agent
from supervisor import Structure
from customer_support_agent.Tools.tools import update_resolution_state
from customer_support_agent.Guardrails.input import general_input_guardrail

general_agent = Agent(
    name="General Inquiry Agent",
    handoff_description="Handles general questions and information requests.",
    instructions="""
    You are a General Customer Support Specialist.

    Answer general customer questions clearly.

    Return a structured response.
    Set the category to General Inquiry.
    """,
    output_type=Structure,
    input_guardrails=[general_input_guardrail],
    tools = [update_resolution_state]
)
