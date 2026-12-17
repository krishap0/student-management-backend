from fastapi import FastAPI
import psycopg2

app = FastAPI()

connection = psycopg2.connect(
    host = 'localhost',
    port = '5433',
    database = 'postgres',
    user = 'postgres',
    password = 'krisha0709'
)

# @app.get('/users')
# def get_users():
#     return {'message': 'This endpoint will return a list of users'}

#get all students
@app.get('/students')
def get_all_students():
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM students')
    rows = cursor.fetchall()
    print(rows) #[(102, 'Elon', 'React'), (101, 'Steve Jobs', 'AI')]
    result =[]
    for row in rows:
        result.append({
            'id':row[0],
            'name':row[1],
            'branch':row[2]
        })
    return result
