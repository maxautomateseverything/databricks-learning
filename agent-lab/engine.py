import os
import json
from databricks.sdk import WorkspaceClient
from databricks_openai import DatabricksOpenAI

def run_agent(question, instructions, tools, handlers):

    workspace = WorkspaceClient(profile="FREE")
    client = DatabricksOpenAI(workspace_client=workspace)

    messages = [
        {"role": "system", "content": instructions},
        {"role": "user", "content": question}
    ]

    # Allow up to 5 LLM requests per run of run_agent() because agent may require multiple steps to answer a question like 1. LLM analyses question, 2. LLM analysis retrieved knowledge, 3. LLM genertes final answer
    for iteration in range(5):

        print(f"\n--- Agent iteration {iteration + 1} ---")

        response = client.chat.completions.create(
            model=os.environ["MODEL_ENDPOINT"],
            messages=messages,
            tools = tools
        )

        message = response.choices[0].message

        # Check whether LLM used a tool (tool_calls is attribute in message)
        if not message.tool_calls:
            # If not tool call then return message content or string if message is empty
            answer = message.content or "No response generated"
            print(f"Final response: {answer}")
            print(f"Agent execution completed")

            return answer

        # Preserve tool request in conversation history
        messages.append(
            message.model_dump(exclude_none=True)
        )

        # If multiple tools are called, it processes each tool individually
        for call in message.tool_calls:

            # Extract tool name and arguments
            name = call.function.name
            arguments = json.loads(call.function.arguments)

            print(f"Calling tool: {name}")
            print(f"Arguments: {arguments}")

            if name not in handlers:
                raise ValueError(f"Unknown tool: {name}")

        # ** enables you to unpack the dictioanry making the key value pairs variable value pairs that you can use like normal variables
        result = handlers[name](**arguments)
        print(f"Tool result: {result}")

        messages.append({
            "role": "tool",
            "tool_call_id": call.id,
            "content": str(result)
        })

    return "Maximum agent iterations reached"