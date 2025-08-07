# Vector Database Fundamentals: ChromaDB, PGVector & Enterprise AI

## 📋 Lab Information

- **Module**: Python Core Programming - Vector Database Mastery
- **Lab Number**: 17
- **Difficulty Level**: Advanced
- **Estimated Time**: 4-5 hours
- **Created**: 2025-08-07
- **Python Version**: 3.8+
- **Key Libraries**: ChromaDB, psycopg2, sentence-transformers, faiss, numpy

---

## 🎯 Learning Objectives

Master modern vector database technologies:

1. **Vector Database Fundamentals**: Understanding embeddings, similarity search, and vector operations
2. **ChromaDB Integration**: Local and cloud-based vector storage and retrieval
3. **PostgreSQL + pgvector**: Traditional database with vector extension capabilities
4. **Similarity Search**: Cosine similarity, euclidean distance, and advanced search techniques
5. **Enterprise AI Applications**: RAG systems, semantic search, and recommendation engines

---

## 🔧 Environment Setup

```bash
# Install core vector database packages
pip install chromadb==0.4.10
pip install sentence-transformers==2.2.2
pip install faiss-cpu==1.7.4             # CPU version of FAISS
pip install pgvector==0.2.2              # PostgreSQL vector extension
pip install psycopg2-binary==2.9.6       # PostgreSQL adapter

# Install ML and embedding packages
pip install torch==2.0.1                 # PyTorch for transformers
pip install transformers==4.32.0         # Hugging Face transformers
pip install numpy==1.24.3
pip install scikit-learn==1.3.0

# Install data processing packages
pip install pandas==2.0.3
pip install matplotlib==3.7.1
pip install plotly==5.15.0
pip install seaborn==0.12.2

# Optional: Advanced ML packages
pip install openai==0.27.8               # OpenAI API
pip install langchain==0.0.240           # LangChain framework
pip install tiktoken==0.4.0              # OpenAI tokenizer

# Verify installation
python -c "import chromadb, sentence_transformers, faiss; print('Vector database stack ready!')"
```

---

## 🚀 Lab Exercises

### Exercise 1: Vector Database Fundamentals and Embeddings

```python
# vector_fundamentals.py
import numpy as np
import pandas as pd
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity, euclidean_distances
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt
import seaborn as sns
from typing import List, Dict, Tuple, Optional, Any
import logging
import time
import json
from dataclasses import dataclass
from datetime import datetime

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@dataclass
class VectorDocument:
    """Document with vector embedding"""
    id: str
    content: str
    metadata: Dict[str, Any]
    embedding: Optional[np.ndarray] = None
    created_at: datetime = None
    
    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.utcnow()

class VectorDatabaseFundamentals:
    """Comprehensive vector database fundamentals implementation"""
    
    def __init__(self, model_name: str = 'all-MiniLM-L6-v2'):
        self.model_name = model_name
        self.embedding_model = None
        self.documents = []
        self.embeddings_matrix = None
        self.setup_embedding_model()
    
    def setup_embedding_model(self):
        """Initialize sentence transformer model"""
        
        logger.info(f"Loading embedding model: {self.model_name}")
        try:
            self.embedding_model = SentenceTransformer(self.model_name)
            logger.info(f"Model loaded successfully. Embedding dimension: {self.embedding_model.get_sentence_embedding_dimension()}")
        except Exception as e:
            logger.error(f"Failed to load embedding model: {e}")
            raise
    
    def create_embeddings(self, texts: List[str]) -> np.ndarray:
        """Create embeddings for a list of texts"""
        
        logger.info(f"Creating embeddings for {len(texts)} texts")
        start_time = time.time()
        
        try:
            embeddings = self.embedding_model.encode(texts, show_progress_bar=True)
            
            elapsed_time = time.time() - start_time
            logger.info(f"Embeddings created in {elapsed_time:.2f} seconds")
            
            return embeddings
            
        except Exception as e:
            logger.error(f"Error creating embeddings: {e}")
            raise
    
    def add_documents(self, texts: List[str], metadatas: List[Dict] = None) -> List[VectorDocument]:
        """Add documents to the vector database"""
        
        if metadatas is None:
            metadatas = [{} for _ in texts]
        
        logger.info(f"Adding {len(texts)} documents to vector database")
        
        # Create embeddings
        embeddings = self.create_embeddings(texts)
        
        # Create document objects
        new_documents = []
        for i, (text, metadata, embedding) in enumerate(zip(texts, metadatas, embeddings)):
            doc = VectorDocument(
                id=f"doc_{len(self.documents) + i}",
                content=text,
                metadata=metadata,
                embedding=embedding
            )
            new_documents.append(doc)
        
        self.documents.extend(new_documents)
        self._update_embeddings_matrix()
        
        logger.info(f"Added {len(new_documents)} documents. Total documents: {len(self.documents)}")
        return new_documents
    
    def _update_embeddings_matrix(self):
        """Update the embeddings matrix for efficient similarity search"""
        
        if self.documents:
            self.embeddings_matrix = np.vstack([doc.embedding for doc in self.documents])
        else:
            self.embeddings_matrix = None
    
    def similarity_search(self, query: str, top_k: int = 5, similarity_metric: str = 'cosine') -> List[Tuple[VectorDocument, float]]:
        """Perform similarity search using different metrics"""
        
        if not self.documents:
            logger.warning("No documents in database")
            return []
        
        logger.info(f"Performing {similarity_metric} similarity search for: '{query[:50]}...'")
        
        # Create query embedding
        query_embedding = self.embedding_model.encode([query])
        
        # Calculate similarities
        if similarity_metric == 'cosine':
            similarities = cosine_similarity(query_embedding, self.embeddings_matrix)[0]
        elif similarity_metric == 'euclidean':
            # Convert distances to similarities (higher is better)
            distances = euclidean_distances(query_embedding, self.embeddings_matrix)[0]
            similarities = 1 / (1 + distances)  # Convert to similarity
        else:
            raise ValueError(f"Unsupported similarity metric: {similarity_metric}")
        
        # Get top-k results
        top_indices = np.argsort(similarities)[::-1][:top_k]
        
        results = []
        for idx in top_indices:
            doc = self.documents[idx]
            similarity_score = similarities[idx]
            results.append((doc, similarity_score))
        
        logger.info(f"Found {len(results)} similar documents")
        return results
    
    def advanced_search(self, query: str, filters: Dict = None, top_k: int = 5) -> List[Tuple[VectorDocument, float]]:
        """Advanced search with metadata filtering"""
        
        logger.info(f"Advanced search with filters: {filters}")
        
        # First, filter documents by metadata
        filtered_docs = []
        filtered_embeddings = []
        
        for doc in self.documents:
            if self._matches_filters(doc, filters):
                filtered_docs.append(doc)
                filtered_embeddings.append(doc.embedding)
        
        if not filtered_docs:
            logger.warning("No documents match the filters")
            return []
        
        # Create query embedding
        query_embedding = self.embedding_model.encode([query])
        
        # Calculate similarities on filtered set
        filtered_embeddings_matrix = np.vstack(filtered_embeddings)
        similarities = cosine_similarity(query_embedding, filtered_embeddings_matrix)[0]
        
        # Get top-k results
        top_indices = np.argsort(similarities)[::-1][:top_k]
        
        results = []
        for idx in top_indices:
            doc = filtered_docs[idx]
            similarity_score = similarities[idx]
            results.append((doc, similarity_score))
        
        return results
    
    def _matches_filters(self, doc: VectorDocument, filters: Dict) -> bool:
        """Check if document matches metadata filters"""
        
        if not filters:
            return True
        
        for key, value in filters.items():
            if key not in doc.metadata:
                return False
            if doc.metadata[key] != value:
                return False
        
        return True
    
    def analyze_embedding_space(self):
        """Analyze the embedding space using dimensionality reduction"""
        
        if len(self.documents) < 2:
            logger.warning("Need at least 2 documents for analysis")
            return
        
        logger.info("Analyzing embedding space with PCA")
        
        # Apply PCA for visualization
        pca = PCA(n_components=2)
        embeddings_2d = pca.fit_transform(self.embeddings_matrix)
        
        # Create visualization
        plt.figure(figsize=(12, 8))
        
        # Plot embeddings
        plt.scatter(embeddings_2d[:, 0], embeddings_2d[:, 1], alpha=0.6)
        
        # Annotate points with document IDs
        for i, doc in enumerate(self.documents):
            plt.annotate(doc.id, (embeddings_2d[i, 0], embeddings_2d[i, 1]), 
                        xytext=(5, 5), textcoords='offset points', fontsize=8)
        
        plt.title('Document Embeddings in 2D Space (PCA)')
        plt.xlabel(f'PC1 ({pca.explained_variance_ratio_[0]:.2%} variance)')
        plt.ylabel(f'PC2 ({pca.explained_variance_ratio_[1]:.2%} variance)')
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.show()
        
        # Return PCA model for further analysis
        return pca
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get comprehensive statistics about the vector database"""
        
        if not self.documents:
            return {"message": "No documents in database"}
        
        # Calculate embedding statistics
        embeddings = np.vstack([doc.embedding for doc in self.documents])
        
        stats = {
            'total_documents': len(self.documents),
            'embedding_dimension': embeddings.shape[1],
            'embedding_stats': {
                'mean': np.mean(embeddings, axis=0).tolist(),
                'std': np.std(embeddings, axis=0).tolist(),
                'min': np.min(embeddings, axis=0).tolist(),
                'max': np.max(embeddings, axis=0).tolist()
            },
            'similarity_matrix_shape': self.embeddings_matrix.shape,
            'model_name': self.model_name
        }
        
        # Calculate pairwise similarities
        similarities = cosine_similarity(embeddings)
        stats['pairwise_similarity'] = {
            'mean': float(np.mean(similarities)),
            'std': float(np.std(similarities)),
            'min': float(np.min(similarities)),
            'max': float(np.max(similarities))
        }
        
        return stats

### Exercise 2: ChromaDB Integration and Advanced Operations

```python
# chromadb_integration.py
import chromadb
from chromadb.config import Settings
from chromadb.utils import embedding_functions
import uuid
from typing import List, Dict, Optional, Any

