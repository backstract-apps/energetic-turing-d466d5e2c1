

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-127675554cbf4a1db5b2d77d5b17ef9e-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY3NjY3MTEsInAiOnsicm9hIjp7Im5zIjpbIjAyMTI4MTI5LWI5MzUtNGMyNC1iNjEyLWYzNzAwNjE5YjBkYyJdfSwicnciOnsibnMiOlsiMDIxMjgxMjktYjkzNS00YzI0LWI2MTItZjM3MDA2MTliMGRjIl19fSwicmlkIjoiNmU3ZTdiNTctNWM5Yi00YjI1LWIxZWYtYjdjNzg3N2YzZTA5In0.uoN91sMc0SxG3pKQNIEaffsCuaxmGagg_MWj4QDppC2VSGBy3JOfxNn5awZpVEBaQ2dtHiNHQBffSPjGs-SnDA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

