

from agents import Agent
from Supervisor import Structure
from customer_support_agent.Tools.tools import update_resolution_state
from customer_support_agent.Guardrails.input import general_input_guardrail
from config import General_agent
from customer_support_agent.Guardrails.output import general_output_guardrail

print("General Inquiry Agent is being initialized...")

general_agent = Agent(
    name="General Inquiry Agent",
    handoff_description="Handles general questions and information requests.",
    instructions=f"{General_agent}",
    output_type=Structure,
    input_guardrails=[general_input_guardrail],
    output_guardrails=[general_output_guardrail],
    tools = [update_resolution_state]
)
