from langgraph.graph import StateGraph, END

from state import AgentState

from nodes import read_document


builder = StateGraph(AgentState)


builder.add_node(
    "read_document",
    read_document
)


builder.set_entry_point(
    "read_document"
)


builder.add_edge(
    "read_document",
    END
)


graph = builder.compile()