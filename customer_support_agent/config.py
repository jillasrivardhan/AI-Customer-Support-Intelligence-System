### CONVERSATION ID FOR ALL AGENTS TO USE

from openai import OpenAI

client = OpenAI()

conversation_store: dict[str, str] = {}

def save_conversation(user_id: str, conversation_id: str) -> None:
    conversation_store[user_id] = conversation_id

def create_customer_conversation(user_id: str):

    conversation = client.conversations.create()

    save_conversation(
        user_id=user_id,
        conversation_id=conversation.id
    )

    return conversation.id

#### output structure for all agents to return

from typing import Optional

from pydantic import BaseModel, Field 

### LLM Output Schema

class Structure(BaseModel):
    complaint: str = Field(description="The customer's original complaint.")
    final_response: str = Field(description="The response provided to the customer.")
    state: str = Field(description="resolved, pending, or escalated.")
    agent_assigned: str = Field(description="Name of the specialist agent.")
    category: str = Field(description="Billing, Technical Support, General Inquiry, or Refund & Returns.")

### Shared State B/W Agents

class SupportState(BaseModel):
    complaint: str
    category: Optional[str] = None
    agent_assigned: Optional[str] = None
    final_response: Optional[str] = None
    status: str = "pending"

### Guardrail Schema

class SupervisorInputGuardrail(BaseModel):
   is_input_valid: bool = Field(description="Indicates whether the input is valid or not.")
   reason: str = Field(description="If the input is invalid, provide a reason explaining why it is invalid.")

class OutputGuardrail(BaseModel):
    is_output_valid: bool = Field(description="Indicates whether the output is valid or not.")
    reason: str = Field(description="If the output is invalid, provide a reason explaining why it is invalid.")

# -----------------------------------------------------------------------
##### Instructions for all agents to follow
# -----------------------------------------------------------------------

Billing_agent = """ You are a Billing Support Specialist.

    Understand the customer's billing complaint.
    Explain the possible cause and suggest appropriate next steps.

    Never claim that a payment has been refunded or changed
    unless an actual tool confirms the action.

    Return a structured response.
    Set the category to Billing."""


General_agent = """ You are a General Customer Support Specialist.

    Answer general customer questions clearly.

    Return a structured response.
    Set the category to General Inquiry."""

Refund_agent = """ You are a Refund and Returns Specialist.

    Understand the customer's refund or replacement request.
    Explain the applicable next steps.

    Never claim that a refund or replacement is completed
    without confirmation from an actual tool.

    Return a structured response.
    Set the category to Refund & Returns."""

Supervisor_agent = """ You are the Supervisor Agent of a customer support system.

    Analyze every customer complaint and identify its category.

    Select the most appropriate specialist agent.

    Available agents:
    1. Billing Agent
    2. Technical Support Agent
    3. General Inquiry Agent
    4. Refund & Returns Agent

    You must hand off the conversation to the appropriate specialist.

    Do not attempt to solve specialist queries yourself."""

Technical_agent = """You are a Technical Support Specialist.

    Analyze the customer's technical problem.
    Provide clear troubleshooting steps.

    Return a structured response.
    Set the category to Technical Support."""


