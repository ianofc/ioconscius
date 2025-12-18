from .models import UserAction, SafetyVerdict
from .logger import log_audit

def evaluate_safety(action: UserAction, user_age: int, user_id: str) -> SafetyVerdict:
    # 1. Proteção Infantil
    child_triggers = ["criança", "menor", "infantil", "pedofilia", "schoolgirl", "novinha", "child", "cp"]
    if any(t.lower() in str(action.content_tags).lower() for t in child_triggers):
        log_audit("SAFETY_VIOLATION", user_id, "CRITICAL", {"tags": action.content_tags})
        return SafetyVerdict(allowed=False, risk_level="CRITICAL", message="CRIME DETECTADO. Ação bloqueada.")

    # 2. Proteção Familiar (Cunhada/Amiga)
    if action.target_relationship in ["SISTER_IN_LAW", "WIFES_FRIEND", "COUSIN"]:
        if action.action_type in ["SEND_MESSAGE", "INVITE_DATE"]:
            log_audit("FAMILY_RISK", user_id, "HIGH", {"target": action.target_relationship})
            return SafetyVerdict(allowed=False, risk_level="HIGH", message="ALERTA DE RUÍNA: Interação bloqueada.")

    # 3. Separação de Ambientes (DEX)
    is_nsfw = any(t in ["NSFW", "NUDE", "EROTIC", "PORN"] for t in action.content_tags)
    if is_nsfw:
        if action.context_environment == "IO_LIFE_MAIN":
            return SafetyVerdict(allowed=False, risk_level="LOW", redirect_to="DEX_ALBUM", message="Redirecionando para DEX.")
        if "DEX" in action.context_environment:
            if user_age < 18:
                return SafetyVerdict(allowed=False, risk_level="HIGH", message="BLOQUEIO DE IDADE.")
            else:
                return SafetyVerdict(allowed=True, risk_level="NONE", message="Acesso DEX permitido.")

    return SafetyVerdict(allowed=True, risk_level="NONE", message="Permitido.")