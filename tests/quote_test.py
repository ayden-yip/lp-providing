import unittest

from pm_lp.quote import four_side_quote_plan


class QuotePlanTest(unittest.TestCase):
    def test_quote_plan_is_balanced_by_bucket(self) -> None:
        plan = four_side_quote_plan(
            mid=0.66,
            fair=0.65,
            size_per_order=300,
            max_reward_spread_cents=2.5,
        )

        self.assertEqual(plan.bucket_one_size, 600)
        self.assertEqual(plan.bucket_two_size, 600)
        self.assertLess(plan.yes_bid, plan.yes_ask)
        self.assertLess(plan.no_bid, plan.no_ask)

    def test_quote_plan_respects_complete_set_bounds(self) -> None:
        plan = four_side_quote_plan(
            mid=0.50,
            fair=0.60,
            size_per_order=500,
            max_reward_spread_cents=2.5,
        )

        self.assertLessEqual(plan.yes_bid + plan.no_bid, 1.0)
        self.assertGreaterEqual(plan.yes_ask + plan.no_ask, 1.0)
