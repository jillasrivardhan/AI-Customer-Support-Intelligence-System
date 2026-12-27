
from typing import Any

from pydantic import BaseModel,Field
from agents import (
    Agent,
    GuardrailFunctionOutput,
    InputGuardrailTripwireTriggered,
    RunContextWrapper,
    Runner,
    TResponseInputItem,
)
from agents.decorators import input_guardrail


## supervisor input guardrail

class SupervisorInputGuardrail(BaseModel):
   is_input_valid: bool = Field(
        description="Indicates whether the input is valid or not.")
   reason: str = Field(
        description="If the input is invalid, provide a reason explaining why it is invalid.")

supervisor_guardrail_agent = Agent(
    name="Supervisor Guardrail",
    instructions="Validate customer-support-related requests.",
    output_type=SupervisorInputGuardrail
)

billing_guardrail_agent = Agent(
    name="Billing Guardrail",
    instructions="Validate billing-related requests.",
    output_type=SupervisorInputGuardrail
)

technical_guardrail_agent = Agent(
    name="Technical Guardrail",
    instructions="Validate technical-support-related requests.",
    output_type=SupervisorInputGuardrail
)

refund_guardrail_agent = Agent(
    name="Refund Guardrail",
    instructions="Validate refund and return-related requests.",
    output_type=SupervisorInputGuardrail
)

general_guardrail_agent = Agent(
    name="General Guardrail",
    instructions="Validate general-support-related requests.",
    output_type=SupervisorInputGuardrail
)

def create_input_guardrail(guardrail_agent: Agent):

    @input_guardrail
    async def reusable_input_guardrail(
        ctx: RunContextWrapper[Any],
        agent: Agent,
        input: str | list[TResponseInputItem],
    ) -> GuardrailFunctionOutput:

        result = await Runner.run(
            guardrail_agent,
            input,
            context=ctx.context
        )

        return GuardrailFunctionOutput(
            output_info=result.final_output,
            tripwire_triggered=not result.final_output.is_input_valid,
        )

    return reusable_input_guardrail

supervisor_input_guardrail = create_input_guardrail(
    supervisor_guardrail_agent
)

billing_input_guardrail = create_input_guardrail(
    billing_guardrail_agent
)

technical_input_guardrail = create_input_guardrail(
    technical_guardrail_agent
)

refund_input_guardrail = create_input_guardrail(
    refund_guardrail_agent
)

general_input_guardrail = create_input_guardrail(
    general_guardrail_agent
)