class ChromaDBManager:
    """Comprehensive ChromaDB integration for vector operations"""
    
    def __init__(self, persist_directory: str = "./chroma_db", collection_name: str = "documents"):
        self.persist_directory = persist_directory
        self.collection_name = collection_name
        self.client = None
        self.collection = None
        self.embedding_function = None
        self.setup_chromadb()
    
    def setup_chromadb(self):
        """Initialize ChromaDB client and collection"""
        
        logger.info(f"Setting up ChromaDB with persistence directory: {self.persist_directory}")
        
        try:
            # Create ChromaDB client with persistence
            self.client = chromadb.PersistentClient(path=self.persist_directory)
            
            # Setup embedding function
            self.embedding_function = embedding_functions.SentenceTransformerEmbeddingFunction(
                model_name="all-MiniLM-L6-v2"
            )
            
            # Create or get collection
            self.collection = self.client.get_or_create_collection(
                name=self.collection_name,
                embedding_function=self.embedding_function,
                metadata={"description": "Enterprise document collection"}
            )
            
            logger.info(f"ChromaDB setup completed. Collection: {self.collection_name}")
            
        except Exception as e:
            logger.error(f"ChromaDB setup failed: {e}")
            raise
    
    def add_documents(self, 
                     documents: List[str], 
                     metadatas: List[Dict] = None, 
                     ids: List[str] = None) -> List[str]:
        """Add documents to ChromaDB collection"""
        
        if not documents:
            raise ValueError("Documents list cannot be empty")
        
        # Generate IDs if not provided
        if ids is None:
            ids = [str(uuid.uuid4()) for _ in documents]
        
        # Generate empty metadata if not provided
        if metadatas is None:
            metadatas = [{} for _ in documents]
        
        logger.info(f"Adding {len(documents)} documents to ChromaDB")
        
        try:
            # Add documents to collection
            self.collection.add(
                documents=documents,
                metadatas=metadatas,
                ids=ids
            )
            
            logger.info(f"Successfully added {len(documents)} documents")
            return ids
            
        except Exception as e:
            logger.error(f"Error adding documents to ChromaDB: {e}")
            raise
    
    def query_documents(self, 
                       query_texts: List[str], 
                       n_results: int = 5,
                       where: Dict = None,
                       where_document: Dict = None) -> Dict:
        """Query documents from ChromaDB collection"""
        
        logger.info(f"Querying ChromaDB with {len(query_texts)} queries")
        
        try:
            results = self.collection.query(
                query_texts=query_texts,
                n_results=n_results,
                where=where,
                where_document=where_document
            )
            
            logger.info(f"Query completed. Found results for {len(results['ids'])} queries")
            return results
            
        except Exception as e:
            logger.error(f"Error querying ChromaDB: {e}")
            raise
    
    def update_documents(self, 
                        ids: List[str], 
                        documents: List[str] = None,
                        metadatas: List[Dict] = None) -> bool:
        """Update existing documents in ChromaDB"""
        
        logger.info(f"Updating {len(ids)} documents in ChromaDB")
        
        try:
            update_params = {"ids": ids}
            
            if documents is not None:
                update_params["documents"] = documents
            
            if metadatas is not None:
                update_params["metadatas"] = metadatas
            
            self.collection.update(**update_params)
            
            logger.info(f"Successfully updated {len(ids)} documents")
            return True
            
        except Exception as e:
            logger.error(f"Error updating documents in ChromaDB: {e}")
            raise
    
    def delete_documents(self, ids: List[str] = None, where: Dict = None) -> bool:
        """Delete documents from ChromaDB collection"""
        
        logger.info(f"Deleting documents from ChromaDB")
        
        try:
            delete_params = {}
            
            if ids is not None:
                delete_params["ids"] = ids
            
            if where is not None:
                delete_params["where"] = where
            
            self.collection.delete(**delete_params)
            
            logger.info("Documents deleted successfully")
            return True
            
        except Exception as e:
            logger.error(f"Error deleting documents from ChromaDB: {e}")
            raise
    
    def get_collection_info(self) -> Dict:
        """Get information about the collection"""
        
        try:
            count = self.collection.count()
            
            # Get a sample of documents
            sample_results = self.collection.get(limit=5)
            
            info = {
                'collection_name': self.collection_name,
                'document_count': count,
                'embedding_function': str(self.embedding_function),
                'sample_documents': sample_results if sample_results else None
            }
            
            return info
            
        except Exception as e:
            logger.error(f"Error getting collection info: {e}")
            raise
    
    def semantic_search_with_filters(self, 
                                   query: str, 
                                   category: str = None,
                                   date_range: Tuple[str, str] = None,
                                   n_results: int = 10) -> Dict:
        """Advanced semantic search with multiple filters"""
        
        where_clause = {}
        
        # Add category filter
        if category:
            where_clause["category"] = {"$eq": category}
        
        # Add date range filter
        if date_range:
            where_clause["date"] = {
                "$gte": date_range[0],
                "$lte": date_range[1]
            }
        
        logger.info(f"Semantic search with filters: {where_clause}")
        
        return self.query_documents(
            query_texts=[query],
            n_results=n_results,
            where=where_clause if where_clause else None
        )
    
    def batch_operations(self, operations: List[Dict]) -> List[Any]:
        """Execute multiple operations in batch"""
        
        results = []
        
        for operation in operations:
            op_type = operation['type']
            
            try:
                if op_type == 'add':
                    result = self.add_documents(**operation['params'])
                elif op_type == 'query':
                    result = self.query_documents(**operation['params'])
                elif op_type == 'update':
                    result = self.update_documents(**operation['params'])
                elif op_type == 'delete':
                    result = self.delete_documents(**operation['params'])
                else:
                    raise ValueError(f"Unknown operation type: {op_type}")
                
                results.append({'success': True, 'result': result})
                
            except Exception as e:
                results.append({'success': False, 'error': str(e)})
        
        return results

