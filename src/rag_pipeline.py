import os
import chromadb

from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer


class LocalRAGPipeline:

    def __init__(self):

        self.embedding_model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

        self.chroma_client = chromadb.PersistentClient(
            path="./chroma_db"
        )

        self.collection = self.chroma_client.get_or_create_collection(
            name="support_kb"
        )

    def ingest_documents(self):

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=400,
            chunk_overlap=40
        )

        data_folder = "data"

        for filename in os.listdir(data_folder):

            filepath = os.path.join(data_folder, filename)

            with open(filepath, "r", encoding="utf-8") as f:
                text = f.read()

            chunks = splitter.split_text(text)

            for idx, chunk in enumerate(chunks):

                embedding = self.embedding_model.encode(
                    chunk
                ).tolist()

                self.collection.add(
                    ids=[f"{filename}_{idx}"],
                    documents=[chunk],
                    embeddings=[embedding],
                    metadatas=[{
                        "source": filename
                    }]
                )

        print("Knowledge Base Indexed Successfully")

    def retrieve(self, query, top_k=3):

        query_embedding = self.embedding_model.encode(
            query
        ).tolist()

        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k
        )

        return results