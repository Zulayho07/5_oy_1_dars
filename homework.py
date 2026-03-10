from fastapi import FastAPI, HTTPException
import uvicorn

app = FastAPI()

users = [
    {
        "id": 1,
        "name": "Ali Valiyev",
        "age": 23,
        "address": "Toshkent",
        "grade": 85
    },
    {
        "id": 2,
        "name": "Vali Aliyev",
        "age": 21,
        "address": "Samarqand",
        "grade": 90
    },
    {
        "id": 3,
        "name": "Hasan Karimov",
        "age": 24,
        "address": "Buxoro",
        "grade": 78
    },
    {
        "id": 4,
        "name": "Husan Rahimov",
        "age": 22,
        "address": "Farg‘ona",
        "grade": 88
    },
    {
        "id": 5,
        "name": "Dilshod Tursunov",
        "age": 25,
        "address": "Andijon",
        "grade": 92
    }
]


@app.get("/")
def hello() -> dict:
    return {'message': 'Hello world'}


@app.get("/users/")
def get_users() -> list[dict]:
    return users


@app.get('/users/{user_id}/')
def get_grade(user_id: int):
    for user in users:
        if user.get("user_id") == user_id:
            return user.get('grade')
    raise HTTPException(status_code=404, detail="User not found")


@app.get('/users/{user_address}/')
def get_user(user_address: str) -> dict:
    for user in users:
        if user.get("address") == user_address:
            return user
    raise HTTPException(status_code=404, detail="User not found")


if __name__ == "__main__":
    uvicorn.run(app, reload=True)
