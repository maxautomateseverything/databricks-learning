import os
from databricks.sdk import WorkspaceClient
from databricks_openai import DatabricksOpenAI

workspace = WorkspaceClient(profile="FREE")
client = DatabricksOpenAI(workspace_client=workspace)

response = client.chat.completions.create(
    model=os.environ["MODEL_ENDPOINT"],
    messages=[
        {
            "role":"user",
            "content":"Explain Unity Catalog in three sentences"
        }
    ]
)

print(response.choices[0].message.content)