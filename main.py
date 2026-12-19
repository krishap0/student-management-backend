from fastapi import FastAPI , HTTPException
import psycopg2
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Use ["*"] to allow all origins (dev only)
    allow_credentials=False,
    allow_methods=["*"],    # Allows all HTTP methods (GET, POST, PUT, DELETE, etc.)
    allow_headers=["*"],    # Allows all headers
)

# connection = psycopg2.connect(
#     host = 'localhost',
#     port = '5433',
#     database = 'postgres',
#     user = 'postgres',
#     password = 'krisha0709'
# )

connection=psycopg2.connect(os.getenv('DATABASE_URL'))
# @app.get('/users')
# def get_users():
#     return {'message': 'This endpoint will return a list of users'}
class Student(BaseModel):
    id:int = None 
    name: str = None
    course: str = None

#get all students
@app.get('/students')
def get_all_students():
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM students')
    rows = cursor.fetchall()
   # print(rows) #[(102, 'Elon', 'React'), (101, 'Steve Jobs', 'AI')]
    result =[]
    for row in rows:
        result.append({
            'id':row[0],
            'name':row[1],
            'course':row[2]
        })
    cursor.close()
    return result

@app.get('/students/{id}')
def get_single_student(id:int):
    try:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM students WHERE id=%s",(id,))
        row = cursor.fetchone()
        cursor.close()
        return {
            'id':row[0],
            'name':row[1],
            'branch':row[2]
        }
    except:
        raise HTTPException(status_code = 404, detail= 'Id Not Found')

# Create Student Record
@app.post('/students')
def create_student_record(student:Student):
    # print(student.id,student.name,student.course)
    try:
        cursor=connection.cursor()
        cursor.execute('INSERT INTO students VALUES (%s,%s,%s)',(student.id,student.name,student.course))
        connection.commit()
        cursor.close()
        raise HTTPException(status_code=201, detail='Student Record Successfully Created')
    except psycopg2.IntegrityError:
        connection.rollback()
        cursor.close()
        raise HTTPException(status_code=400,detail='Student Id Already Exist')

# Update Student Record
@app.put('/students/{id}')
def update_student_record(id:int, student:Student):
    try:
        cursor = connection.cursor()
        cursor.execute('UPDATE students SET id=%s , name=%s,course=%s WHERE id=%s',(student.id,student.name,student.course,id))
        if(cursor.rowcount==0):
            cursor.close()
            raise HTTPException(status_code=404,detail='Id does not Exist')
        connection.commit()
        cursor.close()
        raise HTTPException(status_code=200,detail='Recoed Updated Successfully')
    except psycopg2.IntegrityError:
        cursor.close()
        raise HTTPException(status_code=400,detail='New Id Already Exist')

# Partial Update 
@app.patch('/students/{id}')
def partial_update(id:int,student:Student):
    cursor = connection.cursor()
    if(student.id != None):
        cursor.execute('UPDATE students SET id=%s WHERE id=%s',(student.id,id))
    if(student.name != None):
        cursor.execute('UPDATE students SET name=%s WHERE id=%s',(student.name,id))    
    if(student.course != None):
        cursor.execute('UPDATE students SET course=%s WHERE id=%s',(student.course,id))
    if(cursor.rowcount==0):
            cursor.close()
            raise HTTPException(status_code=404,detail='Invalid Id')
    connection.commit()
    cursor.close()
    raise HTTPException(status_code=200,detail='Record Updated Successfully')

# Deleting Record
@app.delete('/students/{id}')
def delete_student_record(id:int):
    cursor = connection.cursor()
    cursor.execute('DELETE FROM students WHERE id=%s',(id,))
    if(cursor.rowcount==0):
        cursor.close()
        raise HTTPException(status_code=404,detail='Id does not Exist')
    connection.commit()
    cursor.close()
    raise HTTPException(status_code=200,detail='Record Deleted Successfully')