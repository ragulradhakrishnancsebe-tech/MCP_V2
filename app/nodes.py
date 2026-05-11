from typing import TypedDict, Annotated
from langgraph.graph.message import add_messages

from langchain_core.messages import HumanMessage


class AgentState(TypedDict):
    messages: Annotated[list, add_messages]


async def chatbot_node(state, llm_with_tools):

    response = await llm_with_tools.ainvoke(
        state["messages"]
    )

    return {
        "messages": [response]
    }