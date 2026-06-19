def generate_response(persona, user_query, retrieved_docs):

    context = "\n".join(retrieved_docs)

    if persona == "Technical Expert":

        return f"""
Technical Analysis

Based on retrieved documentation:

{context}

Suggested Troubleshooting:

1. Verify configuration settings.
2. Check authentication details.
3. Review logs for errors.
4. Retry operation after correction.

"""

    elif persona == "Frustrated User":

        return f"""
I understand how frustrating this situation is.

Based on our support documentation:

{context}

Please try these steps:

• Follow the instructions above.
• Verify each step carefully.
• Contact support if the issue persists.

"""

    else:

        return f"""
Business Summary

Relevant Information:

{context}

Impact:
Issue may affect operations until resolved.

Recommendation:
Follow documented resolution steps and monitor service status.

"""