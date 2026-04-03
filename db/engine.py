from sqlalchemy import create_engine

engine =  create_engine("sqlite:///./finance.db", connect_args={"check_same_thread": False})

conn = engine.connect()

