"""
embedding.py

Creates embeddings for PDF chunks using
Sentence Transformers.

Model:
all-MiniLM-L6-v2

Embedding Size:
384
"""

from sentence_transformers import SentenceTransformer
import numpy as np

# ------------------------------------
# Load model only once
# ------------------------------------

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

# ------------------------------------
# Single Text Embedding
# ------------------------------------

def create_embedding(text):
    """
    Create embedding for a single text.

    Returns
    -------
    numpy.ndarray
    """

    embedding = model.encode(

        text,

        convert_to_numpy=True,

        normalize_embeddings=True

    )

    return embedding.astype("float32")


# ------------------------------------
# Multiple Embeddings
# ------------------------------------

def create_embeddings(texts):
    """
    Create embeddings for a list of texts.

    Parameters
    ----------

    texts : list

    Returns
    -------

    numpy.ndarray
    """

    embeddings = model.encode(

        texts,

        convert_to_numpy=True,

        normalize_embeddings=True

    )

    return embeddings.astype("float32")


# ------------------------------------
# Cosine Similarity
# ------------------------------------

def similarity(
        embedding1,
        embedding2
):
    """
    Calculate cosine similarity.
    """

    return np.dot(

        embedding1,

        embedding2

    )


# ------------------------------------
# Embedding Dimension
# ------------------------------------

def get_dimension():

    return model.get_sentence_embedding_dimension()