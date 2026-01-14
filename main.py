from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()

#создание класса
class User(BaseModel):
    id: int
    name: str
    username: str
    age: int

class UserCreate(BaseModel):
    name: str
    username: str
    age: int

class UserEdit(BaseModel):
    name: str
    username: str
    age: int

# @app.get("/")
#def home() ->dict[str, str]:
#    return {"message": "Hello World"}


#список пост
lists = [
    {'id': 1, 'name': 'User1', 'username': 'User1', 'age': 25},
    {'id': 2, 'name': 'User2', 'username': 'User2', 'age': 22},
    {'id': 3, 'name': 'User3', 'username': 'User3', 'age': 21},
]

# 1 variant

# @app.get("/items")
#def items() -> List[Post]:
#    post_objects = []
#    for post in posts:
#        post_objects.append(Post(id=post['id'], name=post['name'], username=post['username'], age=post['age']))
#    return post_objects


# 2 variant easier
#@app.get("/items")
#def items() -> List[User]:
#    return [User(**pipl) for pipl in lists]

#функция добавления id
@app.post("/items/add")
async def add_item(pipl: UserCreate) -> User:
    new_user_id = len(lists) + 1
    new_user = ({'id': new_user_id, 'name': pipl.name, 'username': pipl.username, 'age': pipl.age})
    lists.append(new_user)

    return User(**new_user)


#функция поиска id
@app.get("/items/{user_id}")
def items(user_id: int) -> User:
    for pipl in lists:
        if pipl['id'] == user_id:
            return User(**pipl)
# код об ошибке если не найдено
    raise HTTPException(status_code=404, detail="ID ne naiden")

#функция изменения id
@app.put("/items/edit/{user_id}")
async def edit_item(user_id: int, user_data: UserEdit) -> User:
    for pipl in lists:
        if pipl['id'] == user_id:
            pipl['name'] = user_data.name
            pipl['username'] = user_data.username
            pipl['age'] = user_data.age
            return User(**pipl)
    raise HTTPException(status_code=404, detail="ID ne naiden")


#функция удаления id
@app.delete("/items/delete/{user_id}")
async def delete_item(user_id: int) -> User:
    for pipl in lists:
        if pipl['id'] == user_id:
            return User(**pipl)
    raise HTTPException(status_code=404, detail="ID ne naiden")