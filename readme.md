# 🏦 Fixed Deposit & Recurring Deposit Calculator

A simple, interactive Python tool to calculate investment returns for Fixed Deposits (FD) and Recurring Deposits (RD). 

It uses a terminal menu to let you choose your investment type, inputs your data, and accurately figures out your final maturity value and net interest gains.

---

## 💻 How to Run the App

1. Make sure you have Python 3 installed.
2. Open your terminal in VS Code inside the project folder.
3. Run the following command:

```bash
python fd-rd-calculator.py
```

---

## 🛠️ How It Works (Under the Hood)

The app is built using modular functions and loops to process your money data behind the scenes:

1. Time Conversion: You enter the tenure in years (e.g., 1.5), and the app automatically converts it into total months (e.g., 18) internally to calculate the RD tranches.

2. Rate Conversion: Your interest percentage input (e.g., 7.5) is divided by 100 to work as a true math decimal. For monthly compounding options, the program automatically divides this annual decimal rate by 12 to find the exact interest earned per month.

3. Smart Menu Loops: The calculator uses an infinite loop (while True). If you type a wrong option, the app catches the mistake, displays an error message, and brings the menu right back up instead of crashing. Choosing the Exit option breaks the loop and closes the app cleanly.

4. Precision Math Formatting: Every final calculation uses Python's round function to clean up raw numbers so your final results print looking like real-world currency values.

---

## ⚠️ Disclaimer

This calculator operates strictly on uniform calendar periods, assuming uniform 365-day chunks per year. Real bank portals calculate interest based on exact historical dates, which can result in slight variations of a couple of rupees depending on leap years or specific monthly day counts.
