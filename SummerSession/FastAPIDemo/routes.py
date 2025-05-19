from fastapi import FastAPI, HTTPException
from schemas import Todo
import asyncio

app = FastAPI()

todos = [
    Todo(id=1, title='Go to work'),
    Todo(id=2, title='Answer phone calls'),
    Todo(id=3, title='Clock in kids'),
    Todo(id=4, title='Eat my food'),
    Todo(id=5, title='Talk to my coworkers')
]

# @app.get('/')
# async def read_root():
#     return {'message':'Hello World!'}

@app.get('/home')
async def home():
    return {'message':'This is homepage'}

@app.get('/todos/')
async def get_todos():
    return {'todos':todos}

@app.get('/todo/{todo_id}')
async def get_todo(todo_id: int):
    for todo in todos:
        if todo.id == todo_id:
            return {'todo':todo}
    # return {'message':f'To Do with id {todo_id} not found'}
    raise HTTPException(status_code=404, detail="Todo not found")

@app.post('/todos/')
async def new_todo(todo: Todo):
    await asyncio.sleep(1)
    todos.append(todo)
    return {'status': 'created', 'todo':todo}

@app.put('/todos/')
async def update_todo(todo_id: int, updated_todo: Todo):
    for index, todo in enumerate(todos):
        if todo.id == todo_id:
            todos[index] = updated_todo
            return {'status':'updated', 'todo':updated_todo}
        
    return HTTPException(status_code=404, detail='Todo not found')

@app.delete('/todos/{todo_id}')
async def delete_todo(todo_id: int):
    for index, todo in enumerate(todos):
        if todo.id == todo_id:
            deleted = todos.pop(index)
            return {'status':'deleted', 'todo':deleted}
        
    return HTTPException(status_code=404, detail='Todo not found')

@app.get('/delayed')
async def delayed():
    await asyncio.sleep(3)
    return {'message':'Took 3 seconds'}