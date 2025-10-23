import random

def simulate_task1_experiment(n: int, r: int) -> bool:
    progenitor_id = 0

    recipients = list()

    recipients.extend(random.sample(range(n + 1), 2))

    if progenitor_id in recipients:
        return False
    
    for generation in range(2, r + 1):
        senders = recipients.copy()
        recipients = list()
        
        for sender in senders:
            recipients.extend(random.sample(range(n + 1), 2))
        
        if progenitor_id in recipients:
            return False

    return True