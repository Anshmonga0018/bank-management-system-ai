# make_demo_data.py - creates fake "normal" history so the AI has something to learn from.
# Run once:  python make_demo_data.py      (WARNING: overwrites transactions.csv)
import random

random.seed(1)
with open("transactions.csv", "w") as f:
    for i in range(20):                                    # 20 fake customers
        account = 100000000000 + i
        habit = random.randint(500, 5000)                  # each has a usual amount
        for _ in range(15):                                # 15 transactions each
            amount = int(habit * random.uniform(0.6, 1.4))
            kind = random.choice("DW")
            hour = random.randint(8, 21)                   # daytime
            f.write(f"{account},{kind},{amount},{hour}\n")
print("Created transactions.csv with 300 fake transactions")
