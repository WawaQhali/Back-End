"""Cuánto se guardan las fotos donadas (política de privacidad, D43)."""

from datetime import UTC, datetime, timedelta

# La política de privacidad dice: «A los 30 días de llegar, la foto se borra de nuestros
# servidores, junto con lo que anotó el médico».
DIAS_RETENCION_FOTOS = 30
INTERVALO_BORRADO_S = 24 * 60 * 60  # la tarea corre al arrancar y luego una vez al día


def limite_retencion(ahora: datetime | None = None) -> datetime:
    """Lo recibido antes de este momento ya cumplió los 30 días y se borra."""
    return (ahora or datetime.now(UTC)) - timedelta(days=DIAS_RETENCION_FOTOS)
