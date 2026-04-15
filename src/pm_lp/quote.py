from __future__ import annotations

from dataclasses import dataclass


def clamp_probability(value: float) -> float:
    return max(0.01, min(0.99, value))


def round_tick(value: float, tick_size: float = 0.01) -> float:
    steps = round(value / tick_size)
    return round(steps * tick_size, 2)


@dataclass(frozen=True)
class QuotePlan:
    yes_bid: float
    yes_ask: float
    no_bid: float
    no_ask: float
    bucket_one_size: int
    bucket_two_size: int
    edge_vs_mid_cents: float
    skew_cents: float


def four_side_quote_plan(
    mid: float,
    fair: float,
    size_per_order: int,
    max_reward_spread_cents: float,
    tick_size: float = 0.01,
) -> QuotePlan:
    edge = fair - mid
    reward_half_width = max_reward_spread_cents / 100.0
    half_spread = min(reward_half_width, max(0.01, reward_half_width / 2.0))
    skew = max(-reward_half_width, min(reward_half_width, edge / 2.0))

    yes_bid = clamp_probability(mid - half_spread + skew)
    yes_ask = clamp_probability(mid + half_spread + skew)
    no_bid = clamp_probability((1.0 - mid) - half_spread - skew)
    no_ask = clamp_probability((1.0 - mid) + half_spread - skew)

    yes_bid = round_tick(yes_bid, tick_size)
    yes_ask = round_tick(max(yes_bid + tick_size, yes_ask), tick_size)
    no_bid = round_tick(no_bid, tick_size)
    no_ask = round_tick(max(no_bid + tick_size, no_ask), tick_size)

    if yes_bid + no_bid > 1.0:
        reduction = round_tick((yes_bid + no_bid - 1.0) / 2.0 + tick_size, tick_size)
        yes_bid = round_tick(clamp_probability(yes_bid - reduction), tick_size)
        no_bid = round_tick(clamp_probability(no_bid - reduction), tick_size)

    if yes_ask + no_ask < 1.0:
        increase = round_tick((1.0 - (yes_ask + no_ask)) / 2.0 + tick_size, tick_size)
        yes_ask = round_tick(clamp_probability(yes_ask + increase), tick_size)
        no_ask = round_tick(clamp_probability(no_ask + increase), tick_size)

    return QuotePlan(
        yes_bid=yes_bid,
        yes_ask=yes_ask,
        no_bid=no_bid,
        no_ask=no_ask,
        bucket_one_size=size_per_order * 2,
        bucket_two_size=size_per_order * 2,
        edge_vs_mid_cents=round(edge * 100.0, 2),
        skew_cents=round(skew * 100.0, 2),
    )
