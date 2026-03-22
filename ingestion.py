import asyncio
import os
import ssl
from typing import Any, Dict, List
import certifi
from dotenv import load_dotenv
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings
from langchain_pinecone import PineconeVectorStore
from langchain_tavily import TavilyCrawl, TavilyExtract, TavilyMap
from logger import Logger

load_dotenv()

embeddings = OpenAIEmbeddings(model="text-embedding-3-large", dimensions=1024, show_progress_bar=False, chunk_size=50, retry_min_seconds=10)


vectorstore = PineconeVectorStore(index_name="test", embedding=embeddings)

tavily_extract = TavilyExtract()
tavily_map = TavilyMap(max_depth=5, max_breadth=20, max_pages=1000)
tavily_crawl = TavilyCrawl()
logger = Logger()



async def index_documents(documents: List[Document], batch_size: int):
    """
    Indexes documents in batches to the vector store.
    """
    logger.log_header("Prepare Documents for Indexing...")

    batches = [
        documents[i : i + batch_size] for i in range(0, len(documents), batch_size)
    ]

    logger.log_info(f"Indexing {len(documents)} documents in {len(batches)} batches...")

    async def add_batch(batch: List[Document], batch_num: int) -> bool:
        """
        Adds a batch of documents to the vector store.
        """
        try:
            await vectorstore.aadd_documents(batch)
            logger.log_success(f"Indexed batch {batch_num} of {len(batch)} documents.")
        except Exception as e:
            logger.log_error(f"Error indexing batch: {e}")
            return False
        return True

    tasks = [add_batch(batch, i + 1) for i, batch in enumerate(batches)]

    # Concurrency
    results = await asyncio.gather(*tasks)

    successful_batches = sum(1 for result in results if result is True)
    if successful_batches == len(batches):
        logger.log_success(f"Successfully indexed all {len(documents)} documents.")
    else:
        logger.log_warning(f"Indexed {successful_batches} out of {len(batches)} batches successfully.")


    

async def main():
    """
    Runs the ingestion process, which includes crawling a website, extracting content, and storing it in a vector store.
    """
    logger.log_header("Starting Ingestion Process")

    logger.log_info("Crawling website...")

    res = tavily_crawl.invoke({
        "url": "https://python.langchain.com/",
        "max_depth": 1,
        "extract_depth": "advanced",
        "instructions": "content on ai agents"
    })

    all_docs = [Document(page_content=result['raw_content'], metadata={"source": result["url"]}) for result in res['results']]

    logger.log_success(f"Crawled {len(all_docs)} documents.")

    logger.log_header("Chunking Documents...")

    text_splitter = RecursiveCharacterTextSplitter(chunk_size=4000, chunk_overlap=200)
    chunked_docs = text_splitter.split_documents(all_docs)

    logger.log_success(f"Chunked {len(chunked_docs)} documents.")

    # Index documents in batches
    await index_documents(chunked_docs, batch_size=500)

    logger.log_success("Ingestion process completed successfully.")

if __name__ == "__main__":
    asyncio.run(main())