# atm creation

# Python Activity-Based Learning

## Student Details

- **Name:** K. Tulasi
- **Roll Number:** [N26V01A0395]
- **Branch:** [CSE]
- **Section:** [5]

---

## Case Study 3: ATM Menu-Driven Banking Simulation

### Problem Statement
Develop a menu-driven Python program to simulate ATM banking operations, including deposits, withdrawals, balance inquiries, and transaction summaries with proper validation and account limits.

### Objectives
- Perform deposit operations.
- Perform withdrawal operations.
- Check account balance.
- Maintain transaction history.
- Generate transaction summaries.
- Validate transaction limits.

### Assumptions
- Initial balance: Rs. 5,000.
- Minimum balance: Rs. 500.
- Maximum deposit: Rs. 20,000 per transaction.
- Maximum withdrawal: Rs. 10,000 per transaction.
- All transaction amounts must be positive.

### Algorithm
1. Initialize account balance.
2. Display ATM menu.
3. Accept user's choice.
4. Perform deposit or withdrawal.
5. Validate transaction amounts.
6. Update account balance.
7. Display balance when requested.
8. Display transaction history and summary.
9. Repeat until the user exits.
10. Stop the program.

### Python Concepts Used
- Variables
- While loop
- If-elif-else statements
- Lists
- Break statement
- Arithmetic operators
- Input and output functions

### Test Cases
1. Deposit Rs. 2,000 – Successful.
2. Withdraw Rs. 1,000 – Successful.
3. Check balance – Display current balance.
4. Deposit Rs. 25,000 – Rejected.
5. Withdraw Rs. 10,000 – Rejected if minimum balance cannot be maintained.
6. Withdraw Rs. 0 – Rejected.
7. Transaction summary – Display transaction history.
8. Exit – Terminate the program.

### Expected Output
- Deposit confirmation.
- Withdrawal confirmation.
- Updated account balance.
- Transaction history.
- Total deposits.
- Total withdrawals.
- Final account balance.

### Conclusion
The ATM Banking Simulation demonstrates how Python can be used to perform basic banking operations with transaction validation, account balance management, and transaction summaries.

---

**Repository:** Python-Activity-Based-Learning

**Folder:** Case-Study-03

**Python File:** atm_simulation.py
