from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from core.models import UserAction, UserProfile, SafetyVerdict, FeedStrategy, LegacyQuery, AppContext, ProactiveSuggestion
from core.safety import evaluate_safety
from core.behavior import analyze_hydraulic_pressure
from core.proactive import generate_proactive_action
from core.legacy import prepare_legacy_prompt
from core.brain import consult_gemini
from core.auth import verify_service_token
from core.logger import logger
from core.validators import sanitize_input
from db.database import engine, Base, get_db
from db.tables import AuditLog

Base.metadata.create_all(bind=engine)

app = FastAPI(title="IO CONSCIOS", version="2.0.0 Guerrilla Pro")

@app.get("/")
def health_check():
    return {"status": "ONLINE", "mode": "Guerrilla Tech", "port": 8001, "interface": "Headless API"}

@app.post("/v1/judge/action", response_model=SafetyVerdict)
async def judge_action(
    action: UserAction, 
    user_age: int, 
    user_id: str, 
    db: Session = Depends(get_db),
    auth=Depends(verify_service_token)
):
    action.target_relationship = sanitize_input(action.target_relationship)
    verdict = evaluate_safety(action, user_age, user_id)
    log_entry = AuditLog(
        user_id=user_id,
        action_type=action.action_type,
        verdict="ALLOWED" if verdict.allowed else "BLOCKED",
        details=verdict.dict()
    )
    db.add(log_entry)
    db.commit()
    return verdict

@app.post("/v1/feed/strategy", response_model=FeedStrategy)
async def get_feed_strategy(user: UserProfile, auth=Depends(verify_service_token)):
    return analyze_hydraulic_pressure(user)

@app.post("/v1/proactive/suggest", response_model=ProactiveSuggestion)
async def get_suggestion(context: AppContext, auth=Depends(verify_service_token)):
    return generate_proactive_action(context)

@app.post("/v1/legacy/consult")
async def consult_legacy(query: LegacyQuery, auth=Depends(verify_service_token)):
    query.user_question = sanitize_input(query.user_question)
    prompt = prepare_legacy_prompt(query.soul_name, query.raw_memories, query.honor_mode)
    response = consult_gemini(prompt, query.user_question)
    return {"response": response}

@app.post("/v1/chat/interact")
async def chat_interaction(user_input: str, persona: str = "MENTOR", auth=Depends(verify_service_token)):
    user_input = sanitize_input(user_input)
    prompt = f"Atue como um {persona}. Responda de forma sábia e direta."
    response = consult_gemini(prompt, user_input)
    return {"response": response}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
