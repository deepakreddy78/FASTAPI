from fastapi import FastAPI, HTTPException
from app.db import Post ,get_async_session ,create_db_and_tables

app = FastAPI()

text_post = {
    1: {"title": "first title", "content": "first content"},
    2: {"title": "second title", "content": "second content"},
    3: {"title": "third title", "content": "third content"},
    4: {"title": "fourth title", "content": "fourth content"},
    5: {"title": "fifth title", "content": "fifth content"},
    6: {"title": "sixth title", "content": "sixth content"},
    7: {"title": "seventh title", "content": "seventh content"},
    8: {"title": "eighth title", "content": "eighth content"},
    9: {"title": "ninth title", "content": "ninth content"},
    10: {"title": "tenth title", "content": "tenth content"}
}
@app.get("/posts")
def get_all_posts(limit:int):
    if limit:
        return dict(list(text_post.items())[:limit])
    return text_post

@app.get("/posts/{id}")
def get_post_by_id(id:int):
    if id not in text_post:
        raise HTTPException(status_code=404,details="Post not found")

    return text_post.get(id)