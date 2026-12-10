"""Administration du service Livraison : simuler une dégradation (fichier fourni).

PUT /admin/latence/{ms} ajoute un délai artificiel à chaque estimation ; 0 le supprime.
Ce délai permet de provoquer une lenteur en TP, comme le SlowdownFilter du Catalogue au TP2.
"""
import logging
import time

from fastapi import APIRouter, Path

log = logging.getLogger("livraison.admin")

router = APIRouter(prefix="/admin", tags=["administration"])

_latency_ms = 0


@router.get("/latence")
def get_latency() -> dict:
    return {"latencyMs": _latency_ms}


@router.put("/latence/{ms}")
def set_latency(ms: int = Path(ge=0, le=10000)) -> dict:
    """PUT : redemander la même valeur ne change rien (idempotent)."""
    global _latency_ms
    _latency_ms = ms
    return {"latencyMs": _latency_ms}


def simulate_latency() -> None:
    """À appeler au début d'une route : attend le délai configuré, s'il y en a un."""
    latency_ms = _latency_ms
    if latency_ms:
        log.info("Délai simulé pour cette estimation : %d ms", latency_ms)
        time.sleep(latency_ms / 1000)
