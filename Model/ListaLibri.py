from Repository import *
from Service import *
from Main import *
from sqlalchemy import Column, Integer, String
from Repository.databaseConnection import Base


class Libri(Base):
    __tablename__ = "libri"
    id = Column(Integer, primary_key=True)
    nome = Column(String)
    autore = Column(String)
