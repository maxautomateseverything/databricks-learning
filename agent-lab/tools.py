from knowledge import KNOWLEDGE

def create_tool(name, description, properties, required):
    return {
        "type": "function",
        "function": {
            "name": name,
            "description": description,
            "parameters": {
                "type": "object",
                "properties": properties,
                "required": required,
                "additionalProperties": False
            }
        }
    }

## Models do not know automatically how to use your python functions so the schema describes it: name, desc, prop, req.

LOOKUP_TOOL = create_tool(
    name="lookup_knowledge",
    description="Retrieve company IT or policy information.",
    properties={
        "topic": {
            "type": "string",
            "enum": list(KNOWLEDGE.keys())
        }
    },
    required=["topic"]
)