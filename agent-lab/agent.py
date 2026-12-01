from engine import run_agent
from knowledge import lookup_knowledge
from tools import LOOKUP_TOOL

def support_agent(question):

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
        tools=[LOOKUP_TOOL],
        handlers={
            "lookup_knowledge": lookup_knowledge
        }
    )

if __name__ == "__main__":

    question = input("Enter your question: ")
    answer = support_agent(question)

    print("\nAgent response:")
    print(answer)

    