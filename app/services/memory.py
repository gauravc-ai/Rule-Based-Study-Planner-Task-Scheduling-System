from app.db.models import User

#print("memory.py loaded")
#print(dir())


def get_user_state(db, user_id, user_name):
    db_user = db.query(User).filter(User.id == user_id).first()

    if not db_user:
        db_user = User(
            id=user_id,
            username=user_name,
            state={
                "profile": {
                    "user_id": user_id,
                    "user_name": user_name
                },
                "availability": {
                    "study_hours_per_day": None,
                    "pomodoro_length": 25
                },
                "progress": {},
                "plans": {"weekly": {}, "daily": {}},
                "context": {"last_intent": None, "awaiting": None},
                "pending_action": None
            }
        )
        db.add(db_user)
        db.commit()
        db.refresh(db_user)

    return db_user
