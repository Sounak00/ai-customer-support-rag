def build_prompt(context, question):
    return f"""
You are a customer support assistant.

Answer ONLY using the context below.
If the answer is not present, say:
"I am escalating this to a human agent."

Context:
{context}

User Question:
{question}
"""
