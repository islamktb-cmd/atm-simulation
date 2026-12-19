# ATM Simulation (CLI)

A command-line ATM simulation built with Python, focused on **financial precision**, safe user input handling, and clear control flow.

## Key Features

- **PIN Authentication:** Allows up to 3 attempts before locking the session, with remaining-attempt feedback.
- **Exact Financial Arithmetic:** Uses Python's `decimal.Decimal` instead of binary `float` to avoid floating-point rounding drift in balances, deposits, and withdrawals.
- **Robust Input Validation:** Guards against non-numeric inputs (`InvalidOperation`), non-finite values (`is_finite()`), zero/negative amounts, and overdraft attempts.
- **Clean Menu Dispatch:** Built with Python 3.10+ structural pattern matching (`match-case`).

## Project Structure

```text
atm-simulation/
├── atm_simulation.py
└── README.md
```

## Requirements

- Python **3.10+** (for `match-case` syntax)
- No external dependencies (uses Python Standard Library only)

## How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/atm-simulation.git
   cd atm-simulation
   ```
2. Run the script:
   ```bash
   python atm_simulation.py
   ```
3. Default demo PIN: `1234` (initial balance: `1000.00`).

## Known Limitations (Educational Scope)

- This is a **CLI simulation for learning purposes** and is not intended for production banking systems.
- The demo PIN is stored in plain text inside the script and echoes while typing (no `getpass` masking).
- Account state and failed-attempt counters reset when the script exits (no database or file persistence).
- Deposit/withdrawal amounts are not yet quantized strictly to 2 decimal places.

## Planned Improvements

- Refactor into modular functions / a stateful `Account` class.
- Mask PIN input with `getpass` and add strict 2-decimal-place (`0.01`) validation with upper transaction limits.
- Add automated unit tests with `pytest`.