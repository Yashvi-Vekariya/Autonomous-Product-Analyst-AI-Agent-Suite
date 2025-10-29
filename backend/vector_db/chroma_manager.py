import chromadb
from chromadb.config import Settings
import uuid
from datetime import datetime

class VectorDBManager:
    def __init__(self, persist_directory="./chroma_db"):
        self.client = chromadb.PersistentClient(path=persist_directory)
        self.collection = self.client.get_or_create_collection(
            name="research_documents",
            metadata={"description": "Store research documents and embeddings"}
        )
    
    def add_document(self, document: str, metadata: dict = None):
        doc_id = str(uuid.uuid4())
        
        # Ensure metadata is never empty
        if not metadata or len(metadata) == 0:
            metadata = {
                "source": "unknown",
                "timestamp": datetime.now().isoformat(),
                "type": "research_document"
            }
        
        self.collection.add(
            documents=[document],
            metadatas=[metadata],
            ids=[doc_id]
        )
        return doc_id
    
    def search_similar(self, query: str, n_results: int = 3):
        results = self.collection.query(
            query_texts=[query],
            n_results=n_results
        )
        return results
    
    def get_all_documents(self):
        return self.collection.get()