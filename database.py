

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-88657c6c39254bf18b7d584cb387be69-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzYxNjYyMzQsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ4YmMxLWM3MDEtNzAwNi05ZDMzLWNhOTJhZWU3ODBmOSJdfSwicnciOnsibnMiOlsiMDE5ZDhiYzEtYzcwMS03MDA2LTlkMzMtY2E5MmFlZTc4MGY5Il19fSwicmlkIjoiODY5Y2NiY2EtZmQyZS00ZDExLThmYjAtYjY0YTQzMmE0YWQzIn0.LQzvpFUOo_ZwJ3EpvAPasTDYcBrQXRh2K4rL2Z3DPvNclIcP1KxyAxssBvzOrILB8wyY5PYQ4w07bIgK2dIbDA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

