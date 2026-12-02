import httpx
from fastapi import FastAPI, HTTPException, Query, Depends
from sqlalchemy.orm import Session
from db import get_session
from pydantic import BaseModel, Field

from catalog import find_product, search_products
from llm import answer_question, extract_quantity

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_methods=["*"],
    allow_headers=["*"]
)


class AskRequest(BaseModel):
    article: str
    question: str
    quantity: int | None = Field(default=None, gt=0)

@app.get("/products")
def list_products(
    q:str = Query("", max_length=100), 
    limit:int = Query(20, ge=1, le=100),
    offset:int = Query(0, ge=0),
    session: Session = Depends(get_session)
    ):
    return search_products(session, q, limit, offset)
   
@app.get("/products/{article}")
def get_product(article: str , session: Session = Depends(get_session)):
    product = find_product(session,article)

    if product is None:
        raise HTTPException(status_code=404, detail="Article not found in the catalog.")

    return product


@app.post("/ask")
def ask(request: AskRequest, session: Session = Depends(get_session)):
    product = get_product(request.article, session)

    try:
        quantity = request.quantity

        if quantity is None:
            quantity = extract_quantity(request.question)

        if quantity is not None:
            shortage = max(quantity - product["stock"], 0)
            return {
                "product": product,
                "requested_quantity": quantity,
                "can_fulfill": shortage == 0,
                "shortage": shortage,
            }

        answer = answer_question(request.question, product)
    except httpx.HTTPError as error:
        raise HTTPException(
            status_code=503,
            detail="Не удалось получить ответ от LM Studio.",
        ) from error

    return {"answer": answer, "product": product}