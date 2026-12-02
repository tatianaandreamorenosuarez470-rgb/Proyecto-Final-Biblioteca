#Validaciones
TIPOS_PERMITIDOS = {"notitaalmargen"}
MAX_TITULO = 120
MAX_CONTENIDO = 5000


def validar_slot(titulo: str, contenido: str, tipo: str = "notitaalmargen") -> tuple[bool, str, dict]:
    if not isinstance(titulo, str) or not titulo.strip():
        return False, "El título no puede estar vacío ni contener solo espacios.", {}

    titulo_limpio = titulo.strip()
    if len(titulo_limpio) > MAX_TITULO:
        return False, f"El título supera el límite de {MAX_TITULO} caracteres.", {}
   
    if not isinstance(contenido, str) or not contenido.strip():
        return False, "El contenido no puede estar vacío ni contener solo espacios.", {}

    contenido_limpio = contenido.strip()
    if len(contenido_limpio) > MAX_CONTENIDO:
        return False, f"El contenido supera el límite de {MAX_CONTENIDO} caracteres.", {}

    if not isinstance(tipo, str) or tipo not in TIPOS_PERMITIDOS:
        permitidos = ", ".join(sorted(TIPOS_PERMITIDOS))
        return False, f"Tipo de slot no válido '{tipo}'. Tipos permitidos: {permitidos}.", {}

    datos_limpios = {
        "titulo": titulo_limpio,
        "contenido": contenido_limpio,
        "tipo": tipo,
    }
    return True, "", datos_limpios