import random

def sim_probability(num_heads, num_flips):
    success_count = 0
    trials = 1000

    for _ in range(trials):
        heads_in_trial = 0
        for _ in range(num_flips):
            if random.randint(0,1) == 1:
                heads_in_trial += 1
        if num_heads == heads_in_trial:
            success_count += 1

    return success_count/trials
