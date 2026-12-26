

from agents import function_tool, RunContextWrapper
from customer_support_agent.Agents.supervisor import SupportState

@function_tool
def update_routing_state(
    ctx: RunContextWrapper[SupportState],
    category: str,
    agent_assigned: str
) -> str:

    ctx.context.category = category
    ctx.context.agent_assigned = agent_assigned
    ctx.context.status = "processing"

    return "Support state updated successfully."


@function_tool
def update_resolution_state(
    ctx: RunContextWrapper[SupportState],
    final_response: str,
    status: str
) -> str:

    ctx.context.final_response = final_response
    ctx.context.status = status

    return "Resolution state updated successfully."