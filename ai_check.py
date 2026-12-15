# ai_check.py - decides if ONE transaction looks unusual.
# Called by the C++ program:  python ai_check.py <account> <D|W> <amount> <balance> [hour]
# Prints "OK" or "FLAG: <reason>"
import sys
from datetime import datetime

import pandas as pd                           # reads/handles the transaction table
from sklearn.ensemble import IsolationForest  # the machine-learning model

account, kind = sys.argv[1], sys.argv[2]
amount, balance = int(sys.argv[3]), int(sys.argv[4])
hour = int(sys.argv[5]) if len(sys.argv) > 5 else datetime.now().hour

# 1. Load all past transactions (columns: account, type, amount, hour)
try:
    df = pd.read_csv("transactions.csv", header=None, dtype={0: str},
                     names=["account", "type", "amount", "hour"])
except (FileNotFoundError, pd.errors.EmptyDataError):
    df = pd.DataFrame(columns=["account", "type", "amount", "hour"])

# 2. Rule: withdrawing most of the balance is risky
if kind == "W" and balance > 0 and amount >= 0.8 * balance:
    print("FLAG: withdraws %d%% of the balance" % (100 * amount / balance))
    sys.exit()

# 3. How much does THIS customer normally transact?
mine = df[df["account"] == account]
if len(mine) < 3:
    print("OK")                      # not enough history to judge
    sys.exit()
avg = mine["amount"].mean()

# 4a. Enough data in the bank -> use machine learning (Isolation Forest)
if len(df) >= 30:
    df["ratio"] = df["amount"] / df.groupby("account")["amount"].transform("mean")
    columns = ["amount", "hour", "ratio"]
    model = IsolationForest(contamination=0.02, random_state=42).fit(df[columns])
    new = pd.DataFrame([[amount, hour, amount / avg]], columns=columns)
    if model.predict(new)[0] == -1:          # -1 means "outlier"
        if amount / avg >= 3:
            reason = "amount is %.1fx this customer's average" % (amount / avg)
        elif hour < 5:
            reason = "unusual hour (%02d:00)" % hour
        else:
            reason = "pattern differs from normal activity"
        print("FLAG: " + reason)
        sys.exit()

# 4b. Little data -> simple statistics (z-score) instead
else:
    std = max(mine["amount"].std(ddof=0), 0.1 * avg)
    if (amount - avg) / std > 3:
        print("FLAG: amount is %.1fx this customer's average" % (amount / avg))
        sys.exit()

print("OK")
