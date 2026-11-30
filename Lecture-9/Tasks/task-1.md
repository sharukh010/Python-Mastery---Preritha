## **Python Challenge: ATM PIN Verification System**

**Difficulty:** Beginner to Intermediate\
**Topics:** `while` loop, `while-else`, `break`, conditional statements

### **Problem Statement**

Create a simple ATM PIN verification system.

The correct ATM PIN is `4567`. The user gets a maximum of **3 attempts** to enter the correct PIN.

### **Requirements**

1. Use a `while` loop to repeatedly ask the user to enter their PIN.
2. If the entered PIN is correct:
   - Display `"PIN verified successfully!"`.
   - Display `"Welcome to your account."`.
   - Terminate the loop using `break`.
3. If the PIN is incorrect:
   - Display `"Incorrect PIN. Try again."`.
   - Display the number of attempts remaining.
4. If the user fails all 3 attempts:
   - Display `"Your account has been temporarily locked!"`.
5. Use the `else` clause of the `while` loop to handle the account-locking message.

### **Constraints**

- You must use `while-else`.
- You must use `break`.
- Do not use `for` loops.
- Do not use functions or OOP.

### **Sample Output 1**

```
Enter your PIN: 1234
Incorrect PIN. Try again.
Attempts remaining: 2

Enter your PIN: 4567
PIN verified successfully!
Welcome to your account.
```

### **Sample Output 2**

```
Enter your PIN: 1111
Incorrect PIN. Try again.
Attempts remaining: 2

Enter your PIN: 2222
Incorrect PIN. Try again.
Attempts remaining: 1

Enter your PIN: 3333
Incorrect PIN. Try again.
Attempts remaining: 0

Your account has been temporarily locked!
```

**Bonus challenge:** Prevent the user from entering negative numbers or PINs containing more or fewer than 4 digits.