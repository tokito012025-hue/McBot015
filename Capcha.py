# Script creado por Toki | @Toki-2626 en youtube

import re

prohibidas = {
    "REGISTERED", "ESCRIBE", "PASSWORD", "CODIGO", "CÓDIGO", "LOGIN", "REGISTER",
    "SUCCESSFULLY", "SIGUIENTE", "INTRODUCE", "INGRESA", "PLEASE", "ENTER", "CODE",
    "WRITE", "TYPE", "CHAT", "PARA", "PODER", "ACCEDER", "CONTINUE", "VERIFICARTE",
    "NECESITAS", "WELCOME", "ALREADY", "SUCCESSFUL", "TIENES", "INTENTOS",
    "ERRONEO", "ERRÓNEO", "INCORRECTO", "INCORRECTA", "INVALIDO", "INVÁLIDO",
    "WRONG", "INCORRECT", "INVALID", "ATTEMPTS", "ATTEMPT", "TRIES", "LEFT",
}


_SIN_ACENTOS = str.maketrans("áéíóúüñ", "aeiouun")


def normalizar(texto):
    return (texto or "").lower().translate(_SIN_ACENTOS)


def limpiar(texto):
    return normalizar(re.sub(r"§.", "", texto or ""))


def es_verificado(limpio):
    limpio = normalizar(limpio)
    return ("verificado exitosamente" in limpio or "successfully verified" in limpio
            or "ya estas verificado" in limpio or "already verified" in limpio
            or ("captcha" in limpio and "correct" in limpio))


def es_codigo_erroneo(limpio):
    limpio = normalizar(limpio)
    if any(p in limpio for p in (
            "codigo erroneo", "código erróneo", "codigo incorrecto",
            "código incorrecto", "codigo invalido", "código inválido",
            "codigo equivocado", "código equivocado", "wrong code",
            "incorrect code", "invalid code", "wrong captcha",
            "incorrect captcha", "invalid captcha")):
        return True
    return "wrong" in limpio and ("code" in limpio or "captcha" in limpio)


def extraer_codigo(limpio):
    claves = ("codigo", "código", "code", "escribe", "introduce", "ingresa", "write", "enter", "type", "verific")
    if not any(p in limpio for p in claves):
        return None
    if es_codigo_erroneo(limpio):
        return None
    t = limpio.upper()
    espaciado = r"(?<![A-Z0-9])([A-Z0-9](?:[\s\-][A-Z0-9]){3,31})(?![A-Z0-9])"
    if ":" in t:
        cola = t.rsplit(":", 1)[-1]
        trozos = [re.sub(r"^[^A-Z0-9]+|[^A-Z0-9]+$", "", x) for x in cola.strip().split()]
        trozos = [x for x in trozos if x]
        if 1 < len(trozos) <= 5 and all(re.fullmatch(r"[A-Z0-9]{1,12}", x) for x in trozos) and not any(x in prohibidas for x in trozos):
            unido = "".join(trozos)
            if 4 <= len(unido) <= 32:
                return unido
        m = re.search(espaciado, cola)
        if m:
            return re.sub(r"[^A-Z0-9]", "", m.group(1))
        m = re.search(r"(?<![A-Z0-9])(?=[A-Z0-9]*\d)([A-Z0-9]{4,32})(?![A-Z0-9])", cola)
        if m:
            return m.group(1)
        for m in re.finditer(r"(?<![A-Z0-9])([A-Z0-9]{4,32})(?![A-Z0-9])", cola):
            if m.group(1) not in prohibidas:
                return m.group(1)
        return None
    if not any(p in limpio for p in ("codigo", "código", "code")):
        return None
    m = re.search(espaciado, t)
    if m:
        return re.sub(r"[^A-Z0-9]", "", m.group(1))
    m = re.search(r"(?<![A-Z0-9])(?=[A-Z0-9]*\d)([A-Z0-9]{4,32})(?![A-Z0-9])", t)
    if m:
        return m.group(1)
    for m in re.finditer(r"(?<![A-Z0-9])([A-Z0-9]{4,32})(?![A-Z0-9])", t):
        if m.group(1) not in prohibidas:
            return m.group(1)
    return None


def extraer_mate(limpio):
    texto = normalizar(limpio).replace("×", "x").replace("÷", "/")
    if not any(p in texto for p in ("resuelve", "resolver", "cuanto es", "[sky]")):
        return None
    m = re.search(r"(?:resuelve|resolver|cuanto es|\[sky\])[^\d]{0,24}(-?\d{1,4})\s*([+\-*/x])\s*(-?\d{1,4})", texto)
    if m is None:
        return None
    a = int(m.group(1))
    op = m.group(2)
    b = int(m.group(3))
    if op == "+":
        return str(a + b)
    if op == "-":
        return str(a - b)
    if op in ("*", "x"):
        return str(a * b)
    if op == "/":
        if b == 0 or a % b != 0:
            return None
        return str(a // b)
    return None


def es_respuesta_incorrecta(limpio):
    return "respuesta incorrecta" in normalizar(limpio)


def es_limite_intentos(limpio):
    return "demasiados intentos" in normalizar(limpio)


def es_no_disponible(limpio):
    return "no hay captcha disponible" in normalizar(limpio)


def resolver(texto):
    return extraer_codigo(limpiar(texto))


def resolver_mate(texto):
    return extraer_mate(limpiar(texto))
