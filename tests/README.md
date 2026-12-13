# Repository Validation

Run the full validation suite from the repository root:

```bash
python tests/run_all_validations.py
```

The script checks:

- all ten modules contain the required learning materials
- notebooks are valid Jupyter JSON
- concept and mock-question files are populated
- every lab has starter code, tests, a solution, and a README
- starter and solution files compile
- every lab test suite passes against its reference solution

The lab checks temporarily substitute the reference solution for the starter
file and restore the starter afterwards, so learner code is never overwritten.
