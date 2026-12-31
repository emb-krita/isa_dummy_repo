# SWE.1 requirements: ISA warning simulation

Scope: synthetic test fixture. Speeds and speed limits are integer values in
km/h. The fixture does not read vehicle sensors or control a vehicle.

| ID | Requirement and acceptance criterion | SWE.2 component | SWE.3 implementation | Verification in `test_isa.py` |
| --- | --- | --- | --- | --- |
| ISA-REQ-001 | When speed exceeds the supplied limit, the evaluator shall return an overspeed warning (51 at a limit of 50). | ISA-CMP-02 | `evaluate_speed` | `test_samples_below_at_and_above_the_limit` |
| ISA-REQ-002 | When speed is below the supplied limit, the evaluator shall return no warning (49 at a limit of 50). | ISA-CMP-02 | `evaluate_speed` | `test_samples_below_at_and_above_the_limit` |
| ISA-REQ-003 | When speed equals the supplied limit, the evaluator shall return no warning (50 at a limit of 50). | ISA-CMP-02 | `evaluate_speed` | `test_samples_below_at_and_above_the_limit` |
| ISA-REQ-004 | When speed exceeds the supplied limit, the warning shall be formatted as `Speed limit exceeded: {speed} km/h (limit: {limit} km/h)` (51 at a limit of 50 returns `Speed limit exceeded: 51 km/h (limit: 50 km/h)`). | ISA-CMP-02 | `OVERSPEED_WARNING`, `evaluate_speed` | `test_samples_below_at_and_above_the_limit` |
| ISA-REQ-005 | When no limit is supplied (`None`), a valid sample shall return no warning. | ISA-CMP-02 | `evaluate_speed` | `test_missing_limit_produces_no_warning` |
| ISA-REQ-006 | A negative speed shall raise a validation error identifying the speed, even when the limit is missing. | ISA-CMP-01 | `_validate_kmh`, `evaluate_speed` | `test_invalid_speed_is_reported_even_when_limit_is_missing` |
| ISA-REQ-007 | A negative supplied limit shall raise a validation error identifying the limit. | ISA-CMP-01 | `_validate_kmh` | `test_negative_limit_is_reported` |
| ISA-REQ-008 | Any speed or supplied limit that is not an integer shall be rejected with an error identifying the field. Boolean values shall also be rejected. | ISA-CMP-01 | `_validate_kmh` | `test_non_integer_inputs_are_reported_for_either_field` |
| ISA-REQ-009 | Zero shall be accepted as both a speed and a limit (0 at a limit of 0 produces no warning; 1 at a limit of 0 produces a warning). | ISA-CMP-01, ISA-CMP-02 | `_validate_kmh`, `evaluate_speed` | `test_zero_is_valid_for_speed_and_limit` |
| ISA-REQ-010 | Each sample shall be evaluated independently of previous samples (51, 49, 51 at a limit of 50 produces warning, none, warning). | ISA-CMP-02 | `evaluate_speed` | `test_simulated_samples_are_independent` |
