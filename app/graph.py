from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode

from app.nodes import AgentState, chatbot_node


def build_graph(llm_with_tools, tools):

    graph_builder = StateGraph(AgentState)

    # -----------------------------
    # CHATBOT NODE
    # -----------------------------

    async def chatbot(state):
        return await chatbot_node(
            state,
            llm_with_tools
        )

    graph_builder.add_node(
        "chatbot",
        chatbot
    )

    # -----------------------------
    # TOOL NODE
    # -----------------------------

    tool_node = ToolNode(tools)

    graph_builder.add_node(
        "tools",
        tool_node
    )

    # -----------------------------
    # ROUTING LOGIC
    # -----------------------------

    def route_tools(state):

        messages = state["messages"]

        last_message = messages[-1]

        # If tool calls exist
        if hasattr(last_message, "tool_calls") and last_message.tool_calls:
            return "tools"

        return END

    # -----------------------------
    # GRAPH FLOW
    # -----------------------------

    graph_builder.add_edge(
        START,
        "chatbot"
    )

    graph_builder.add_conditional_edges(
        "chatbot",
        route_tools
    )

    graph_builder.add_edge(
        "tools",
        "chatbot"
    )

    # -----------------------------
    # COMPILE
    # -----------------------------

    graph = graph_builder.compile()

    return graph