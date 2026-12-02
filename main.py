import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from catalog import find_product
from llm import answer_question, extract_quantity

app = FastAPI()


class AskRequest(BaseModel):
    article: str
    question: str
    quantity: int | None = Field(default=None, gt=0)


@app.get("/products/{article}")
def get_product(article: str):
    product = find_product(article)

    if product is None:
        raise HTTPException(status_code=404, detail="Article not found in the catalog.")

    return product


@app.post("/ask")
def ask(request: AskRequest):
    product = get_product(request.article)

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