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
    raise NotImplementedError("TODO (Natalia): implementar validar_alias")
