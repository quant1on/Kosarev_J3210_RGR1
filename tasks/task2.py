import random

def simulate_task2_experiment_2p() -> bool:
    x = random.uniform(0, 1)
    y = random.uniform(0, 1)

    return x + y <= 1

def simulate_task2_experiment_3p() -> bool:
    x = random.uniform(0, 1)
    y = random.uniform(0, 1)
    z = random.uniform(0, 1)

    return x + y + z <= 1