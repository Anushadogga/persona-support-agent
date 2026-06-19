from src.classifier import classify_persona
from src.rag_pipeline import LocalRAGPipeline
from src.generator import generate_response
from src.escalator import (
    should_escalate,
    generate_handoff
)


rag = LocalRAGPipeline()

print("Loading Knowledge Base...")

query = input("\nAsk a question: ")

persona_result = classify_persona(query)

persona = persona_result["persona"]

retrieval_result = rag.retrieve(query)

documents = retrieval_result["documents"][0]

sources = [
    item["source"]
    for item in retrieval_result["metadatas"][0]
]

print("\nDetected Persona:")
print(persona)

if should_escalate(query):

    print("\nESCALATION REQUIRED\n")

    print(
        generate_handoff(
            persona,
            query,
            sources
        )
    )

else:

    response = generate_response(
        persona,
        query,
        documents
    )

    print("\nResponse:")
    print(response)