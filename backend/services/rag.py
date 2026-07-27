"""
==========================================================
Professional RAG Engine
==========================================================

Features
--------
✓ FAISS Index Management
✓ Metadata Management
✓ Index Cache
✓ Metadata Cache
✓ Multi-PDF Support

Author : AI Book Assistant
"""

import os
import json
import faiss
import numpy as np

from services.embedding import (
    create_embedding,
    create_embeddings
)

# ==========================================================
# Directories
# ==========================================================

BASE_DIR = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        ".."
    )
)

FAISS_FOLDER = os.path.join(
    BASE_DIR,
    "faiss"
)

INDEX_FOLDER = os.path.join(
    FAISS_FOLDER,
    "indexes"
)

METADATA_FOLDER = os.path.join(
    FAISS_FOLDER,
    "metadata"
)

os.makedirs(
    INDEX_FOLDER,
    exist_ok=True
)

os.makedirs(
    METADATA_FOLDER,
    exist_ok=True
)

# ==========================================================
# FAISS Manager
# ==========================================================

class FAISSManager:
    """
    Professional FAISS Manager

    Responsibilities
    ----------------
    • Build FAISS indexes
    • Save metadata
    • Load metadata
    • Search vectors
    • Maintain cache
    • Delete/Rebuild indexes
    """

    def __init__(self):

        # Loaded FAISS indexes
        self.index_cache = {}

        # Loaded metadata
        self.metadata_cache = {}

    # ======================================================
    # Path Helpers
    # ======================================================

    def get_index_path(
        self,
        pdf_id
    ):

        return os.path.join(
            INDEX_FOLDER,
            f"{pdf_id}.index"
        )

    def get_metadata_path(
        self,
        pdf_id
    ):

        return os.path.join(
            METADATA_FOLDER,
            f"{pdf_id}.json"
        )

    # ======================================================
    # Metadata Functions
    # ======================================================

    def save_metadata(
        self,
        pdf_id,
        metadata
    ):

        path = self.get_metadata_path(pdf_id)

        with open(
            path,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                metadata,
                file,
                indent=4,
                ensure_ascii=False
            )

        self.metadata_cache[pdf_id] = metadata

    def load_metadata(
        self,
        pdf_id
    ):

        # Return cached metadata if available
        if pdf_id in self.metadata_cache:
            return self.metadata_cache[pdf_id]

        path = self.get_metadata_path(pdf_id)

        if not os.path.exists(path):
            return []

        with open(
            path,
            "r",
            encoding="utf-8"
        ) as file:

            metadata = json.load(file)

        self.metadata_cache[pdf_id] = metadata

        return metadata

    # ======================================================
    # Cache Functions
    # ======================================================

    def clear_cache(self):
        """
        Clear all loaded indexes and metadata.
        """

        self.index_cache.clear()
        self.metadata_cache.clear()

    def remove_pdf_cache(
        self,
        pdf_id
    ):
        """
        Remove cache of one PDF.
        """

        if pdf_id in self.index_cache:
            del self.index_cache[pdf_id]

        if pdf_id in self.metadata_cache:
            del self.metadata_cache[pdf_id]


    # ======================================================
    # Build FAISS Index
    # ======================================================

    def build_index(
        self,
        pdf_id,
        chunks
    ):
        """
        Build FAISS index from PDF chunks.
        """

        if len(chunks) == 0:
            raise ValueError("No chunks found.")

        texts = []
        metadata = []

        for chunk in chunks:

            text = chunk["text"]

            texts.append(text)

            metadata.append({

                "pdf_id": pdf_id,

                "chunk_number": chunk["chunk_number"],

                "page_number": chunk["page_number"],

                "text": text

            })

        try:

            embeddings = create_embeddings(texts)

        except Exception as e:

            raise Exception(
                f"Embedding Error: {e}"
            )

        embeddings = np.asarray(
            embeddings,
            dtype=np.float32
        )

        faiss.normalize_L2(embeddings)

        dimension = embeddings.shape[1]

        index = faiss.IndexFlatIP(
            dimension
        )

        index.add(embeddings)

        index_path = self.get_index_path(
            pdf_id
        )

        faiss.write_index(
            index,
            index_path
        )

        self.save_metadata(
            pdf_id,
            metadata
        )

        self.index_cache[pdf_id] = index

        return True


    # ======================================================
    # Load Index
    # ======================================================

    def load_index(
        self,
        pdf_id
    ):

        if pdf_id in self.index_cache:
            return self.index_cache[pdf_id]

        path = self.get_index_path(
            pdf_id
        )

        if not os.path.exists(path):
            return None

        index = faiss.read_index(path)

        self.index_cache[pdf_id] = index

        return index


    # ======================================================
    # Check Index Exists
    # ======================================================

    def index_exists(
        self,
        pdf_id
    ):

        return os.path.exists(
            self.get_index_path(pdf_id)
        )


    # ======================================================
    # Delete Index
    # ======================================================

    def delete_index(
        self,
        pdf_id
    ):

        index_path = self.get_index_path(
            pdf_id
        )

        metadata_path = self.get_metadata_path(
            pdf_id
        )

        if os.path.exists(index_path):
            os.remove(index_path)

        if os.path.exists(metadata_path):
            os.remove(metadata_path)

        self.remove_pdf_cache(
            pdf_id
        )

        return True


    # ======================================================
    # Search FAISS Index
    # ======================================================

    def search(
        self,
        pdf_id,
        query,
        top_k=5
    ):

        if not query.strip():
            return []

        index = self.load_index(
            pdf_id
        )

        if index is None:
            return []

        metadata = self.load_metadata(
            pdf_id
        )

        if len(metadata) == 0:
            return []

        try:

            query_vector = create_embedding(
                query
            )

        except Exception as e:

            raise Exception(
                f"Query Embedding Error: {e}"
            )

        query_vector = np.expand_dims(
            query_vector,
            axis=0
        ).astype(np.float32)

        faiss.normalize_L2(
            query_vector
        )

        top_k = min(
            top_k,
            index.ntotal
        )

        scores, ids = index.search(
            query_vector,
            top_k
        )
        print("\n========== FAISS SEARCH ==========")
        print("PDF ID:", pdf_id)
        print("Question:", query)
        print("Scores:", scores)
        print("IDs:", ids)

        results = []

        for idx, score in zip(
            ids[0],
            scores[0]
        ):

            if idx < 0:
                continue

            if idx >= len(metadata):
                continue

            chunk = metadata[idx]

            results.append({

                "page_number":
                    chunk["page_number"],

                "chunk_number":
                    chunk["chunk_number"],

                "score":
                    float(score),

                "text":
                    chunk["text"]

            })
            print("Results Found:", len(results))

            for r in results:
                print(
                    "Page:",
                    r["page_number"],
                    "Chunk:",
                    r["chunk_number"],
                    "Score:",
                    r["score"]
                )

            print("==================================\n")

        return results


    # ======================================================
    # Search With Threshold
    # ======================================================

    def search_with_threshold(
        self,
        pdf_id,
        query,
        top_k=5,
        threshold=0.15
    ):

        results = self.search(
            pdf_id,
            query,
            top_k
        )

        filtered = []

        for item in results:

            if item["score"] >= threshold:
                filtered.append(item)

        return filtered

        # ======================================================
    # Get Context for LLM
    # ======================================================

    def get_context_for_llm(
        self,
        pdf_id,
        query,
        top_k=5
    ):

        chunks = self.search_with_threshold(
            pdf_id,
            query,
            top_k
        )

        if len(chunks) == 0:
            return "", []

        context = ""

        citations = []

        for chunk in chunks:

            context += (
                f"\n\n"
                f"[Page {chunk['page_number']} "
                f"Chunk {chunk['chunk_number']}]\n"
                f"{chunk['text']}"
            )

            citations.append({

                "page_number":
                    chunk["page_number"],

                "chunk_number":
                    chunk["chunk_number"],

                "text":
                    chunk["text"]

            })

        return context, citations


    # ======================================================
    # Statistics
    # ======================================================

    def get_statistics(
        self,
        pdf_id
    ):

        index = self.load_index(pdf_id)

        metadata = self.load_metadata(pdf_id)

        if index is None:
            return None

        return {

            "pdf_id": pdf_id,

            "vectors": index.ntotal,

            "dimension": index.d,

            "chunks": len(metadata)

        }


    # ======================================================
    # Rebuild Index
    # ======================================================

    def rebuild_index(
        self,
        pdf_id,
        chunks
    ):

        self.delete_index(pdf_id)

        self.build_index(
            pdf_id,
            chunks
        )

        return True


# ==========================================================
# Global FAISS Manager
# ==========================================================

faiss_manager = FAISSManager()


# ==========================================================
# Helper Functions
# ==========================================================

def build_pdf_index(
    pdf_id,
    chunks
):

    return faiss_manager.build_index(
        pdf_id,
        chunks
    )


def search_pdf(
    pdf_id,
    query,
    top_k=5
):

    return faiss_manager.search(
        pdf_id,
        query,
        top_k
    )


def search_pdf_context(
    pdf_id,
    query,
    top_k=5
):

    return faiss_manager.get_context_for_llm(
        pdf_id,
        query,
        top_k
    )


def delete_pdf_index(
    pdf_id
):

    return faiss_manager.delete_index(
        pdf_id
    )


def rebuild_pdf_index(
    pdf_id,
    chunks
):

    return faiss_manager.rebuild_index(
        pdf_id,
        chunks
    )


def index_statistics(
    pdf_id
):

    return faiss_manager.get_statistics(
        pdf_id
    )