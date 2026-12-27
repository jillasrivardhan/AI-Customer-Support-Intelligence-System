
from agents import Agent
from Supervisor import Structure
from customer_support_agent.Tools.tools import update_resolution_state
from customer_support_agent.Guardrails.input import technical_input_guardrail
from config import Technical_agent

technical_agent = Agent(
    name="Technical Support Agent",
    handoff_description="Handles technical problems, troubleshooting and product malfunctions.",
    instructions=f"{Technical_agent}",
    output_type=Structure,
    tools = [update_resolution_state],
    input_guardrails=[technical_input_guardrail]
)