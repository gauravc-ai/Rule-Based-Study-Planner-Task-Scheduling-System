
from app.services.config import REVISION_POMODOROS, PENDING_SUBJECT_POMODOROS


def progress_update(user, value, subjects):
    #print('error found in progress update')
    for subject in subjects:
        if subject not in user['progress']:
            continue

        subj = user['progress'][subject]

        subj['remaining_pomodoros'] -= value

        if subj['remaining_pomodoros'] < 0:
            subj['remaining_pomodoros'] = 0

        if subj['remaining_pomodoros'] == 0:
            if subj['status'] == 'weak':
                subj['status'] = 'pending'
                subj['remaining_pomodoros'] = PENDING_SUBJECT_POMODOROS

            elif subj['status'] == 'pending':
                subj['status'] = 'completed'
                subj['remaining_pomodoros'] = REVISION_POMODOROS
    


    return 'progress updated successfully'

