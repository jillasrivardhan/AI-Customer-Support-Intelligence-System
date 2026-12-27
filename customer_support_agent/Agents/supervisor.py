
import asyncio

from agents import Agent, Runner
from pydantic import BaseModel, Field
from agents.extensions.handoff_prompt import RECOMMENDED_PROMPT_PREFIX
from refund_agent import refund_agent
from general_support import general_agent
from technical_support import technical_agent
from billing_agent import billing_agent
from typing import Optional
from customer_support_agent.Tools.tools import update_routing_state
from customer_support_agent.Guardrails.input import supervisor_input_guardrail

class Structure(BaseModel):
    complaint: str = Field(description="The customer's original complaint.")
    final_response: str = Field(description="The response provided to the customer.")
    state: str = Field(description="resolved, pending, or escalated.")
    agent_assigned: str = Field(description="Name of the specialist agent.")
    category: str = Field(description="Billing, Technical Support, General Inquiry, or Refund & Returns.")

class SupportState(BaseModel):
    complaint: str
    category: Optional[str] = None
    agent_assigned: Optional[str] = None
    final_response: Optional[str] = None
    status: str = "pending"

supervisor_agent = Agent(
    name="Supervisor Agent",

    instructions=f"""
    {RECOMMENDED_PROMPT_PREFIX}

    You are the Supervisor Agent of a customer support system.

    Analyze every customer complaint and identify its category.

    Select the most appropriate specialist agent.

    Available agents:
    1. Billing Agent
    2. Technical Support Agent
    3. General Inquiry Agent
    4. Refund & Returns Agent

    You must hand off the conversation to the appropriate specialist.

    Do not attempt to solve specialist queries yourself.
    """,
    tools = [update_routing_state],
    input_guardrails=[supervisor_input_guardrail],
    output_type=Structure,

    handoffs=[
        billing_agent,
        technical_agent,
        general_agent,
        refund_agent
    ]
)


async def main(query: str):

    state = SupportState(
        complaint=query
    )

    result = await Runner.run(
        supervisor_agent,
        state.complaint,
        context=state
    )

    print("\nFINAL AGENT OUTPUT:")
    print(result.final_output)

    print("\nUPDATED SHARED STATE:")
    print(state.model_dump_json(indent=4))

if __name__ == "__main__":
    asyncio.run(main("I was charged twice for my subscription and I need a refund."))
