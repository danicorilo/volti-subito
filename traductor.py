"""Traductor: de una frecuencia en hercios a la nota más cercana."""

NOTAS = ["Do", "Do#", "Re", "Re#", "Mi", "Fa", "Fa#", "Sol", "Sol#", "La", "La#", "Si"]
LA4_HZ = 440


def traducir(hz):
    """Recibe un número y devuelve la nota, la octava y los cents."""
    raise NotImplementedError("falta escribir traducir")


def main():
    texto = input("Frecuencia en Hz: ")
    try:
        hz = float(texto)
    except ValueError:
        print("Entrada no válida: escribe una frecuencia numérica positiva.")
        return

    if hz <= 0:
        print("Entrada no válida: escribe una frecuencia numérica positiva.")
        return

    print(traducir(hz))


if __name__ == "__main__":
    main()
