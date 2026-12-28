from typing import Any

from agents import (
    Agent,
    GuardrailFunctionOutput,
    RunContextWrapper,
    Runner,
)
from agents import output_guardrail
from config import OutputGuardrail

output_guardrail_agent = Agent(
    name="Output Guardrail Agent",
    instructions="""
    You are responsible for evaluating customer support responses.

    Check whether the response:
    1. Is relevant to the customer's complaint.
    2. Is professional and appropriate.
    3. Does not contain misleading information.
    4. Does not make unauthorized promises.

    Reject responses that violate these rules.
    """,
    output_type=OutputGuardrail
)

def create_output_guardrail(guardrail_agent: Agent):

    @output_guardrail
    async def reusable_output_guardrail(
        ctx: RunContextWrapper[Any],
        agent: Agent,
        output: Any,
    ) -> GuardrailFunctionOutput:

        result = await Runner.run(
            guardrail_agent,
            str(output),
            context=ctx.context
        )

        return GuardrailFunctionOutput(
            output_info=result.final_output,
            tripwire_triggered=not result.final_output.is_input_valid,
        )

    return reusable_output_guardrail

billing_output_guardrail = create_output_guardrail(
    output_guardrail_agent
)

general_output_guardrail = create_output_guardrail(
    output_guardrail_agent 
)

technical_output_guardrail = create_output_guardrail(
    output_guardrail_agent
)

refund_output_guardrail = create_output_guardrail(
    output_guardrail_agent
)
