from fastapi import APIRouter
from app.services.embeddings import get_embedding
from app.vector_store.faiss_index import search
from app.services.llm import generate_answer

router = APIRouter()

@router.post("/ask")
def ask_question(question: str):
    q_embedding = get_embedding(question)
    relevant_docs = search(q_embedding)
    context = " ".join(relevant_docs)
    answer = generate_answer(context, question)
    return {"answer": answer}
