from fastapi import FastAPI
from database import engine
from models import Base
from agent import build_graph

app = FastAPI()

Base.metadata.create_all(bind=engine)

graph = build_graph()

@app.post("/chat")
def chat(input: str):
    return graph.invoke({"input": input})