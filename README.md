# Bank Management System [C++]
C++ Project of Bank Management System, Here, you can create a new account, update information of an existing account, view and manage transactions, check the details of an existing account, remove existing account and view customers list.

Happy Learning...


---

## AI Fraud Check (added)

Each deposit/withdrawal is checked for unusual behaviour before it is applied.

**How it works**
1. The C++ program saves every transaction to `transactions.csv` (account, D/W, amount, hour).
2. Before a deposit/withdrawal, C++ runs `ai_check.py` and reads its answer (`OK` or `FLAG: reason`).
3. `ai_check.py` flags a transaction if:
   - a withdrawal takes 80% or more of the balance (rule), or
   - the ML model (Isolation Forest) sees it as an outlier based on amount, hour of day and
     amount compared with that customer's own average (used once the bank has 30+ transactions), or
   - with less data: the amount is more than 3 standard deviations above the customer's average.
4. If flagged, the user must confirm with Y/N. If Python is missing, the transaction is simply allowed.

**Libraries:** `pandas` (handle the transaction table), `scikit-learn` (Isolation Forest model).

**Setup**
```
pip install pandas scikit-learn
python make_demo_data.py          # optional: fake history so the AI has data (overwrites transactions.csv)
g++ -std=c++17 Bank_Management_System.cpp -o bank
./bank                            # Windows: bank.exe
```
Run from the folder containing `ai_check.py`. A customer needs 3+ past transactions before they are judged.

**Credits:** the original bank management system was written by Abhisht (https://github.com/imabhisht). The AI fraud check, transaction logging and related changes were added on top of it.
