import re
import random

# Sample legal citation database (replace with a real database in a real application)
legal_citations = {
    "case_law": [
        {
            "citation": "Miranda v. Arizona, 384 U.S. 436 (1966)",
            "summary": "Established that criminal suspects must be advised of their constitutional rights before interrogation."
        },
        {
            "citation": "Roe v. Wade, 410 U.S. 113 (1973)",
            "summary": "Established a woman's right to an abortion under certain circumstances."
        },
        {
            "citation": "Brown v. Board of Education, 347 U.S. 483 (1954)",
            "summary": "Declared state laws establishing separate public schools for black and white students unconstitutional."
        }
    ],
    "statutes": [
        {
            "citation": "18 U.S. Code § 242",
            "summary": "Deprivation of rights under color of law."
        },
        {
            "citation": "42 U.S. Code § 1983",
            "summary": "Civil action for deprivation of rights."
        }
    ],
    "regulations": [
        {
            "citation": "29 CFR 1910.1200",
            "summary": "Hazard Communication standard (OSHA)."
        }
    ]
}

def find_citation(query):
    """
    Finds relevant legal citations based on a user query.
    """
    query = query.lower()
    results = []

    for category, citations in legal_citations.items():
        for citation_data in citations:
            if query in citation_data["citation"].lower() or query in citation_data["summary"].lower():
                results.append(citation_data)

    return results

def generate_response(query):
    """
    Generates a response to a user query.
    """
    citations = find_citation(query)

    if citations:
        response = "Here are some relevant legal citations:\n"
        for citation_data in citations:
            response += f"- {citation_data['citation']}: {citation_data['summary']}\n"
        return response
    else:
        return "I'm sorry, I couldn't find any relevant legal citations for your query."

def lawbot(query):
    """
    Main function to simulate the LawBot chatbot.
    """
    return generate_response(query)

# Example usage (no user input)
example_query = "abortion rights"
response = lawbot(example_query)
print(response)

example_query = "18 U.S. Code"
response = lawbot(example_query)
print(response)

example_query = "unconstitutional"
response = lawbot(example_query)
print(response)

example_query = "hazard communication"
response = lawbot(example_query)
print(response)

example_query = "irrelevant query"
response = lawbot(example_query)
print(response)