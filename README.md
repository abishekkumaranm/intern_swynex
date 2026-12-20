# SWYNEX Task 1 — Specify Logic

This project specifies the output of a simulated digital controller using the supplied synthetic practice data.

## Logic and assumptions

`output = NOT(reset) AND enable AND input_a AND input_b`

- Reset is active high. Asserting reset forces output to 0 regardless of enable or data.
- With reset low, enable gates the AND of the two data inputs. Only practice case T08 produces 1.
- The specification assumes combinational logic, with no clock edge or stored state. The supplied data describes input and output values only. Timing, propagation delay, and hardware behavior are outside the scope of this exercise.
- Each logic input must be 0 or 1. The checker reports missing and invalid fields explicitly. These messages are input-validation results for the Python checker.

## Files and workflow

| File | Purpose |
| --- | --- |
| `practice-data.csv` | Unmodified supplied input data, with its download filename normalized |
| `data-dictionary.csv` | Supplied field descriptions |
| `validate.py` | Python 3 checker using only the standard library |
| `truth-table.csv` | All 16 combinations with supplied and calculated outputs |
| `validation.csv` | Expected and observed results for the three required tests |
| `evidence/validation-log.txt` | Recorded results for every check |

From the repository folder, run `python3 validate.py`. The script checks that all 16 binary combinations are present, computes the output for each combination, and compares it with the expected output. It also runs a normal case, a synthetic missing-input case, and a synthetic out-of-range case. It regenerates the truth table, validation CSV, and log without changing the original input.

## Results

All 16 truth-table rows matched the supplied expected output. All three validation tests passed.
