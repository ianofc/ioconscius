import logging
import sys
from pythonjsonlogger import jsonlogger
from core.config import settings

logger = logging.getLogger("io_conscios")
handler = logging.StreamHandler(sys.stdout)
# Formato JSON para logs profissionais
formatter = jsonlogger.JsonFormatter('%(asctime)s %(levelname)s %(message)s %(module)s')
handler.setFormatter(formatter)
logger.addHandler(handler)
logger.setLevel(settings.LOG_LEVEL)

def log_audit(event_type, user_id, verdict, metadata=None):
    """Log de auditoria para segurança."""
    logger.info("AUDIT", extra={
        "event_type": event_type,
        "user_id": user_id,
        "verdict": verdict,
        "meta": metadata or {}
    })