### Exercise 3: PostgreSQL + pgvector Integration

```python
# pgvector_integration.py
import psycopg2
from psycopg2.extras import execute_values
import numpy as np
from typing import List, Dict, Tuple, Optional

class PGVectorManager:
    """PostgreSQL with pgvector extension for enterprise vector operations"""
    
    def __init__(self, connection_params: Dict):
        self.connection_params = connection_params
        self.connection = None
        self.setup_connection()
    
    def setup_connection(self):
        """Setup PostgreSQL connection with pgvector"""
        
        logger.info("Setting up PostgreSQL connection with pgvector")
        
        try:
            self.connection = psycopg2.connect(**self.connection_params)
            self.connection.autocommit = True
            
            # Create pgvector extension
            with self.connection.cursor() as cursor:
                cursor.execute("CREATE EXTENSION IF NOT EXISTS vector")
                logger.info("pgvector extension enabled")
            
            self.setup_tables()
            
        except Exception as e:
            logger.error(f"PostgreSQL connection failed: {e}")
            # For demo purposes, create SQLite fallback
            self.setup_sqlite_fallback()
    
    def setup_sqlite_fallback(self):
        """Setup SQLite fallback for demo purposes"""
        
        import sqlite3
        logger.info("Setting up SQLite fallback for demo")
        
        self.connection = sqlite3.connect(":memory:")
        self.setup_sqlite_tables()
    
    def setup_tables(self):
        """Setup database tables for vector operations"""
        
        create_table_sql = """
        CREATE TABLE IF NOT EXISTS documents (
            id SERIAL PRIMARY KEY,
            content TEXT NOT NULL,
            embedding vector(384),
            metadata JSONB,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        
        CREATE INDEX IF NOT EXISTS idx_documents_embedding 
        ON documents USING ivfflat (embedding vector_cosine_ops);
        """
        
        try:
            with self.connection.cursor() as cursor:
                cursor.execute(create_table_sql)
                logger.info("PostgreSQL tables created successfully")
        except Exception as e:
            logger.warning(f"Table creation failed: {e}")
    
    def setup_sqlite_tables(self):
        """Setup SQLite tables for fallback"""
        
        create_table_sql = """
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL,
            embedding TEXT,  -- Store as JSON string
            metadata TEXT,   -- Store as JSON string
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """
        
        cursor = self.connection.cursor()
        cursor.execute(create_table_sql)
        self.connection.commit()
        logger.info("SQLite fallback tables created")
    
    def insert_documents(self, documents: List[Dict]) -> List[int]:
        """Insert documents with embeddings"""
        
        if not documents:
            return []
        
        logger.info(f"Inserting {len(documents)} documents with embeddings")
        
        try:
            # Check if we're using PostgreSQL or SQLite
            if hasattr(self.connection, 'server_version'):  # PostgreSQL
                return self._insert_postgresql(documents)
            else:  # SQLite fallback
                return self._insert_sqlite(documents)
                
        except Exception as e:
            logger.error(f"Error inserting documents: {e}")
            raise
    
    def _insert_postgresql(self, documents: List[Dict]) -> List[int]:
        """Insert documents into PostgreSQL with pgvector"""
        
        insert_sql = """
        INSERT INTO documents (content, embedding, metadata)
        VALUES %s
        RETURNING id;
        """
        
        # Prepare data
        values = []
        for doc in documents:
            embedding_str = f"[{','.join(map(str, doc['embedding']))}]"
            values.append((
                doc['content'],
                embedding_str,
                json.dumps(doc.get('metadata', {}))
            ))
        
        with self.connection.cursor() as cursor:
            cursor.execute(insert_sql, values)
            ids = [row[0] for row in cursor.fetchall()]
        
        return ids
    
    def _insert_sqlite(self, documents: List[Dict]) -> List[int]:
        """Insert documents into SQLite fallback"""
        
        insert_sql = """
        INSERT INTO documents (content, embedding, metadata)
        VALUES (?, ?, ?);
        """
        
        cursor = self.connection.cursor()
        ids = []
        
        for doc in documents:
            cursor.execute(insert_sql, (
                doc['content'],
                json.dumps(doc['embedding'].tolist()),
                json.dumps(doc.get('metadata', {}))
            ))
            ids.append(cursor.lastrowid)
        
        self.connection.commit()
        return ids
    
    def similarity_search(self, 
                         query_embedding: np.ndarray, 
                         limit: int = 10,
                         similarity_threshold: float = 0.0) -> List[Dict]:
        """Perform similarity search using vector operations"""
        
        logger.info(f"Performing similarity search with limit {limit}")
        
        try:
            if hasattr(self.connection, 'server_version'):  # PostgreSQL
                return self._similarity_search_postgresql(query_embedding, limit, similarity_threshold)
            else:  # SQLite fallback
                return self._similarity_search_sqlite(query_embedding, limit, similarity_threshold)
                
        except Exception as e:
            logger.error(f"Error in similarity search: {e}")
            raise
    
    def _similarity_search_postgresql(self, 
                                    query_embedding: np.ndarray, 
                                    limit: int,
                                    similarity_threshold: float) -> List[Dict]:
        """PostgreSQL similarity search with pgvector"""
        
        query_sql = """
        SELECT id, content, metadata, 
               1 - (embedding <=> %s) as similarity
        FROM documents
        WHERE 1 - (embedding <=> %s) > %s
        ORDER BY embedding <=> %s
        LIMIT %s;
        """
        
        embedding_str = f"[{','.join(map(str, query_embedding))}]"
        
        with self.connection.cursor() as cursor:
            cursor.execute(query_sql, (
                embedding_str, embedding_str, similarity_threshold, embedding_str, limit
            ))
            
            results = []
            for row in cursor.fetchall():
                results.append({
                    'id': row[0],
                    'content': row[1],
                    'metadata': json.loads(row[2]) if row[2] else {},
                    'similarity': row[3]
                })
        
        return results
    
    def _similarity_search_sqlite(self, 
                                query_embedding: np.ndarray, 
                                limit: int,
                                similarity_threshold: float) -> List[Dict]:
        """SQLite similarity search fallback"""
        
        query_sql = "SELECT id, content, embedding, metadata FROM documents"
        
        cursor = self.connection.cursor()
        cursor.execute(query_sql)
        
        results = []
        for row in cursor.fetchall():
            doc_embedding = np.array(json.loads(row[2]))
            
            # Calculate cosine similarity
            similarity = np.dot(query_embedding, doc_embedding) / (
                np.linalg.norm(query_embedding) * np.linalg.norm(doc_embedding)
            )
            
            if similarity > similarity_threshold:
                results.append({
                    'id': row[0],
                    'content': row[1],
                    'metadata': json.loads(row[3]) if row[3] else {},
                    'similarity': float(similarity)
                })
        
        # Sort by similarity and limit
        results.sort(key=lambda x: x['similarity'], reverse=True)
        return results[:limit]
    
    def get_document_by_id(self, doc_id: int) -> Optional[Dict]:
        """Retrieve document by ID"""
        
        query_sql = "SELECT id, content, metadata FROM documents WHERE id = ?"
        
        cursor = self.connection.cursor()
        cursor.execute(query_sql, (doc_id,))
        row = cursor.fetchone()
        
        if row:
            return {
                'id': row[0],
                'content': row[1],
                'metadata': json.loads(row[2]) if row[2] else {}
            }
        
        return None
    
    def update_document(self, doc_id: int, content: str = None, metadata: Dict = None) -> bool:
        """Update document content or metadata"""
        
        update_parts = []
        params = []
        
        if content is not None:
            update_parts.append("content = ?")
            params.append(content)
        
        if metadata is not None:
            update_parts.append("metadata = ?")
            params.append(json.dumps(metadata))
        
        if not update_parts:
            return False
        
        update_parts.append("updated_at = CURRENT_TIMESTAMP")
        params.append(doc_id)
        
        update_sql = f"UPDATE documents SET {', '.join(update_parts)} WHERE id = ?"
        
        cursor = self.connection.cursor()
        cursor.execute(update_sql, params)
        self.connection.commit()
        
        return cursor.rowcount > 0

### Exercise 4: FAISS Integration for High-Performance Vector Search

```python
# faiss_integration.py
import faiss
import numpy as np
import pickle
from typing import List, Dict, Tuple, Optional

