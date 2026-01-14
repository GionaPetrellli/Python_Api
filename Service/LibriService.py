from Repository.databaseConnection import *
from Main import *
from Model.ListaLibri import Libri


def prendiLibri(db):
    return db.query(Libri).all()


def aggiungiLibro(db, nome, autore):
    nuovo = Libri(nome=nome, autore=autore)
    db.add(nuovo)
    db.commit()
    db.refresh(nuovo)
    return nuovo


def eliminaLibro(db, id):
    libro = db.get(Libri, id)
    db.delete(libro)
    db.commit()
    return "eliminato!"


def aggiornaLibro(db, id, nome, autore):
    libro = db.get(Libri, id)
    if libro is None:
        return "il libro non esiste nel db"

    else:
        libro.nome = nome
        libro.autore = autore
        db.commit()
        db.refresh(libro)
        return f"Hai cambaito nome: {libro.nome}"
