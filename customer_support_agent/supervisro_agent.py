

from agents import Agent
from agents.run import Runner
from pydantic import BaseModel, Field


class Structure(BaseModel):
    complaint: str = Field(..., description="The customer's complaint or issue.")
    final_response: str = Field(..., description="The final response provided to the customer after evaluation.")


supervisor_agent = Agent(
   name="Supervisor Agent",
   instructions="You are a supervisor agent that oversees the performance of other agents. Your role is to monitor their actions, provide feedback, and ensure they are aligned with the overall objectives. You should evaluate their responses, suggest improvements, and maintain a high standard of quality in their outputs.",
   output_type= Structure,
)

