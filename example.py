import os
import asyncio

from dragai.agent.crawler import WebCrawler
from dragai.agent.chat.llm import LLMManager
from dragai.agent.chat.storage import StoreManager
from dragai.agent.chat.index import IndexManager
from dragai.agent.chat.parsing import Document
from dragai.agent.chat import RAGAgent


def main():
    os.makedirs("data", exist_ok=True)
    os.makedirs("storage/chroma", exist_ok=True)

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is not set. Export it before running.")

    url = "https://www.zippidelivery.com/"
    filename = "seed"

    # Crawl a single page into data/seed.md
    asyncio.run(
        WebCrawler().get_page_data(
            url=url,
            folder="data",
            filename=filename,
            append=False,
        )
    )

    # Configure storage (Chroma DB)
    namespace = "my_space"
    chroma_path = "./storage/chroma"
    storage = StoreManager.get_or_create(
        store_type="chromadb",
        namespace=namespace,
        uri=chroma_path,
    )

    # Language model (OpenAI)
    llm = LLMManager.create(
        model_type="openai",
        model="gpt-4o-mini",
        api_key=api_key,
        embedding_model="thenlper/gte-base",
    )

    # Documents and index
    document = Document(input_files="data", llm=llm, add_metadata=False)
    index = IndexManager.create(
        store_type="chromadb",
        storage=storage,
        namespace=namespace,
        document=document,
    )

    agent = RAGAgent(llm=llm, storage=storage, index=index, document=document)

    # Build index on first run
    agent.create_index()

    # Ask a question
    answer = agent.run("What is this website about?")
    print(answer)


if __name__ == "__main__":
    main()


