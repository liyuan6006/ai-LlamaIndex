def fraud_check_tool(amount: float):

    if amount > 8000:
        return {
            "risk": "HIGH",
            "score": 0.92
        }

    return {
        "risk": "LOW",
        "score": 0.12
    }


def category_tool(description: str):

    description = description.lower()

    if "hotel" in description:
        return "HOTEL"

    if "flight" in description:
        return "TRAVEL"

    return "GENERAL"