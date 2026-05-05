

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-f7d4480732d54720b6fcaa604e9ac96f-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzc5NTkzMjIsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRmNmEyLTM5MDEtN2M3OS1iZmE2LTgxYWY4OTBhODkzMCJdfSwicnciOnsibnMiOlsiMDE5ZGY2YTItMzkwMS03Yzc5LWJmYTYtODFhZjg5MGE4OTMwIl19fSwicmlkIjoiZmE0MTRlOGEtOTFjMy00ZDViLWJjZWMtNzhiNTQ0MTU2ZWFjIn0.Pcuer_M0L1YaO4dudM5J2gHKVk4I1mKPtcjy0ZSTBszFbTOXYaaDucXGhMY2tldyM_vRC-NJqqP97QVqLicPDw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

