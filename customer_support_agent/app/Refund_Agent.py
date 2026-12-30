


from agents import Agent
from Supervisor import Structure
from customer_support_agent.Tools.tools import update_resolution_state
from customer_support_agent.Guardrails.input import refund_input_guardrail
from config import Refund_agent
from customer_support_agent.Guardrails.output import refund_output_guardrail


print("Refund & Returns Agent is being initialized...")

refund_agent = Agent(
    name="Refund & Returns Agent",
    handoff_description="Handles refund requests, returns and replacement inquiries.",
    instructions=f"{Refund_agent}",
    output_type=Structure,
    input_guardrails=[refund_input_guardrail],
    output_guardrails=[refund_output_guardrail],
    tools = [update_resolution_state]
)