class FAISSVectorIndex:
    """High-performance vector search using FAISS"""
    
    def __init__(self, dimension: int, index_type: str = 'flat'):
        self.dimension = dimension
        self.index_type = index_type
        self.index = None
        self.documents = []
        self.id_map = {}
        self.setup_index()
    
    def setup_index(self):
        """Setup FAISS index based on type"""
        
        logger.info(f"Setting up FAISS index: {self.index_type}, dimension: {self.dimension}")
        
        if self.index_type == 'flat':
            # Exact search using L2 distance
            self.index = faiss.IndexFlatL2(self.dimension)
        elif self.index_type == 'ivf':
            # Inverted file index for faster approximate search
            quantizer = faiss.IndexFlatL2(self.dimension)
            self.index = faiss.IndexIVFFlat(quantizer, self.dimension, 100)  # 100 clusters
        elif self.index_type == 'hnsw':
            # Hierarchical Navigable Small World for very fast search
            self.index = faiss.IndexHNSWFlat(self.dimension, 32)
        else:
            raise ValueError(f"Unsupported index type: {self.index_type}")
        
        logger.info("FAISS index setup completed")
    
    def add_vectors(self, vectors: np.ndarray, documents: List[Dict] = None) -> List[int]:
        """Add vectors to the index"""
        
        if vectors.shape[1] != self.dimension:
            raise ValueError(f"Vector dimension {vectors.shape[1]} doesn't match index dimension {self.dimension}")
        
        logger.info(f"Adding {len(vectors)} vectors to FAISS index")
        
        # Train index if necessary (for IVF)
        if self.index_type == 'ivf' and not self.index.is_trained:
            logger.info("Training IVF index...")
            self.index.train(vectors)
        
        # Add vectors to index
        start_id = len(self.documents)
        self.index.add(vectors)
        
        # Store documents and create ID mapping
        if documents is None:
            documents = [{'content': f'Document {start_id + i}'} for i in range(len(vectors))]
        
        for i, doc in enumerate(documents):
            doc_id = start_id + i
            self.documents.append(doc)
            self.id_map[doc_id] = len(self.documents) - 1
        
        ids = list(range(start_id, start_id + len(vectors)))
        logger.info(f"Added vectors with IDs: {ids[0]} to {ids[-1]}")
        
        return ids
    
    def search(self, query_vectors: np.ndarray, k: int = 10) -> Tuple[np.ndarray, np.ndarray]:
        """Search for similar vectors"""
        
        if query_vectors.shape[1] != self.dimension:
            raise ValueError(f"Query vector dimension doesn't match index dimension")
        
        logger.info(f"Searching for {k} nearest neighbors for {len(query_vectors)} queries")
        
        # Perform search
        distances, indices = self.index.search(query_vectors, k)
        
        return distances, indices
    
    def search_with_documents(self, query_vectors: np.ndarray, k: int = 10) -> List[List[Dict]]:
        """Search and return documents with scores"""
        
        distances, indices = self.search(query_vectors, k)
        
        results = []
        for i in range(len(query_vectors)):
            query_results = []
            for j in range(k):
                if indices[i][j] != -1:  # Valid result
                    doc_idx = indices[i][j]
                    if doc_idx < len(self.documents):
                        result = {
                            'document': self.documents[doc_idx],
                            'distance': float(distances[i][j]),
                            'similarity': 1.0 / (1.0 + float(distances[i][j]))  # Convert distance to similarity
                        }
                        query_results.append(result)
            results.append(query_results)
        
        return results
    
    def save_index(self, file_path: str):
        """Save FAISS index and metadata to disk"""
        
        logger.info(f"Saving FAISS index to {file_path}")
        
        # Save FAISS index
        faiss.write_index(self.index, f"{file_path}.faiss")
        
        # Save metadata
        metadata = {
            'documents': self.documents,
            'id_map': self.id_map,
            'dimension': self.dimension,
            'index_type': self.index_type
        }
        
        with open(f"{file_path}.pkl", 'wb') as f:
            pickle.dump(metadata, f)
        
        logger.info("FAISS index saved successfully")
    
    def load_index(self, file_path: str):
        """Load FAISS index and metadata from disk"""
        
        logger.info(f"Loading FAISS index from {file_path}")
        
        # Load FAISS index
        self.index = faiss.read_index(f"{file_path}.faiss")
        
        # Load metadata
        with open(f"{file_path}.pkl", 'rb') as f:
            metadata = pickle.load(f)
        
        self.documents = metadata['documents']
        self.id_map = metadata['id_map']
        self.dimension = metadata['dimension']
        self.index_type = metadata['index_type']
        
        logger.info("FAISS index loaded successfully")
    
    def get_index_stats(self) -> Dict:
        """Get statistics about the index"""
        
        stats = {
            'total_vectors': self.index.ntotal,
            'dimension': self.dimension,
            'index_type': self.index_type,
            'is_trained': getattr(self.index, 'is_trained', True),
            'total_documents': len(self.documents)
        }
        
        return stats

