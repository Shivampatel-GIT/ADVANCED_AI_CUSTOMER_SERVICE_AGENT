
from knowledge_base.rag_engine import rag_engine
from services.llm_service import generate_answer


def answer_policy_question(question):

    # Step 1: Retrieve relevant policy chunks

    results = rag_engine.retrieve(
        query=question,
        top_k=3,
        threshold=0.25
    )

    # Step 2: Handle missing information

    if not results:

        return {
            "success": False,
            "response": (
                "I couldn't find relevant information "
                "in our company policies. "
                "Please contact our support team."
            ),
            "sources": []
        }

    # Step 3: Prepare retrieved context

    context = "\n\n".join(
        result["content"]
        for result in results
    )

    # Step 4: Generate answer using Gemini

    try:

        answer = generate_answer(
            question,
            context
        )

        return {
            "success": True,
            "response": answer,
            "sources": list(dict.fromkeys(
                result["source"]
                for result in results
            ))
        }

    except Exception as error:

        print("LLM Error:", error)

        # Safe fallback: show retrieved information

        return {
            "success": True,
            "response": (
                "I found the following relevant "
                "company policy information:\n\n"
                + context
            ),
            "sources": list(dict.fromkeys(
                result["source"]
                for result in results
            )),
            "fallback": True
        }
