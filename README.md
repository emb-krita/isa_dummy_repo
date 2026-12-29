# ISA test fixture.

A simulation-only Intelligent Speed Assist (ISA) warning for the SWE.1-SWE.3
agent proof of concept. The fixture processes synthetic speed samples. It does
not connect to a vehicle, determine road limits, or control speed.

## Run the tests.

From this directory with Python 3.10 or later:

```powershell
python -B -m unittest -v
```

No third-party packages are required.

On GitHub, the `ISA CI` workflow runs the same command on pushes to `main` and
pull requests targeting `main`. After the first run, require the
`ISA unit tests` check and a human review in the `main` branch rules.

## SWE.2 architecture.

| Component | Responsibility |
| --- | --- |
| ISA-CMP-01: Input validation | Verify that speed and any supplied limit are non-negative integers in km/h. Reject invalid values with a field-specific `ValueError`. |
| ISA-CMP-02: Warning evaluation | For one sample, return no warning if the supplied limit is missing. Otherwise compare validated values and return the warning only if speed strictly exceeds the limit. |

The public entry point in [isa.py](isa.py) is
`evaluate_speed(speed_kmh, limit_kmh)`. It returns warning text or `None`. It
does not retain state between samples. See [requirements.md](requirements.md)
for the 10 SWE.1 requirements and their links to SWE.2 components, SWE.3 code,
and tests.
