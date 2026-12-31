import unittest

from isa import evaluate_speed


class EvaluateSpeedTests(unittest.TestCase):
    def test_samples_below_at_and_above_the_limit(self) -> None:
        for speed, expected in (
            (49, None),
            (50, None),
            (51, "Speed limit exceeded: 51 km/h (limit: 50 km/h)"),
            (67, "Speed limit exceeded: 67 km/h (limit: 50 km/h)"),
        ):
            with self.subTest(speed=speed):
                self.assertEqual(evaluate_speed(speed, 50), expected)

    def test_missing_limit_produces_no_warning(self) -> None:
        self.assertIsNone(evaluate_speed(120, None))

    def test_zero_is_valid_for_speed_and_limit(self) -> None:
        self.assertIsNone(evaluate_speed(0, 0))
        self.assertEqual(
            evaluate_speed(1, 0),
            "Speed limit exceeded: 1 km/h (limit: 0 km/h)",
        )

    def test_invalid_speed_is_reported_even_when_limit_is_missing(self) -> None:
        with self.assertRaisesRegex(ValueError, "speed_kmh"):
            evaluate_speed(-1, None)

    def test_negative_limit_is_reported(self) -> None:
        with self.assertRaisesRegex(ValueError, "limit_kmh"):
            evaluate_speed(50, -1)

    def test_non_integer_inputs_are_reported_for_either_field(self) -> None:
        for value in (True, 50.5, "50"):
            with self.subTest(value=value):
                with self.assertRaisesRegex(ValueError, "speed_kmh"):
                    evaluate_speed(value, 50)
                with self.assertRaisesRegex(ValueError, "limit_kmh"):
                    evaluate_speed(50, value)

    def test_simulated_samples_are_independent(self) -> None:
        self.assertEqual(
            evaluate_speed(51, 50),
            "Speed limit exceeded: 51 km/h (limit: 50 km/h)",
        )
        self.assertIsNone(evaluate_speed(49, 50))
        self.assertEqual(
            evaluate_speed(51, 50),
            "Speed limit exceeded: 51 km/h (limit: 50 km/h)",
        )
