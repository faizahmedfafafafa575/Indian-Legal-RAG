from django.shortcuts import render
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage
from .services import search_similar_cases

def legal_dashboard(request):
    analysis = None
    query = ""
    if request.method == "POST":
        query = request.POST.get('case_facts')
        similar_cases = search_similar_cases(query)
        
        context_text = "\n\n".join([
            f"Facts: {c.facts}\nVerdict: {'Accepted' if c.verdict == 1 else 'Dismissed'}"
            for c in similar_cases
        ])
        
        # Using Groq's Llama 3 model
        llm = ChatGroq(model_name="llama-3.3-70b-versatile", temperature=0)
        
        messages = [
            SystemMessage(content="You are an Indian Legal Forensic Expert. Analyze the new case facts using the provided past case context."),
            HumanMessage(content=f"Context:\n{context_text}\n\nNew Facts:\n{query}")
        ]
        
        response = llm.invoke(messages)
        analysis = response.content

    return render(request, 'assistant/dashboard.html', {'analysis': analysis, 'query': query})