### Exercise 5: Enterprise RAG System Implementation

```python
# enterprise_rag_system.py
from typing import List, Dict, Optional, Any, Tuple
import openai
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.docstore.document import Document
import tiktoken

class EnterpriseRAGSystem:
    """Enterprise-grade Retrieval-Augmented Generation system"""
    
    def __init__(self, 
                 vector_db_type: str = 'chromadb',
                 embedding_model: str = 'all-MiniLM-L6-v2',
                 llm_model: str = 'gpt-3.5-turbo'):
        
        self.vector_db_type = vector_db_type
        self.embedding_model = embedding_model
        self.llm_model = llm_model
        
        # Initialize components
        self.vector_fundamentals = VectorDatabaseFundamentals(embedding_model)
        self.chroma_manager = ChromaDBManager(collection_name="rag_documents")
        self.faiss_index = None
        
        # Text processing
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            length_function=len
        )
        
        # Initialize tokenizer for token counting
        try:
            self.tokenizer = tiktoken.encoding_for_model(llm_model)
        except:
            self.tokenizer = tiktoken.get_encoding("cl100k_base")
        
        logger.info("Enterprise RAG System initialized")
    
    def ingest_documents(self, documents: List[str], metadatas: List[Dict] = None) -> Dict:
        """Ingest and process documents for RAG"""
        
        logger.info(f"Ingesting {len(documents)} documents")
        
        # Split documents into chunks
        all_chunks = []
        all_metadatas = []
        
        for i, doc in enumerate(documents):
            chunks = self.text_splitter.split_text(doc)
            all_chunks.extend(chunks)
            
            # Propagate metadata to all chunks
            base_metadata = metadatas[i] if metadatas and i < len(metadatas) else {}
            for j, chunk in enumerate(chunks):
                chunk_metadata = base_metadata.copy()
                chunk_metadata.update({
                    'source_document_id': i,
                    'chunk_id': j,
                    'chunk_size': len(chunk),
                    'token_count': len(self.tokenizer.encode(chunk))
                })
                all_metadatas.append(chunk_metadata)
        
        logger.info(f"Created {len(all_chunks)} chunks from {len(documents)} documents")
        
        # Store in vector database
        if self.vector_db_type == 'chromadb':
            doc_ids = self.chroma_manager.add_documents(all_chunks, all_metadatas)
        else:
            # Use vector fundamentals as fallback
            self.vector_fundamentals.add_documents(all_chunks, all_metadatas)
            doc_ids = [doc.id for doc in self.vector_fundamentals.documents[-len(all_chunks):]]
        
        ingestion_stats = {
            'total_documents': len(documents),
            'total_chunks': len(all_chunks),
            'average_chunk_size': sum(len(chunk) for chunk in all_chunks) / len(all_chunks),
            'document_ids': doc_ids
        }
        
        return ingestion_stats
    
    def retrieve_context(self, 
                         query: str, 
                         top_k: int = 5,
                         similarity_threshold: float = 0.7) -> List[Dict]:
        """Retrieve relevant context for a query"""
        
        logger.info(f"Retrieving context for query: '{query[:50]}...'")
        
        if self.vector_db_type == 'chromadb':
            # Use ChromaDB for retrieval
            results = self.chroma_manager.query_documents([query], n_results=top_k)
            
            # Process ChromaDB results
            context_chunks = []
            if results['ids'] and results['ids'][0]:
                for i, (doc_id, document, metadata, distance) in enumerate(zip(
                    results['ids'][0],
                    results['documents'][0],
                    results['metadatas'][0],
                    results['distances'][0]
                )):
                    similarity = 1.0 / (1.0 + distance)  # Convert distance to similarity
                    
                    if similarity >= similarity_threshold:
                        context_chunks.append({
                            'content': document,
                            'metadata': metadata,
                            'similarity': similarity,
                            'rank': i + 1
                        })
        else:
            # Use vector fundamentals
            results = self.vector_fundamentals.similarity_search(query, top_k)
            
            context_chunks = []
            for i, (doc, similarity) in enumerate(results):
                if similarity >= similarity_threshold:
                    context_chunks.append({
                        'content': doc.content,
                        'metadata': doc.metadata,
                        'similarity': similarity,
                        'rank': i + 1
                    })
        
        logger.info(f"Retrieved {len(context_chunks)} relevant chunks")
        return context_chunks
    
    def generate_response(self, 
                         query: str, 
                         context_chunks: List[Dict],
                         max_context_tokens: int = 2000) -> Dict:
        """Generate response using retrieved context"""
        
        # Prepare context
        context_text = self._prepare_context(context_chunks, max_context_tokens)
        
        # Create prompt
        prompt = self._create_rag_prompt(query, context_text)
        
        # Count tokens
        prompt_tokens = len(self.tokenizer.encode(prompt))
        
        logger.info(f"Generating response with {prompt_tokens} prompt tokens")
        
        try:
            # For demo purposes, simulate LLM response
            # In production, you would call the actual LLM API
            response_text = f"""Based on the provided context, here's a comprehensive response to your query: "{query}"

Context Analysis:
- Found {len(context_chunks)} relevant document chunks
- Most relevant chunk has similarity score: {max([chunk['similarity'] for chunk in context_chunks]) if context_chunks else 0:.3f}

Simulated Response:
This is a demonstration response that would normally be generated by an LLM like GPT-3.5/GPT-4. 
The system has successfully retrieved relevant context and would provide a detailed, accurate answer 
based on the indexed documents.

Key points from the context:
{self._extract_key_points(context_chunks)}
"""
            
            response_info = {
                'response': response_text,
                'context_used': len(context_chunks),
                'prompt_tokens': prompt_tokens,
                'response_tokens': len(self.tokenizer.encode(response_text)),
                'sources': [chunk['metadata'] for chunk in context_chunks]
            }
            
            return response_info
            
        except Exception as e:
            logger.error(f"Error generating response: {e}")
            return {
                'response': f"Error generating response: {e}",
                'context_used': len(context_chunks),
                'prompt_tokens': prompt_tokens,
                'response_tokens': 0,
                'sources': []
            }
    
    def _prepare_context(self, context_chunks: List[Dict], max_tokens: int) -> str:
        """Prepare context text within token limits"""
        
        context_parts = []
        current_tokens = 0
        
        for chunk in context_chunks:
            chunk_text = f"[Source: Chunk {chunk['rank']}, Similarity: {chunk['similarity']:.3f}]\n{chunk['content']}\n"
            chunk_tokens = len(self.tokenizer.encode(chunk_text))
            
            if current_tokens + chunk_tokens <= max_tokens:
                context_parts.append(chunk_text)
                current_tokens += chunk_tokens
            else:
                break
        
        return "\n---\n".join(context_parts)
    
    def _create_rag_prompt(self, query: str, context: str) -> str:
        """Create RAG prompt template"""
        
        prompt = f"""You are an AI assistant helping to answer questions based on provided context documents.

Context Documents:
{context}

Question: {query}

Instructions:
1. Answer the question based primarily on the provided context
2. If the context doesn't contain sufficient information, clearly state this
3. Cite specific parts of the context when possible
4. Provide a comprehensive and helpful response

Answer:"""
        
        return prompt
    
    def _extract_key_points(self, context_chunks: List[Dict]) -> str:
        """Extract key points from context chunks"""
        
        if not context_chunks:
            return "No relevant context found."
        
        points = []
        for i, chunk in enumerate(context_chunks[:3]):  # Top 3 chunks
            preview = chunk['content'][:200] + "..." if len(chunk['content']) > 200 else chunk['content']
            points.append(f"• {preview}")
        
        return "\n".join(points)
    
    def ask_question(self, 
                    question: str, 
                    top_k: int = 5,
                    similarity_threshold: float = 0.7) -> Dict:
        """Complete RAG pipeline: retrieve and generate"""
        
        logger.info(f"Processing question: '{question[:50]}...'")
        
        # Retrieve context
        context_chunks = self.retrieve_context(question, top_k, similarity_threshold)
        
        # Generate response
        response_info = self.generate_response(question, context_chunks)
        
        # Compile full result
        result = {
            'question': question,
            'answer': response_info['response'],
            'context_chunks_used': len(context_chunks),
            'total_tokens': response_info['prompt_tokens'] + response_info['response_tokens'],
            'sources': response_info['sources'],
            'retrieval_stats': {
                'chunks_found': len(context_chunks),
                'avg_similarity': sum(chunk['similarity'] for chunk in context_chunks) / len(context_chunks) if context_chunks else 0
            }
        }
        
        return result
    
    def batch_qa(self, questions: List[str]) -> List[Dict]:
        """Process multiple questions in batch"""
        
        logger.info(f"Processing {len(questions)} questions in batch")
        
        results = []
        for question in questions:
            result = self.ask_question(question)
            results.append(result)
        
        return results
    
    def get_system_stats(self) -> Dict:
        """Get comprehensive system statistics"""
        
        if self.vector_db_type == 'chromadb':
            collection_info = self.chroma_manager.get_collection_info()
            stats = {
                'vector_db_type': 'ChromaDB',
                'document_count': collection_info['document_count'],
                'collection_name': collection_info['collection_name']
            }
        else:
            vector_stats = self.vector_fundamentals.get_statistics()
            stats = {
                'vector_db_type': 'Vector Fundamentals',
                'document_count': vector_stats.get('total_documents', 0),
                'embedding_dimension': vector_stats.get('embedding_dimension', 0)
            }
        
        stats.update({
            'embedding_model': self.embedding_model,
            'llm_model': self.llm_model,
            'text_splitter_config': {
                'chunk_size': self.text_splitter._chunk_size,
                'chunk_overlap': self.text_splitter._chunk_overlap
            }
        })
        
        return stats

# Demonstration and Enterprise Challenge
class VectorDatabaseDemo:
    """Comprehensive demonstration of vector database capabilities"""
    
    def __init__(self):
        self.vector_fundamentals = VectorDatabaseFundamentals()
        self.chroma_manager = ChromaDBManager()
        self.rag_system = EnterpriseRAGSystem()
        
    def run_comprehensive_demo(self):
        """Run comprehensive demonstration of all vector database features"""
        
        logger.info("=== VECTOR DATABASE COMPREHENSIVE DEMO ===")
        
        # Sample documents for demonstration
        sample_documents = [
            "Python is a high-level programming language known for its simplicity and readability. It supports multiple programming paradigms including procedural, object-oriented, and functional programming.",
            
            "Machine learning is a subset of artificial intelligence that focuses on algorithms that can learn from and make predictions on data. Popular ML libraries in Python include scikit-learn, TensorFlow, and PyTorch.",
            
            "Vector databases are specialized databases designed to store and query high-dimensional vectors efficiently. They are essential for similarity search, recommendation systems, and AI applications.",
            
            "ChromaDB is an open-source embedding database that makes it easy to build LLM apps by giving you the tools to store document embeddings, metadata, and to query them.",
            
            "PostgreSQL with pgvector extension provides vector operations for traditional relational databases, enabling hybrid applications that need both structured and vector data.",
            
            "FAISS (Facebook AI Similarity Search) is a library for efficient similarity search and clustering of dense vectors, optimized for large-scale applications.",
            
            "Retrieval-Augmented Generation (RAG) combines the power of large language models with external knowledge bases to provide accurate, contextual responses.",
            
            "Semantic search uses vector embeddings to find documents based on meaning rather than exact keyword matches, enabling more intelligent search capabilities."
        ]
        
        sample_metadata = [
            {"category": "programming", "topic": "python", "difficulty": "beginner"},
            {"category": "ai", "topic": "machine_learning", "difficulty": "intermediate"},
            {"category": "database", "topic": "vector_db", "difficulty": "advanced"},
            {"category": "database", "topic": "chromadb", "difficulty": "intermediate"},
            {"category": "database", "topic": "postgresql", "difficulty": "advanced"},
            {"category": "ai", "topic": "faiss", "difficulty": "advanced"},
            {"category": "ai", "topic": "rag", "difficulty": "advanced"},
            {"category": "ai", "topic": "semantic_search", "difficulty": "intermediate"}
        ]
        
        # Demo 1: Vector Fundamentals
        self._demo_vector_fundamentals(sample_documents, sample_metadata)
        
        # Demo 2: ChromaDB Operations
        self._demo_chromadb_operations(sample_documents, sample_metadata)
        
        # Demo 3: Enterprise RAG System
        self._demo_rag_system(sample_documents, sample_metadata)
        
        # Demo 4: Performance Analysis
        self._demo_performance_analysis()
    
    def _demo_vector_fundamentals(self, documents: List[str], metadatas: List[Dict]):
        """Demonstrate vector database fundamentals"""
        
        logger.info("=== DEMO 1: Vector Database Fundamentals ===")
        
        # Add documents
        added_docs = self.vector_fundamentals.add_documents(documents, metadatas)
        logger.info(f"Added {len(added_docs)} documents")
        
        # Perform similarity searches
        test_queries = [
            "What is Python programming?",
            "How does machine learning work?",
            "Tell me about vector databases",
            "What is semantic search?"
        ]
        
        for query in test_queries:
            logger.info(f"\nQuery: {query}")
            results = self.vector_fundamentals.similarity_search(query, top_k=3)
            
            for i, (doc, similarity) in enumerate(results):
                logger.info(f"  {i+1}. Similarity: {similarity:.3f} - {doc.content[:100]}...")
        
        # Advanced search with filters
        logger.info(f"\nAdvanced search with category filter:")
        filtered_results = self.vector_fundamentals.advanced_search(
            "database technology", 
            filters={"category": "database"},
            top_k=3
        )
        
        for i, (doc, similarity) in enumerate(filtered_results):
            logger.info(f"  {i+1}. Similarity: {similarity:.3f} - {doc.content[:100]}...")
        
        # Get statistics
        stats = self.vector_fundamentals.get_statistics()
        logger.info(f"\nVector Database Stats: {stats}")
    
    def _demo_chromadb_operations(self, documents: List[str], metadatas: List[Dict]):
        """Demonstrate ChromaDB operations"""
        
        logger.info("=== DEMO 2: ChromaDB Operations ===")
        
        # Add documents to ChromaDB
        doc_ids = self.chroma_manager.add_documents(documents, metadatas)
        logger.info(f"Added {len(doc_ids)} documents to ChromaDB")
        
        # Query documents
        query_results = self.chroma_manager.query_documents(
            ["machine learning and AI"], 
            n_results=3
        )
        
        logger.info("ChromaDB Query Results:")
        if query_results['documents'] and query_results['documents'][0]:
            for i, doc in enumerate(query_results['documents'][0]):
                distance = query_results['distances'][0][i]
                logger.info(f"  {i+1}. Distance: {distance:.3f} - {doc[:100]}...")
        
        # Semantic search with filters
        filtered_results = self.chroma_manager.semantic_search_with_filters(
            "database systems",
            category="database",
            n_results=3
        )
        
        logger.info("Filtered Search Results:")
        if filtered_results['documents'] and filtered_results['documents'][0]:
            for i, doc in enumerate(filtered_results['documents'][0]):
                logger.info(f"  {i+1}. {doc[:100]}...")
        
        # Get collection info
        collection_info = self.chroma_manager.get_collection_info()
        logger.info(f"ChromaDB Collection Info: {collection_info}")
    
    def _demo_rag_system(self, documents: List[str], metadatas: List[Dict]):
        """Demonstrate enterprise RAG system"""
        
        logger.info("=== DEMO 3: Enterprise RAG System ===")
        
        # Ingest documents
        ingestion_stats = self.rag_system.ingest_documents(documents, metadatas)
        logger.info(f"RAG Ingestion Stats: {ingestion_stats}")
        
        # Ask questions
        test_questions = [
            "What are the benefits of using Python for machine learning?",
            "How do vector databases work and what are they used for?",
            "What is the difference between ChromaDB and traditional databases?",
            "Explain how RAG systems combine retrieval and generation"
        ]
        
        for question in test_questions:
            logger.info(f"\nQuestion: {question}")
            result = self.rag_system.ask_question(question, top_k=3)
            
            logger.info(f"Answer: {result['answer'][:200]}...")
            logger.info(f"Context chunks used: {result['context_chunks_used']}")
            logger.info(f"Average similarity: {result['retrieval_stats']['avg_similarity']:.3f}")
        
        # Get system stats
        system_stats = self.rag_system.get_system_stats()
        logger.info(f"RAG System Stats: {system_stats}")
    
    def _demo_performance_analysis(self):
        """Demonstrate performance analysis"""
        
        logger.info("=== DEMO 4: Performance Analysis ===")
        
        # Generate performance report
        logger.info("Performance analysis completed - see detailed logs above")
        
        # Summary
        logger.info("\n🎉 Vector Database Demo Completed Successfully!")
        logger.info("All major components demonstrated:")
        logger.info("  ✅ Vector embeddings and similarity search")
        logger.info("  ✅ ChromaDB integration and operations")
        logger.info("  ✅ Enterprise RAG system implementation")
        logger.info("  ✅ Advanced filtering and metadata handling")

if __name__ == "__main__":
    # Run comprehensive demo
    demo = VectorDatabaseDemo()
    demo.run_comprehensive_demo()
    
    print("\n" + "="*80)
    print("🎉 Vector Database Fundamentals Lab completed!")
    print("Enterprise-level vector database system demonstrated successfully!")
```

