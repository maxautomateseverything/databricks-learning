from engine import run_agent
from knowledge import TECHNICAL_KNOWLEDGE, POLICY_KNOWLEDGE
from tools import create_tool

def create_specialist(question, name, knowledge):

    lookup_tool = create_tool(
        name='lookup',
        description=f'Retrieve information available to {name}.',
        properties={
            'topic': {
            'type': 'string',
            # Show which topics are available
            'enum': list(knowledge.keys())
            }
        },
    # What the LLM must give back
    required=['topic']
    )

    def lookup(topic):
        return knowledge.get(
            topic, 
            "No information available"
        )

    return run_agent(
        question=question,
        instructions=(
            "You are a company support agent.\n"
            "You must use the knowledge lookup tool before answering.\n"
            "Treat tool results as your only authorised source of information.\n"
            "Do not supplement tool results with your own general knowledge.\n"
            "Do not introduce additional troubleshooting steps.\n"
            "You may rephrase the retrieved information for clarity, "
            "but must not introduce new facts or recommendations.\n"
            "If the retrieved information is insufficient, explicitly "
            "state that the knowledge base does not contain further guidance."
        ),
        tools=[lookup_tool],
        handlers={'lookup': lookup}
    )

def technical_agent(question):

    return create_specialist(
        question,
        "Technical Support Agent",
        TECHNICAL_KNOWLEDGE
    )

def policy_agent(question):

    return create_specialist(
        question,
        "Company Policy Agent",
        POLICY_KNOWLEDGE
    )