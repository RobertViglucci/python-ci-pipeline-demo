from fastapi import FastAPI

app = FastAPI()


def add_numbers(a, b):
    return a + b


@app.get("/add")
def add(a: int, b: int):
    return {"result": add_numbers(a, b)}
