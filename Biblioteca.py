#Biblioteca 
import json
import uuid
from datetime import datetime
from pathlib import Path

ARCHIVO = Path("bibliotecaDusu.json")


def guardarC(notas):
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(notas, f, indent=2, ensure_ascii=False)


def leer():
    if not ARCHIVO.exists():
        return []
    texto = ARCHIVO.read_text(encoding="utf-8").strip()
    if not texto:
        return []
    try:
        datos = json.loads(texto)
    except json.JSONDecodeError:
        return []
    return datos if isinstance(datos, list) else []


def crear(titulo, contenido, tipo="notitaalmargen"):
    lista = leer()
    nota = {
        "id": str(uuid.uuid4()),
        "titulo": titulo,
        "contenido": contenido,
        "tipo": tipo,
        "fecha": datetime.now().isoformat(),
    }
    lista.append(nota)
    guardarC(lista)
    return nota

def borrar(id_NotaE):
    lista=listar()
    
    for nota in lista:
        if nota["id"] == id_NotaE:
            lista.remove(nota)
            guardarC(lista)
            return nota

    return None


def listar():
    return leer()
