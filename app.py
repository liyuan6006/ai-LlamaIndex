from fastapi import FastAPI

from workflow import agent

from policy_loader import query_engine

app = FastAPI()


@app.post("/submit-expense")
async def submit_expense(payload: dict):

    description = payload["description"]
    amount = payload["amount"]

    # STEP 1 — Retrieve policy
    policy_response = query_engine.query(
        f"""
        What company policies apply to:
        {description}
        amount {amount}
        """
    )

    # STEP 2 — Agent reasoning
    response = await agent.run(
        f"""
        Expense Description:
        {description}

        Amount:
        {amount}

        Relevant Context:
        {policy_response}

        Determine:
        - category
        - fraud risk
        - approval recommendation
        """
    )

 # STEP 3 — BUILD CITATIONS
    citations = []

    for source in policy_response.source_nodes:

        citations.append({
            "file_name": source.node.metadata.get(
                "file_name"
            ),

            "page": source.node.metadata.get(
                "page_label"
            ),

            "score": source.score,

            "text": source.node.text
        })

    # STEP 4 — FINAL API RESPONSE
    return {
        "result": str(response),

        "citations": citations
    }