from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.chat.schemas import ChatReq
from app.db.database import SessionLocal
from app.services.memory import get_user_state
from app.services.intent import intent_detection
from app.services.planner import (
    generate_daily_plan,
    generate_weekly_plan,
    default_plan
)
from app.services.progress_update import progress_update
from app.services.llm import call_llm

chat_router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@chat_router.post("/chat")
def chat(req: ChatReq, db: Session = Depends(get_db)):

    db_user = get_user_state(db, req.user_id, req.user_name)
    user = db_user.state

    message = req.message.strip().lower()

    if user.get('pending_action') == 'CONFIRM_DEFAULT_PLAN':
        if message in ('yes','y'):
            user['pending_action'] = None
            created = default_plan(user)
            db_user.state = user
            db.commit()

            if not created:
                return "you already have a plan"

            return created


        if message in ('no','n'):
            user['pending_action'] = None
            db_user.state = user
            db.commit()
            return( 'alright please tell me'
                   'which subjects are your weak'
                   'which are your pending subjects'
                   'which are your completed subjects')
        
        return 'please reply with yes or no'
        

    intent_data = intent_detection(req.message)
    intent = intent_data['intent']
    subjects = intent_data.get('subject')
    value = intent_data.get('value')
    #status = intent_data.get('status')

    if intent == 'PROGRESS_UPDATE':
        if not subjects:
            return 'which subjects are you referring to'
        
        if value is None:
            return 'how many pomodoros have you completed'

        response = progress_update( 
            user=user,
            subjects=subjects,
            value=value
        )
        db_user.state = user
        db.commit()

        return response

    
    if intent == 'GENERATE_PLAN':
        if not user.get('progress'):
            user['pending_action'] = 'CONFIRM_DEFAULT_PLAN'
            db_user.state = user
            db.commit()
            return ('i dont have any subject data yet.'
                    'do you want me to generate a default plan for all subjects?')
        
        hours = user['availability']['study_hours_per_day']
        if hours is None:
            return 'how many hours can u study daily?'
        
        incomplete_status = [
            s for s in user['progress']
            if user['progress'][s].get('status') is None
        ]

        if incomplete_status:
            return(
                'i need subject status first.'
                'tell me which subject are weak, pending, completed.'
            )
        
        weekly_plan = generate_weekly_plan(user)
        
        if 'weekly' in message:
            db_user.state = user
            db.commit()
            return weekly_plan
        
        daily_plan = generate_daily_plan(weekly_plan,hours)
        db_user.state = user
        db.commit()
        
        return daily_plan
    
    if intent == 'SET_AVAILABILITY':
        user['availability']['study_hours_per_day'] = value
        db_user.state = user
        db.commit()
        return f"Got it 👍 I'll plan for {value} hours daily."
    
    if intent == "LLM_FALLBACK":
        reply = call_llm(
            message=req.message,
            context={
                "progress": user.get("progress"),
                "availability": user.get("availability"),
            }
        )
        return reply


    return 'i can help you track progress and generate plans'