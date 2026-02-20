from app.services.config import KNOWN_SUBJECTS, PENDING_SUBJECT_POMODOROS


week_left_for_exam = 8
weak_weight = 4
pending_weight = 3
completed_weight = 2

#print(user_state['user_id'])

'''daily_hours = user_state['user_id']['availability']['study_hours_per_day']
if daily_hours is None:
    print('no valid data is given')'''

def calculate_pomodoro(daily_hours):
    if daily_hours < 0 :
        return 'please provide value > 0'
    total_minutes = daily_hours * 60
    pomodoros = int(total_minutes/25)
    extra_minutes = total_minutes%25

    return pomodoros, extra_minutes

def generate_weekly_plan(user):
    print('error found in weekly plan')

    weekly_plan = {}
    for subject,data in user['progress'].items():
        status = data['status']

        if status == 'weak':
            weekly_plan[subject] = weak_weight
        elif status == 'pending':
            weekly_plan[subject] = pending_weight
        elif status == 'completed':
            weekly_plan[subject] = completed_weight

    return weekly_plan 

def generate_daily_plan(weekly_plan,daily_hours):
    print('error found in daily plan')
    daily_plan = []
    daily_available_pomodoro, extra = calculate_pomodoro(daily_hours)
    subject_assigned = 0
    
    sorted_weekly_plan = sorted(weekly_plan.items(), key = lambda x:x[1], reverse=True)

    for subject,weight in sorted_weekly_plan:
        if subject_assigned==3 or daily_available_pomodoro == 0:
            break
        
        pomodoro =  min(2, daily_available_pomodoro, weight)


        daily_plan.append({
            'subject': subject,
            'pomodoro':pomodoro
        })

        daily_available_pomodoro -= pomodoro
        subject_assigned+= 1

    return daily_plan

def default_plan(user):
    print('error found in default plan')

    if user.get('progress'):
        return False
    
    progress = {}
    for subject in KNOWN_SUBJECTS:
        progress[subject] = {'status':'pending',
                             'remaining_pomodoros':PENDING_SUBJECT_POMODOROS}
        
    user['progress'] = progress
        
    return progress

    


