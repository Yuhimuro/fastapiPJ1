from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()

#создание класса
class Post(BaseModel):
    id: int
    name: str
    username: str
    age: int


# @app.get("/")
#def home() ->dict[str, str]:
#    return {"message": "Hello World"}


#список пост
posts = [
    {'id': 1, 'name': 'User1', 'username': 'User1', 'age': 25},
    {'id': 2, 'name': 'User2', 'username': 'User2', 'age': 25},
    {'id': 3, 'name': 'User3', 'username': 'User3', 'age': 25},
]

# 1 variant

# @app.get("/items")
#def items() -> List[Post]:
#    post_objects = []
#    for post in posts:
#        post_objects.append(Post(id=post['id'], name=post['name'], username=post['username'], age=post['age']))
#    return post_objects


# 2 variant easier
@app.get("/items")
def items() -> List[Post]:
    return [Post(**post) for post in posts]

#приравнение юсер айди к целому числу и указанию id == user_id
@app.get("/items/{user_id}")
def items(user_id: int) -> dict:
    for post in posts:
        if post['id'] == user_id:
            return post
# код об ошибке если не найдено
    raise HTTPException(status_code=404, detail="ID ne naiden")

