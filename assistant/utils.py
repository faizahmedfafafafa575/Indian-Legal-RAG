from pgvector.django import CosineDistance
from .models import LegalJudgment

def get_relevant_context(query_vector, top_k=3):
    return LegalJudgment.objects.order_by(
        CosineDistance('embedding', query_vector)
    )[:top_k]