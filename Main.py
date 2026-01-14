from fastapi import FastAPI
from Repository.databaseConnection import Base, engine
from Repository.databaseConnection import *
from Service import LibriService

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/libri")
def vedi_libri():
    Db = db()

    risultato = LibriService.prendiLibri(Db)
    return risultato


@app.post("/inserisci")
def inserisciLibri(nome: str, autore: str):
    Db = db()
    return LibriService.aggiungiLibro(Db, nome, autore)


@app.delete("/elimina")
def eliminaLibro(id: int):
    Db = db()
    return LibriService.eliminaLibro(Db, id)


@app.put("/aggiorna/{id}")
def modificaLibro(id: int, nome: str, autore: str):
    Db = db()
    risultato = LibriService.aggiornaLibro(Db, id, nome, autore)
    return risultato


if __name__ == "__main__":
    import Main
