"""Validación del alias (responsable: Natalia). Sin interfaz y sin archivos."""

ALIAS_MIN = 2
ALIAS_MAX = 20


def validar_alias(texto):
    """Devuelve el alias sin espacios al inicio ni al final.

    Lanza ValueError con un mensaje claro para el usuario si:
      - el texto está vacío o solo tiene espacios (RF1);
      - el alias limpio tiene menos de ALIAS_MIN o más de ALIAS_MAX caracteres.
    La pantalla de inicio muestra str(error) tal cual.
    """
    if not isinstance(texto, str):
        raise ValueError("El alias no puede estar vacío.")

    alias = texto.strip()
    if not alias:
        raise ValueError("El alias no puede estar vacío.")
    if len(alias) < ALIAS_MIN:
        raise ValueError(f"El alias debe tener al menos {ALIAS_MIN} caracteres.")
    if len(alias) > ALIAS_MAX:
        raise ValueError(f"El alias debe tener como máximo {ALIAS_MAX} caracteres.")
    return alias
