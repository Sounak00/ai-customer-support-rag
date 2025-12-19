# from fastapi import FastAPI, Depends
# from sqlalchemy.orm import Session
# from app.database import SessionLocal, engine
# from app import models
# from app.schemas import ChatRequest, ChatResponse
# from app.crud import save_message
# from app.rag.vector_store import VectorStore
# from app.rag.retriever import retrieve
# from app.rag.prompt_builder import build_prompt
# from app.llm import generate_answer

# models.Base.metadata.create_all(bind=engine)

# app = FastAPI()

# vector_store = VectorStore("data/faqs.csv")

# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

# @app.post("/chat", response_model=ChatResponse)
# def chat(req: ChatRequest, db: Session = Depends(get_db)):
#     retrieved_docs = retrieve(vector_store, req.message)

#     context = "\n".join(
#         [f"Q: {d['question']}\nA: {d['answer']}" for d in retrieved_docs]
#     )

#     prompt = build_prompt(context, req.message)
#     reply = generate_answer(prompt)

#     session_id = 1  # simplified demo
#     save_message(db, session_id, "user", req.message)
#     save_message(db, session_id, "bot", reply)

#     return {"reply": reply}



from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from app.database import SessionLocal, engine
from app import models
from app.schemas import ChatRequest, ChatResponse
from app.crud import save_message
from app.rag.vector_store import VectorStore
from app.rag.retriever import retrieve
from app.rag.prompt_builder import build_prompt
from app.llm import generate_answer

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# ✅ ADD THIS (CORS FIX)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

vector_store = VectorStore("data/faqs.csv")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest, db: Session = Depends(get_db)):
    retrieved_docs = retrieve(vector_store, req.message)

    context = "\n".join(
        [f"Q: {d['question']}\nA: {d['answer']}" for d in retrieved_docs]
    )

    prompt = build_prompt(context, req.message)
    reply = generate_answer(prompt)

    session_id = 1  # simplified demo
    save_message(db, session_id, "user", req.message)
    save_message(db, session_id, "bot", reply)

    return {"reply": reply}
