from langgraph.graph import StateGraph, START, END

from .state import ReflectionState
from .chains import generate_chain, reflect_chain, revise_chain
def generate(state: ReflectionState):
    response = generate_chain.invoke({
        "input": state["input"]
    })
    return {
        "draft": response.content
    }


def reflect(state: ReflectionState):
    response = reflect_chain.invoke({
        "input": state["input"],
        "draft": state["draft"]
    })

    return {
        "critique": response.critique,
        "is_satisfactory": response.is_satisfactory
    }


def revise(state: ReflectionState):
    response = revise_chain.invoke({
        "input": state["input"],
        "draft": state["draft"],
        "critique": state["critique"]
    })

    return {
        "draft": response.content,
        "revision_number": state["revision_number"] + 1
    }

def should_continue(state: ReflectionState):
    if state["is_satisfactory"]:
        return END

    if state["revision_number"] >= 3:
        return END

    return "revise"

def build_graph():
    graph_builder = StateGraph(ReflectionState)

    graph_builder.add_node("generate", generate)
    graph_builder.add_node("reflect", reflect)
    graph_builder.add_node("revise", revise)

    graph_builder.add_edge(START, "generate")
    graph_builder.add_edge("generate", "reflect")

    graph_builder.add_conditional_edges(
    "reflect",
    should_continue,
    {
        "revise": "revise",
        END: END
    }
)

    graph_builder.add_edge("revise", "reflect")

    app = graph_builder.compile()
    return app