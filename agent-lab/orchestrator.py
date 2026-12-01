from engine import run_agent
from tools import create_tool
from specialist import technical_agent, policy_agent

ORCHESTRATOR_TOOLS = [
    create_tool(
        name="technical_agent",
        description=(
            "Handles VPN, passwords, laptops and technical support questions. "
        ),
        properties={
            "question": {"type": "string"}
        },
        required=["question"]
   ),
   create_tool(
       name="policy_agent",
       description=(
           "Handles annual leave, expenses and company policy questions."
        ),
        properties={
               "question": {"type": "string"}
        },
        required=["question"]
   ),
]

def orchestrator(question):

    return run_agent(
        question=question,
        instructions=(
            "You are an orchestrator coordinating specialist agents.\n"
            "Delegate technical questions to technical_agent.\n"
            "Delegate policy questions to policy_agent.\n"
            "Consult both agents if the question covers both domains.\n"
            "Combine their responses into a single clear answer.\n"
            "Do not invent information."
        ),
        tools=ORCHESTRATOR_TOOLS,
        handlers={
            "technical_agent": technical_agent,
            "policy_agent": policy_agent
        }
    )

if __name__ == "__main__":

    question = input("Enter your question: ")
    print(orchestrator(question))