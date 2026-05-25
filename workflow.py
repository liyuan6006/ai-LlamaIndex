from llama_index.core.agent.workflow import FunctionAgent

from llama_index.llms.openai import OpenAI

from tools import (
    fraud_check_tool,
    category_tool
)

llm = OpenAI(
    model="gpt-4.1-mini"
)

agent = FunctionAgent(
    tools=[
        fraud_check_tool,
        category_tool
    ],
    llm=llm,
    system_prompt="""
You are an enterprise expense AI agent.

Your job:
- categorize expenses
- check fraud risk
- evaluate company policy
- generate approval recommendations

Always explain reasoning clearly.
"""
)