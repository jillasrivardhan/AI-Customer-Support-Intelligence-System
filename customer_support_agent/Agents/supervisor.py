
import asyncio

from agents import Agent, Runner
from pydantic import BaseModel, Field
from agents.extensions.handoff_prompt import RECOMMENDED_PROMPT_PREFIX
from refund_agent import refund_agent
from general_support import general_agent
from technical_support import technical_agent
from billing_agent import billing_agent

class Structure(BaseModel):
    complaint: str = Field(
        description="The customer's original complaint."
    )
    final_response: str = Field(
        description="The response provided to the customer."
    )
    state: str = Field(
        description="resolved, pending, or escalated."
    )
    agent_assigned: str = Field(
        description="Name of the specialist agent."
    )
    category: str = Field(
        description="Billing, Technical Support, General Inquiry, or Refund & Returns."
    )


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

    handoffs=[
        billing_agent,
        technical_agent,
        general_agent,
        refund_agent
    ]
)


# 4. Run the application

async def run_supervisor_agent(query: str):

    result = await Runner.run(
        supervisor_agent,
        query
    )

    return result.final_output


async def main():

    query = """
    I was charged twice for my subscription this month.
    Can you help me resolve this issue?
    """

    response = await run_supervisor_agent(query)

    print(response.model_dump_json(indent=4))


if __name__ == "__main__":
    asyncio.run(main())
