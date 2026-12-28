# Python Fundamentals

Exercises and small projects from my Python study plan, as I work toward a data engineering career.
Most exercises use crypto market examples (prices in USD).

## Featured project: Crypto Profit Calculator

Command-line tool that analyzes multiple purchases of a cryptocurrency and reports the average buy price, profit or loss after trading fees, the return on each purchase, and the break-even price.

```text
Average buy price: $92,500.00
Enter the current price: $100000
Enter the trading fee (%): 0.1

=== Investment results ===

Total invested:   $3,700.00
Value today:      $4,000.00

Trading fee (%):  0.1%
Total cost:       $3,703.70
Net revenue:      $3,996.00

Purchase 1 return: +11.11%
Purchase 2 return: +0.00%
Best return: +11.11% on purchase 1.
Break-even price: $92,685.19

PNL:            +$292.30
PNL (%):        +7.89%
Final result:    PROFIT
```

Run it with `python 06-mini-project/crypto_profit_calculator.py`.

## Topics

| Folder | Topics | Status |
|---|---|---|
| `01-variable-types` | variables, int, float, str, bool, type conversion | ✅ Done |
| `02-io-operators-strings` | print, input, arithmetic operators, strings, f-strings | ✅ Done |
| `03-conditionals` | if / elif / else, logical operators, input validation | ✅ Done |
| `04-loops` | for, while, range, break, continue | ✅ Done |
| `05-lists` | indexing, slicing, list methods | ✅ Done |
| `06-mini-project` | crypto profit calculator: input validation, parallel lists, PNL, fees, break-even price | ✅ Done |
| `07-functions` | parameters, return values, scope | 🔜 Planned |
| `08-dicts-tuples` | dictionaries, tuples, iterating over dicts | 🔜 Planned |
| `09-files-csv-json` | reading and writing files, csv and json modules | 🔜 Planned |
| `10-errors-modules` | try / except, modules, venv and pip | 🔜 Planned |
| `11-comprehensions` | list and dict comprehensions | 🔜 Planned |

## How to run

Requires Python 3.

```bash
git clone https://github.com/fabio-tk/python-fundamentals.git
cd python-fundamentals
python 04-loops/ex05.py
```

Except for the mini-project, each file is a standalone exercise. Most of them ask for input in the terminal.