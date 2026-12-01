TECHNICAL_KNOWLEDGE = {
    "vpn": "Restart the VPN client and check your network connection.",
    "password": "Reset your password using the self-service portal.",
    "laptop": "Contact IT support for hardware diagnostics."
}

POLICY_KNOWLEDGE = {
    "annual_leave": "Annual leave requires manager approval.",
    "expenses": "Submit expense claims within 30 days."
}

## The ** ensures no unhashable type errors occur when you merge two dictionaries that have the same key - in this situation the last key value pair take precendence.
KNOWLEDGE = {
    **TECHNICAL_KNOWLEDGE,
    **POLICY_KNOWLEDGE
}


def lookup_knowledge(topic):
    return KNOWLEDGE.get(
        topic.lower(),
        "No relevant information found."
    )