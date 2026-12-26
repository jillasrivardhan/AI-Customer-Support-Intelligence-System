
from agents import Agent
from supervisor import Structure

technical_agent = Agent(
    name="Technical Support Agent",
    handoff_description="Handles technical problems, troubleshooting and product malfunctions.",
    instructions="""
    You are a Technical Support Specialist.

    Analyze the customer's technical problem.
    Provide clear troubleshooting steps.

    Return a structured response.
    Set the category to Technical Support.
    """,
    output_type=Structure
)