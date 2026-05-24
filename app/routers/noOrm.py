@app.get('/') # Decorater
async def root():
    cursor.execute('SELECT * FROM post')
    data = cursor.fetchall()
    return {'message':data}


@app.get('/posts')
async def get_post():
    return {'data':"This is your posts"}

@app.post('/posts',status_code=status.HTTP_201_CREATED)
async def create_post(post:PostCreate):
    cursor.execute(" INSERT INTO post(title,content,publised) VALUES(%s,%s,%s) RETURNING *",(post.title,post.content,post.publised))
    new_post = cursor.fetchone()
    conn.commit()
    return {"data":new_post}


# static roue first
@app.get("/posts/latest")
async def get_latest():
    data = my_data[len(my_data)-1]
    return {"data":data}

# dynamic route second
@app.get("/posts/{id}")
async def get_data(id:str,response:Response):
    cursor.execute("SELECT * FROM post WHERE id = %s",((id)))
    data = cursor.fetchone()
    if data:
        return {"data":data}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"data with id : {id} is not found")

@app.delete("/posts/{id}",status_code=status.HTTP_204_NO_CONTENT)
async def delete(id:str,response:Response):
    cursor.execute("DELETE FROM post WHERE id = %s RETURNING *",(id))
    deleted_post = cursor.fetchone()
    conn.commit()
    if deleted_post:
        return Response(status_code=status.HTTP_204_NO_CONTENT)    
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"data with id : {id} is not found")



@app.put("/posts/{id}")
def update(id:str,post:PostCreate,response:Response):
    cursor.execute("UPDATE post SET title = %s, content = %s, publised = %s WHERE id = %s RETURNING *",(post.title,post.content,post.publised,id))
    data = cursor.fetchone()
    conn.commit()
    if data:
        return data
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"data with id : {id} is not found")


