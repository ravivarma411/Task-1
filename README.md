# Task 1 – Specify Logic
## SWYNEX VLSI Design Internship | Digital Controller (Simulated)

### 1. Objective
Specify the digital controller logic from the supplied synthetic practice dataset, document clock/reset assumptions, and demonstrate validation.

### 2. Supplied inputs
- `practice-data-original.csv` – 16 supplied practice records.
- `data-dictionary-original.csv` – definitions of the six input fields.
- `validation-template-original.csv` – supplied three-case validation template.

The supplied practice dataset contains `case_id`, `reset`, `enable`, `input_a`, `input_b`, and `expected_output`. The data dictionary describes the signals as fictional practice values and does not specify electrical units or timing parameters.

### 3. Logic identified from the supplied data
The 16 supplied rows show that the expected output is 1 only when:
- `reset = 0`
- `enable = 1`
- `input_a = 1`
- `input_b = 1`

For all other combinations, the expected output is 0.

Boolean expression:

`output = NOT reset AND enable AND input_a AND input_b`

Equivalent notation:

`Y = ¬R · E · A · B`

This is an inference from the supplied 16-row dataset. No separate formal design specification or HDL module was supplied.

### 4. Truth table
See `truth_table.csv` for the complete 16-row truth table and `truth_table_and_results.csv` for the comparison against the supplied expected outputs.

| Reset | Enable | Input A | Input B | Output |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 | 0 |
| 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 | 0 |
| 1 | 0 | 1 | 1 | 0 |
| 1 | 1 | 0 | 0 | 0 |
| 1 | 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 0 | 0 |
| 1 | 1 | 1 | 1 | 0 |

### 5. Clock and reset assumptions
The supplied files contain no clock field, clock period, reset timing, or reset polarity specification. The following assumptions are therefore explicit design assumptions, not facts supplied by the dataset:

1. `reset` is treated as an active-high reset because the observed expected outputs are 0 for every row where `reset=1`.
2. The truth table describes the output behavior for stable input values.
3. For a clocked implementation, the inputs are assumed to be sampled on the rising edge of a clock. No clock frequency or period is assumed.
4. Reset is assumed to have priority over enable and the data inputs; when reset is 1, output is 0.
5. The dataset does not establish whether reset is synchronous or asynchronous. This submission does not claim either behavior; that detail must be confirmed by the design owner before hardware implementation.

### 6. Validation
See `validation-results.csv`. Three required validation scenarios are recorded:
- V01 – normal valid input: `(0,1,1,1)` produces output 1.
- V02 – missing input: missing `input_b` is rejected; no value is silently substituted.
- V03 – constraint violation: `input_a=2` is rejected because the signals are treated as binary.

The supplied 16 records are also processed and compared with their `expected_output` values in `truth_table_and_results.csv`. The Python script prints the number of matching rows and demonstrates the three validation scenarios.

### 7. How to reproduce
Requirements: Python 3. No third-party packages are required.

From this folder, run:

```bash
python controller_logic.py
```

The script reads `practice-data-original.csv`, validates the inputs, calculates the output, compares it with `expected_output`, and writes `truth_table_and_results_rerun.csv`.

### 8. Files in this submission
- `practice-data-original.csv` – unchanged supplied practice data.
- `data-dictionary-original.csv` – unchanged supplied data dictionary.
- `validation-template-original.csv` – unchanged supplied validation template.
- `truth_table.csv` – complete truth table.
- `truth_table_and_results.csv` – calculated output and expected-output comparison for all 16 supplied rows.
- `validation-results.csv` – three validation cases with expected, observed, pass/fail, and evidence.
- `controller_logic.py` – reproducible Python implementation.
- `README.md` – assumptions, logic, validation, limitations, and reproduction steps.

### 9. Limitations
- This is a simulated practice exercise using synthetic data only.
- The inferred logic is based on 16 supplied examples; it is not a substitute for a formal functional specification.
- Clock period, reset timing, and synchronous/asynchronous reset behavior are not defined in the supplied files.
- No HDL code, FPGA/ASIC synthesis, timing analysis, or physical hardware test is included because these were not listed as Task 1 deliverables.
