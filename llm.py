import json

import httpx

LM_STUDIO_URL = "http://127.0.0.1:1234/v1/chat/completions"
MODEL_ID = "qwen2.5-vl-3b-instruct"


def ask_model(messages: list[dict[str, str]]) -> str:
    response = httpx.post(
        LM_STUDIO_URL,
        json={
            "model": MODEL_ID,
            "stream": False,
            "messages": messages,
        },
        timeout=190.0,
    )
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"]


def extract_quantity(question: str) -> int | None:
    result = ask_model([
        {
            "role": "system",
            "content": (
                "Определи, спрашивает ли пользователь, хватит ли товара "
                "на заказ с указанным количеством штук. Если да, верни "
                "только целое положительное количество цифрами. "
                "Для обычного вопроса об остатке или характеристиках верни NONE. "
                "Размеры, цены и цифры в артикулах не считаются количеством. "
                "Если указано несколько вариантов количества, верни NONE."
            ),
        },
        {"role": "user", "content": question},
    ]).strip()

    if result.isascii() and result.isdecimal() and len(result) <= 9:
        quantity = int(result)
        if quantity > 0:
            return quantity

    return None


def answer_question(question: str, product: dict) -> str:
    product_json = json.dumps(product, ensure_ascii=False)

    return ask_model([
        {
            "role": "system",
            "content": (
                "Ты помощник по каталогу. Отвечай кратко и по-русски. "
                "Используй данные карточки. Если нужных данных нет, скажи об этом. "
                "Поле stock — остаток в штуках."
            ),
        },
        {
            "role": "user",
            "content": f"Карточка товара:\n{product_json}\n\nВопрос: {question}",
        },
    ])