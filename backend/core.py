import os
from typing import Any, Dict
from dotenv import load_dotenv

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain.messages import ToolMessage
from langchain_community.tools import tool
from langchain_openai import OpenAIEmbeddings
from langchain_pinecone import PineconeVectorStore


load_dotenv()

embeddings = OpenAIEmbeddings(model="text-embedding-3-large", dimensions=1024, show_progress_bar=False, chunk_size=50, retry_min_seconds=10)

vectorstore = PineconeVectorStore(index_name="test", embedding=embeddings)

model = init_chat_model(model="gpt-5.2", model_provider="openai")

@tool(response_format="content_and_artifact")
def retrieve_context(query: str) -> str:
    """
    Retrieves relevant context from the vector store based on the query related to langchain.
    """
    results = vectorstore.as_retriever().invoke(query, k=4)
    serialized = "\n".join([result.page_content for result in results])

    return serialized, results


def run_llm(query: str) -> Dict[str, Any]:
    """
    Runs the RAG Pipeline to answer a query using the retrieved context.
    """

    system_prompt = (
        "You are a helpful assistant for answering questions about langchain. "
        "Use the retrieved context to answer the question. If you don't know the answer, say you don't know."
    )

    agent = create_agent(model, tools=[retrieve_context], system_prompt=system_prompt)

    messages = [{"role": "user", "content": query}]

    response = agent.invoke({"messages": messages})

    ans = response["messages"][-1].content

    return {
        "answer": ans
    }


if __name__ == "__main__":
    query = "What is langchain?"
    result = run_llm(query)
    print(result)
