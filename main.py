from fastapi import FastAPI, HTTPException

app = FastAPI()


@app.get("/")
def home() ->dict[str, str]:
    return {"message": "Hello World"}

@app.get("/contacts")
def contacts() -> int:
    return 69



posts = [
    {'id': 1, 'title': 'Hello1', 'body': 'Hello World!'},
]

@app.get("/items")
async def items() -> list:
    return posts

@app.get("/items/{id}")
async def items(id: int) -> dict:
    for post in posts:
        if post['id'] == id:
            return post

    raise HTTPException(status_code=404, detail="Niche ne nashli brat")