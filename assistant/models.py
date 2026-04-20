from django.db import models
from pgvector.django import VectorField

class LegalJudgment(models.Model):
    case_id = models.CharField(max_length=100, unique=True)
    facts = models.TextField()
    statutes = models.TextField()
    verdict = models.IntegerField()  # 0: Rejected, 1: Accepted
    
    # This stores the vector (usually 1536 dims for OpenAI or 768 for BERT)
    embedding = VectorField(dimensions=384) 

    def __str__(self):
        return f"Case {self.case_id}"

class CaseJudgment(models.Model):
    case_id = models.CharField(max_length=50, unique=True)
    facts = models.TextField()
    statutes = models.TextField(null=True, blank=True)
    verdict = models.IntegerField(help_text="0 for Dismissed, 1 for Accepted")
    
    # 1536 is the standard dimension for OpenAI text-embedding-3-small
    # If using local BERT, it might be 768 or 1024.
    embedding = VectorField(dimensions=1536) 

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Case {self.case_id} - {'Accepted' if self.verdict == 1 else 'Dismissed'}"