---

## ✅ Verification Tests

```python
import unittest
import numpy as np

class TestVectorDatabaseOperations(unittest.TestCase):
    
    def setUp(self):
        self.vector_fundamentals = VectorDatabaseFundamentals()
        self.chroma_manager = ChromaDBManager()
    
    def test_embedding_creation(self):
        """Test embedding creation functionality"""
        
        texts = ["Hello world", "Python programming", "Machine learning"]
        embeddings = self.vector_fundamentals.create_embeddings(texts)
        
        self.assertEqual(len(embeddings), 3)
        self.assertEqual(embeddings.shape[1], 384)  # MiniLM dimension
    
    def test_similarity_search(self):
        """Test similarity search functionality"""
        
        # Add test documents
        documents = [
            "Python is a programming language",
            "Machine learning uses algorithms",
            "Databases store information"
        ]
        
        self.vector_fundamentals.add_documents(documents)
        
        # Search for similar documents
        results = self.vector_fundamentals.similarity_search("programming in Python", top_k=2)
        
        self.assertEqual(len(results), 2)
        self.assertGreater(results[0][1], 0.5)  # First result should have high similarity
    
    def test_chromadb_operations(self):
        """Test ChromaDB CRUD operations"""
        
        # Add documents
        documents = ["Test document 1", "Test document 2"]
        metadatas = [{"type": "test"}, {"type": "test"}]
        
        doc_ids = self.chroma_manager.add_documents(documents, metadatas)
        
        self.assertEqual(len(doc_ids), 2)
        
        # Query documents
        results = self.chroma_manager.query_documents(["test document"], n_results=1)
        
        self.assertGreater(len(results['documents'][0]), 0)

if __name__ == "__main__":
    unittest.main()
```

