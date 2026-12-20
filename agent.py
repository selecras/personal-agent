from openai.types.responses import ResponseInputParam
from tools import *
from openai_client import OpenAIClient


async def run_agent(
        client: OpenAIClient,
        messages: ResponseInputParam,
        max_steps: int = 5
) -> str:

    for _ in range(max_steps):
        response = await client.create_response(
            messages=messages,
            tools=TOOLS
        )

        if response.status != "completed":
            raise RuntimeError(
                f"Response status: {response.status}"
            )

        messages.extend(response.output)

        tool_calls = [
            item for item in response.output
            if item.type == "function_call"
        ]

        if not tool_calls:
            return response.output_text

        for tool_call in tool_calls:
            result = await execute_tool(
                name=tool_call.name,
                arguments=tool_call.arguments
            )

            messages.append({
                "type": "function_call_output",
                "call_id": tool_call.call_id,
                "output": result
            })


    raise RuntimeError("Maximum agent steps exceeded")