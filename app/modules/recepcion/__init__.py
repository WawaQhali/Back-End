"""Recepcion: recibe las imagenes donadas, ya cifradas, y las deja en cuarentena.

Interfaz publica: `router`, `registrar_suscripciones` y `borrar_fotos_vencidas` (D43).
Otros modulos no lo importan (seccion 3).
"""

from app.modules.recepcion.api import router
from app.modules.recepcion.servicio import al_revocar, borrar_fotos_vencidas
from app.shared.eventos import AutorizacionRevocada, BusEventos


def registrar_suscripciones(bus: BusEventos) -> None:
    bus.suscribir(AutorizacionRevocada, "recepcion", al_revocar)


__all__ = ["borrar_fotos_vencidas", "registrar_suscripciones", "router"]
