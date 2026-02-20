from app.services.config import KNOWN_SUBJECTS

PROGRESS_UPDATE = 'PROGRESS_UPDATE'
GENERATE_PLAN = 'GENERATE_PLAN'
SET_AVAILABILITY = 'SET_AVAILABILITY'
DEFAULT = 'DEFAULT'

def extract_subjects(tokens):
    found_subjects = set()

    for subject, aliases in KNOWN_SUBJECTS.items():
        for alias in aliases:
            alias_tokens = alias.split()
            for i in range(len(tokens) - len(alias_tokens) + 1):
                if tokens[i:i+len(alias_tokens)] == alias_tokens:
                    found_subjects.add(subject)

    return list(found_subjects)


def intent_detection(message: str)-> dict:
    print('error found in intent')
    data = message.lower().strip()
    tokens = data.split()

    intent_data = {
        'intent': DEFAULT,
        'subject':[],
        'status':None,
        'value':None
    }

    if any(word in tokens for word in ['pending', 'completed', 'finished', 'done', 'weak']):
        

        intent_data['intent'] = PROGRESS_UPDATE
        intent_data['subject'] = extract_subjects(tokens)
        if 'weak' in tokens:
            intent_data['status'] = 'weak'
        elif 'pending' in tokens:
            intent_data['status'] = 'pending'
        elif 'completed' in tokens or 'done' in tokens or 'finished' in tokens:
            intent_data['status'] = 'completed'

        for token in tokens:
            if token.isdigit():
                intent_data['value'] = int(token)
                break

        return intent_data

        
    if 'hour' in tokens or 'hours' in tokens:
        intent_data['intent'] = SET_AVAILABILITY

        found = False

        for i, token in enumerate(tokens):
            if token.isdigit():
                value = int(token)
                found = True
                
                if value<=0 or value>16:
                    return 'please give a realistic time'
                
                intent_data['value'] = value
                break

        if not found:
            return 'please tell me how many hours can you study daily?'

        return intent_data
    
    if any(word in tokens for word in['plan','plans','schedule','weekly','week','daily']):
        intent_data['intent'] = GENERATE_PLAN
        return intent_data
    
    if 'hello' in tokens or 'hi' in tokens or 'hey' in tokens:
        intent_data['intent'] = DEFAULT
        return intent_data
    
    if intent_data['intent'] is None:
        intent_data['intent'] = "LLM_FALLBACK"

    
    return intent_data


