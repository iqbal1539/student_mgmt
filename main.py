from database import Base, engine
from fastapi import FastAPI
from model.book import Book
Base.metadata.create_all(bind=engine)
app=FastAPI(title="Book management")