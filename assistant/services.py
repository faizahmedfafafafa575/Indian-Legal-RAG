import numpy as np
from .models import LegalJudgment
from langchain_huggingface import HuggingFaceEmbeddings

def search_similar_cases(query_text, top_k=3):
    embedder = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    query_vector = np.array(embedder.embed_query(query_text))
    
    all_cases = LegalJudgment.objects.all()
    results = []

    for case in all_cases:
        # Manually calculate cosine similarity
        case_vector = np.array(case.embedding)
        # Cosine Similarity formula: (A . B) / (||A|| * ||B||)
        similarity = np.dot(query_vector, case_vector) / (np.linalg.norm(query_vector) * np.linalg.norm(case_vector))
        results.append((similarity, case))

    # Sort by highest similarity
    results.sort(key=lambda x: x[0], reverse=True)
    return [item[1] for item in results[:top_k]]