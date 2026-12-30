
import asyncio

from agents import Agent, Runner, InputGuardrailTripwireTriggered
from agents.extensions.handoff_prompt import RECOMMENDED_PROMPT_PREFIX
from Refund_Agent import refund_agent
from General_Agent import general_agent
from Technical_Agent import technical_agent
from Bill_Agent import billing_agent

from customer_support_agent.Tools.tools import update_routing_state
from customer_support_agent.Guardrails.input import supervisor_input_guardrail
from config import Supervisor_agent,Structure,SupportState,create_customer_conversation
from openai.types.responses import ResponseTextDeltaEvent




supervisor_agent = Agent(
    name="Supervisor Agent",

    instructions=f"""{RECOMMENDED_PROMPT_PREFIX} {Supervisor_agent}""",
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


async def main(query: str, user_id: str):

    state = SupportState(
        complaint=query
    )
    conversation_id = create_customer_conversation(user_id=user_id)

    try:
        result = Runner.run_streamed(
            supervisor_agent,
            state.complaint,
            context=state,
            conversation_id=conversation_id
        )
        async for event in result.stream_events():
            if event.type == "raw_response_event" and isinstance(event.data, ResponseTextDeltaEvent):
                print(event.data.delta, end="", flush=True)


        print("\nFINAL AGENT OUTPUT:")
        print(result.final_output)

        print("\nUPDATED SHARED STATE:")
        print(state.model_dump_json(indent=4))

        print("\n COVERSATION IS TRANSFERRED TO AGENT: ", result.final_output.agent_name)

    except  InputGuardrailTripwireTriggered as IGT:
        print(f"Input guardrail triggered. The input was not valid for processing: {IGT.guardrail_result}")


if __name__ == "__main__":
    asyncio.run(main("I was charged twice for my subscription and I need a refund.", "customer_001"))
