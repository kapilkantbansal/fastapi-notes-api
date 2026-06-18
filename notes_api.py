from fastapi import FastAPI
from pydantic import BaseModel
import json

app=FastAPI()

class Note(BaseModel):
    title:str
    content:str

notes=[]

@app.get("/notes")
def get_notes():
    return notes

@app.post("/notes")
def create_notes(note:Note):
    notes.append(note)
    return{"notes":note}

@app.get("/notes/{notes_id}")
def notes_id(notes_id:int):
    return notes[notes_id]

@app.put("/notes/{notes_id}")
def update_notes(notes_id:int,note:Note):
    notes[notes_id]=note
    return notes[notes_id]

@app.delete("/notes/{notes_id}")
def delete_notes(notes_id:int):
    notes.pop(notes_id)
    return{"deleted_id":notes_id}