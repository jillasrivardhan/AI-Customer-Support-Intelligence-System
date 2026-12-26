

from agents import Agent
from supervisor import Structure

general_agent = Agent(
    name="General Inquiry Agent",
    handoff_description="Handles general questions and information requests.",
    instructions="""
    You are a General Customer Support Specialist.

    Answer general customer questions clearly.

    Return a structured response.
    Set the category to General Inquiry.
    """,
    output_type=Structure
)
