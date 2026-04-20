from django.core.management.base import BaseCommand
from datasets import load_dataset
from assistant.models import LegalJudgment  # Ensure this matches your model name
from langchain_huggingface import HuggingFaceEmbeddings # Swapped
import os

class Command(BaseCommand):
    help = 'Ingests NyayaRAG data into the local DB using local embeddings'

    def handle(self, *args, **options):
        self.stdout.write("Fetching NyayaRAG dataset...")
        dataset = load_dataset("L-NLProc/NyayaRAG", split="train", streaming=True)
        
        # This runs on your local machine/GPU for FREE
        embedder = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
        
        count = 0
        for entry in dataset:
            count = 0
        for entry in dataset:
            if count >= 100: break 
            
            # Use .get() to avoid KeyErrors, or use a default index if case_id is missing
            case_identifier = entry.get('case_id') or entry.get('id') or f"idx_{count}"
            
            if not LegalJudgment.objects.filter(case_id=case_identifier).exists():
                # Extract facts - check if the key is 'facts' or 'text'
                fact_content = entry.get('facts') or entry.get('text', '')
                
                # Generate Embedding (384 dims for all-MiniLM-L6-v2)
                vector = embedder.embed_query(fact_content)
                
                LegalJudgment.objects.create(
                    case_id=case_identifier,
                    facts=fact_content,
                    statutes=str(entry.get('statutes', '')),
                    verdict=entry.get('verdict', 0),
                    embedding=vector
                )
                count += 1
                if count % 10 == 0:
                    self.stdout.write(f"Ingested {count} cases...")

        self.stdout.write(self.style.SUCCESS(f'Successfully loaded {count} cases!'))