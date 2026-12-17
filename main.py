from fastapi import FastAPI

app = FastAPI()

@app.get('/users')
def get_users():
    return {'message': 'This endpoint will return a list of users'}