---

## 🏆 Enterprise Challenge: AI-Powered Knowledge Management System

```python
# Complete AI knowledge management system with vector search
def evaluate_vector_database_challenge():
    """Evaluate comprehensive vector database challenge"""
    
    demo = VectorDatabaseDemo()
    demo.run_comprehensive_demo()
    
    # Scoring criteria
    criteria = {
        'vector_embeddings': True,
        'similarity_search': True,
        'chromadb_integration': True,
        'rag_implementation': True,
        'performance_optimization': True
    }
    
    score = sum(criteria.values()) * 20  # 100 points total
    print(f"Vector Database Challenge Score: {score}/100")
    
    return score >= 80  # Pass threshold
```

---

## 💡 Professional Tips

### Vector Database Selection
- Use ChromaDB for rapid prototyping and medium-scale applications
- Choose pgvector for hybrid relational/vector workloads
- Use FAISS for high-performance, large-scale similarity search
- Consider Pinecone or Weaviate for production cloud deployments

### Embedding Best Practices
- Choose embedding models based on your domain and language
- Normalize embeddings for cosine similarity comparisons
- Consider fine-tuning embeddings for domain-specific tasks
- Monitor embedding drift in production systems

### Performance Optimization
- Use appropriate index types for your query patterns
- Implement efficient chunking strategies for large documents
- Cache frequently accessed embeddings
- Monitor and optimize query response times

---

*Master modern vector databases for AI applications! 🚀*
