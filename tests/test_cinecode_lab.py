import sys
import unittest
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from cinecode_lab.core import (  # noqa: E402
    best_agent_mean_bounds,
    checks_per_clip,
    checks_per_mode_if_even,
    checks_per_task,
    checks_per_task_dimension,
    checks_remainder,
    dimension_sum_if_equal_weight,
    disagreement_share,
    gap_to_ceiling,
    grid_coverage,
    implied_check_pass_rate,
    missing_per_agent,
    other_dimensions_mean_if_one_zero,
    runs_per_agent,
    smallest_agreement_fraction,
    strict_rounding_interval,
    tasks_per_clip,
    toy_disputed_checks,
    toy_disputed_runs,
    wilson,
)


class TestCineCodeLab(unittest.TestCase):
    def test_tasks_exactly_three_per_clip(self):
        assert tasks_per_clip() == 3


    def test_checks_per_task_fraction(self):
        assert checks_per_task() == Fraction(5641, 137)
        assert checks_per_clip() == Fraction(16923, 137)


    def test_checks_split_even_by_mode_not_dimension(self):
        assert checks_per_mode_if_even() == 5641
        assert checks_remainder(6) == 3
        assert checks_remainder(18) == 3


    def test_checks_per_task_dimension(self):
        assert checks_per_task_dimension() == Fraction(16923, 2466)


    def test_runs_exactly_396_per_agent(self):
        assert runs_per_agent() == 396
        assert missing_per_agent() == 15


    def test_grid_coverage_is_132_over_137(self):
        assert grid_coverage() == Fraction(132, 137)


    def test_mean_bounds_from_best_only(self):
        lo, hi = best_agent_mean_bounds()
        assert lo == Fraction(591, 70)
        assert hi == Fraction(591, 10)


    def test_gap_to_ceiling_toy_scale_100(self):
        assert gap_to_ceiling() == Fraction(409, 10)


    def test_dimension_sum_and_zero_dimension_toy(self):
        assert dimension_sum_if_equal_weight() == Fraction(1773, 5)
        assert other_dimensions_mean_if_one_zero() == Fraction(1773, 25)


    def test_implied_check_pass_rate_toy(self):
        p = implied_check_pass_rate()
        assert 0.92 < p < 0.93


    def test_smallest_agreement_fraction(self):
        assert smallest_agreement_fraction() == (47, 49)


    def test_wilson_agreement_denominator_sensitivity(self):
        lo_small, _ = wilson(47, 49)
        lo_big, _ = wilson(959, 1000)
        assert lo_small < 87.0
        assert lo_big > 94.0


    def test_disagreement_share_and_toy_counts(self):
        assert disagreement_share() == Fraction(41, 1000)
        assert toy_disputed_checks() == Fraction(16923 * 41, 1000)
        assert toy_disputed_runs() == Fraction(2772 * 41, 1000)


    def test_strict_rounding_interval(self):
        lo, hi = strict_rounding_interval()
        assert lo == Fraction(1181, 20)
        assert hi == Fraction(1183, 20)


if __name__ == "__main__":
    unittest.main()
