# 🏧 ATM Machine Simulator

A beginner-friendly Python project that demonstrates **exception handling** through a fully functional command-line ATM simulator — no libraries required!

---

## 📁 Project Structure

```
project/
└── atm.py     # Main program
```

---

## ✨ Features

| # | Feature | Description |
|---|---------|-------------|
| 1 | **Check Balance** | View your current account balance |
| 2 | **Deposit Money** | Add money to your account |
| 3 | **Withdraw Money** | Withdraw money with balance validation |
| 4 | **Exit** | Safely exit the program |

---

## 🛡️ Exception Handling Covered

| Exception | Where it's handled |
|-----------|-------------------|
| `ValueError` | When user enters text instead of a number |
| Invalid input (≤ 0) | Deposit and withdrawal amount validation |
| Insufficient balance | Withdrawal amount greater than balance |
| Out-of-range menu choice | Input not between 1–4 |

---

## 🚀 How to Run

**Requirements:** Python 3.x

```bash
# Clone the repository
git clone https://github.com/your-username/atm-machine-python.git

# Navigate into the folder
cd atm-machine-python

# Run the program
python atm.py
```

---

## 🖥️ Sample Output

```
===== ATM MACHINE =====

1. Check Balance
2. Deposit Money
3. Withdraw Money
4. Exit

Enter the choice: 3
Enter Withdraw Money: 500
₹500 withdrawn successfully
Current Balance: ₹500
```

---

## 💡 What I Learned

- Using `try` / `except` blocks to handle runtime errors
- Catching `ValueError` for invalid user input
- Writing custom validation logic (negative amounts, overdraft)
- Building a clean loop-based menu system in Python
- Difference between crashing and gracefully handling errors

---

## 🛠️ Built With

- Python 3
- No external libraries — pure built-in Python

---

## 📌 Future Improvements

- [ ] Add PIN authentication
- [ ] Support multiple accounts
- [ ] Transaction history log
- [ ] Save balance to a file between sessions

---

## 👤 Author

**Your Name**
- GitHub: [@your-username](https://github.com/your-username)

---

⭐ If you found this helpful, consider giving it a star!
