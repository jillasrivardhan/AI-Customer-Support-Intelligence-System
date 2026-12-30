
from agents import Agent
from Supervisor import Structure
from customer_support_agent.Tools.tools import update_resolution_state
from customer_support_agent.Guardrails.input import billing_input_guardrail
from config import Billing_agent
from customer_support_agent.Guardrails.output import billing_output_guardrail

print("Billing Agent is being initialized...")

billing_agent = Agent(
    name="Billing Agent",
    handoff_description="Handles duplicate charges, payments, invoices and billing issues.",
    instructions=f"{Billing_agent}",
    output_type=Structure,
    input_guardrails=[billing_input_guardrail],
    output_guardrails=[billing_output_guardrail],
    tools = [update_resolution_state],
)