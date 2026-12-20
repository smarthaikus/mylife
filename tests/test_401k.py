import unittest

from mylife.commands.retirement401k import plan


class PlanTest(unittest.TestCase):
    def test_fills_both_limits_from_zero(self):
        result = plan(pay_per_period=10000, periods_left=26)
        totals = result["projected_totals"]
        self.assertAlmostEqual(totals["deferral"], 34000)
        self.assertAlmostEqual(totals["match"], 17000)
        self.assertAlmostEqual(totals["after_tax"], 32500)
        self.assertAlmostEqual(totals["overall"], 83500)

    def test_ytd_amounts_reduce_what_is_left(self):
        result = plan(pay_per_period=10000, periods_left=10,
                      ytd_deferral=24000, ytd_match=12000,
                      ytd_after_tax=10000)
        per_period = result["per_period"]
        self.assertAlmostEqual(per_period["deferral"], 1000)
        self.assertAlmostEqual(per_period["match"], 500)
        # 83500 - 46000 ytd - 10000 deferral - 5000 match = 22500
        self.assertAlmostEqual(per_period["after_tax"], 2250)

    def test_percent_of_pay(self):
        result = plan(pay_per_period=5000, periods_left=10,
                      deferral_limit=10000, overall_limit=20000,
                      match_rate=0)
        self.assertAlmostEqual(
            result["percent_of_pay"]["deferral"], 20.0)

    def test_limits_already_met_means_zero(self):
        result = plan(pay_per_period=10000, periods_left=5,
                      ytd_deferral=34000, ytd_match=17000,
                      ytd_after_tax=32500)
        self.assertEqual(result["per_period"]["deferral"], 0)
        self.assertEqual(result["per_period"]["after_tax"], 0)

    def test_rejects_nonpositive_inputs(self):
        with self.assertRaises(ValueError):
            plan(pay_per_period=0, periods_left=26)
        with self.assertRaises(ValueError):
            plan(pay_per_period=10000, periods_left=0)


if __name__ == "__main__":
    unittest.main()
