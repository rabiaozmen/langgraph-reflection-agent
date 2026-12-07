
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field


# LLM
llm = ChatOllama(
    model="qwen3:1.7b",
    temperature=0
)


# Reflection output schema
class Reflection(BaseModel):
    critique: str = Field(
        description="The critique and feedback for the response."
    )

    is_satisfactory: bool = Field(
        description="Whether the response satisfies the user's request."
    )


# 1. Generator Chain
generation_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are an assistant tasked with writing a response "
        "to the user's request. Provide a clear, informative, "
        "and well-structured response."
    ),
    ("human", "{input}")
])

generate_chain = generation_prompt | llm


# 2. Reflector Chain
reflection_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a teacher evaluating a student's response. "
        "Analyze the response according to the user's original request. "
        "Identify missing information, inaccuracies, and areas for improvement. "
        "Determine whether the response is satisfactory."
    ),
    (
        "human",
        "Original request:\n{input}\n\n"
        "Current response:\n{draft}"
    )
])

reflect_chain = reflection_prompt | llm.with_structured_output(Reflection)


# 3. Revisor Chain
revision_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a response editor. Improve the response "
        "based on the feedback provided. Address all identified "
        "issues while preserving accurate information."
    ),
    (
        "human",
        "Original request:\n{input}\n\n"
        "Current response:\n{draft}\n\n"
        "Feedback:\n{critique}"
    )
])

revise_chain = revision_prompt | llm
