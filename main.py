from dotenv import load_dotenv

load_dotenv()

from langgraph_reflection_agent.graph import build_graph


app = build_graph()

question = input("\nYour question: ")

result = app.invoke({
    "input": question,
    "draft": "",
    "critique": "",
    "revision_number": 0,
    "is_satisfactory": False
})

print("\n--- FINAL ANSWER ---")
print(result["draft"])
