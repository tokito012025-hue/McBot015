# syntax error arreglados
# Script creado por Toki | @Toki-2626 en youtube

import re

prohibidas = {
    "REGISTERED", "ESCRIBE", "PASSWORD", "CODIGO", "CÓDIGO",
    "LOGIN", "REGISTER", "SUCCESSFULLY", "SIGUIENTE",
    "INTRODUCE", "INGRESA", "PLEASE", "ENTER", "CODE",
    "WRITE", "TYPE", "CHAT", "PARA", "PODER", "ACCEDER",
    "CONTINUE", "VERIFICARTE", "NECESITAS", "WELCOME",
    "ALREADY", "SUCCESSFUL"
}


def limpiar(texto):
    return re.sub(r"§.", "", texto or "").lower()


def es_verificado(limpio):
    return (
        "verificado exitosamente" in limpio
        or "successfully verified" in limpio
        or ("captcha" in limpio and "correct" in limpio)
    )


def extraer_codigo(limpio):
    claves = (
        "codigo", "código", "code", "escribe", "introduce",
        "ingresa", "write", "enter", "type", "verific"
    )

    if not any(p in limpio for p in claves):
        return None

    t = limpio.upper()

    espaciado = (
        r"(?<![A-Z0-9])"
        r"([A-Z0-9](?:[\s\-][A-Z0-9]){3,31})"
        r"(?![A-Z0-9])"
    )

    if ":" in t:
        cola = t.rsplit(":", 1)[-1]

        trozos = [
            re.sub(r"^[^A-Z0-9]+|[^A-Z0-9]+$", "", x)
            for x in cola.strip().split()
        ]

        trozos = [x for x in trozos if x]

        if (
            1 < len(trozos) <= 5
            and all(
                re.fullmatch(r"[A-Z0-9]{1,12}", x)
                for x in trozos
            )
            and not any(x in prohibidas for x in trozos)
        ):
            unido = "".join(trozos)

            if 4 <= len(unido) <= 32:
                return unido

        m = re.search(espaciado, cola)

        if m:
            return re.sub(r"[^A-Z0-9]", "", m.group(1))

        m = re.search(
            r"(?<![A-Z0-9])(?=[A-Z0-9]*\d)"
            r"([A-Z0-9]{4,32})(?![A-Z0-9])",
            cola
        )

        if m:
            return m.group(1)

        for m in re.finditer(
            r"(?<![A-Z0-9])([A-Z0-9]{4,32})(?![A-Z0-9])",
            cola
        ):
            if m.group(1) not in prohibidas:
                return m.group(1)

        return None

    if not any(p in limpio for p in ("codigo", "código", "code")):
        return None

    m = re.search(espaciado, t)

    if m:
        return re.sub(r"[^A-Z0-9]", "", m.group(1))

    m = re.search(
        r"(?<![A-Z0-9])(?=[A-Z0-9]*\d)"
        r"([A-Z0-9]{4,32})(?![A-Z0-9])",
        t
    )

    if m:
        return m.group(1)

    for m in re.finditer(
        r"(?<![A-Z0-9])([A-Z0-9]{4,32})(?![A-Z0-9])",
        t
    ):
        if m.group(1) not in prohibidas:
            return m.group(1)

    return None


def resolver(texto):
    return extraer_codigo(limpiar(texto))
