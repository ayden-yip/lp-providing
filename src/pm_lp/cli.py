from __future__ import annotations

import argparse
import json
import platform
from typing import Any

from pm_lp.config import Settings
from pm_lp.http import HttpRequestError
from pm_lp.polymarket import book_by_token, market_by_slug, rewards_current, rewards_search
from pm_lp.quote import four_side_quote_plan


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="pm",
        description="Python-first Polymarket development CLI.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    doctor_parser = subparsers.add_parser("doctor", help="Show runtime and config health.")
    doctor_parser.set_defaults(func=command_doctor)

    markets_parser = subparsers.add_parser("markets", help="Inspect market metadata.")
    markets_subparsers = markets_parser.add_subparsers(dest="markets_command", required=True)
    market_show = markets_subparsers.add_parser("show", help="Fetch a market by slug.")
    market_show.add_argument("--slug", required=True, help="Polymarket market slug.")
    market_show.set_defaults(func=command_markets_show)

    rewards_parser = subparsers.add_parser("rewards", help="Inspect rewards programs.")
    rewards_subparsers = rewards_parser.add_subparsers(dest="rewards_command", required=True)
    rewards_current_parser = rewards_subparsers.add_parser(
        "current", help="Fetch all current rewards configs."
    )
    rewards_current_parser.set_defaults(func=command_rewards_current)
    rewards_search_parser = rewards_subparsers.add_parser(
        "search", help="Search reward markets by text."
    )
    rewards_search_parser.add_argument("--query", required=True, help="Search text.")
    rewards_search_parser.add_argument("--limit", type=int, default=10, help="Page size.")
    rewards_search_parser.set_defaults(func=command_rewards_search)

    book_parser = subparsers.add_parser("book", help="Inspect order books.")
    book_subparsers = book_parser.add_subparsers(dest="book_command", required=True)
    book_show = book_subparsers.add_parser("show", help="Fetch a token book.")
    book_show.add_argument("--token-id", required=True, help="Polymarket token id.")
    book_show.set_defaults(func=command_book_show)

    quote_parser = subparsers.add_parser("quote", help="Plan quote surfaces.")
    quote_subparsers = quote_parser.add_subparsers(dest="quote_command", required=True)
    dry_run = quote_subparsers.add_parser(
        "dry-run", help="Compute a four-sided pre-game quote plan."
    )
    dry_run.add_argument("--mid", type=float, required=True, help="Current market midpoint.")
    dry_run.add_argument("--fair", type=float, required=True, help="Your fair probability.")
    dry_run.add_argument(
        "--size-per-order", type=int, default=500, help="Resting shares per order."
    )
    dry_run.add_argument(
        "--max-reward-spread-cents",
        type=float,
        default=2.5,
        help="Market reward spread in cents.",
    )
    dry_run.set_defaults(func=command_quote_dry_run)

    return parser


def print_json(payload: Any) -> None:
    print(json.dumps(payload, indent=2, sort_keys=True))


def command_doctor(_: argparse.Namespace, settings: Settings) -> int:
    payload = {
        "python_version": platform.python_version(),
        "project_name": settings.project_name,
        "app_env": settings.app_env,
        "log_level": settings.log_level,
        "dry_run": settings.dry_run,
        "clob_api_url": settings.clob_api_url,
        "gamma_api_url": settings.gamma_api_url,
        "enable_trading": settings.enable_trading,
        "enable_live_orders": settings.enable_live_orders,
        "enable_simulation": settings.enable_simulation,
        "safe_mode": not settings.enable_live_orders and not settings.enable_trading,
    }
    print_json(payload)
    return 0


def command_markets_show(args: argparse.Namespace, settings: Settings) -> int:
    payload = market_by_slug(args.slug, settings)
    summary = {
        "id": payload.get("id"),
        "slug": payload.get("slug"),
        "question": payload.get("question"),
        "best_bid": payload.get("bestBid"),
        "best_ask": payload.get("bestAsk"),
        "spread": payload.get("spread"),
        "rewards_min_size": payload.get("rewardsMinSize"),
        "rewards_max_spread": payload.get("rewardsMaxSpread"),
        "fees_enabled": payload.get("feesEnabled"),
        "event_start_time": payload.get("eventStartTime"),
        "tokens": payload.get("clobTokenIds"),
    }
    print_json(summary)
    return 0


def command_rewards_current(_: argparse.Namespace, settings: Settings) -> int:
    payload = rewards_current(settings)
    print_json(payload)
    return 0


def command_rewards_search(args: argparse.Namespace, settings: Settings) -> int:
    payload = rewards_search(args.query, args.limit, settings)
    print_json(payload)
    return 0


def command_book_show(args: argparse.Namespace, settings: Settings) -> int:
    payload = book_by_token(args.token_id, settings)
    summary = {
        "asset_id": payload.get("asset_id"),
        "best_bid": payload.get("bids", [{}])[-1] if payload.get("bids") else None,
        "best_ask": payload.get("asks", [{}])[-1] if payload.get("asks") else None,
        "bid_levels": len(payload.get("bids", [])),
        "ask_levels": len(payload.get("asks", [])),
        "min_order_size": payload.get("min_order_size"),
        "tick_size": payload.get("tick_size"),
    }
    print_json(summary)
    return 0


def command_quote_dry_run(args: argparse.Namespace, _: Settings) -> int:
    plan = four_side_quote_plan(
        mid=args.mid,
        fair=args.fair,
        size_per_order=args.size_per_order,
        max_reward_spread_cents=args.max_reward_spread_cents,
    )
    payload = {
        "yes_bid": plan.yes_bid,
        "yes_ask": plan.yes_ask,
        "no_bid": plan.no_bid,
        "no_ask": plan.no_ask,
        "bucket_one_size": plan.bucket_one_size,
        "bucket_two_size": plan.bucket_two_size,
        "edge_vs_mid_cents": plan.edge_vs_mid_cents,
        "skew_cents": plan.skew_cents,
    }
    print_json(payload)
    return 0


def main(argv: list[str] | None = None) -> int:
    settings = Settings.from_env()
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return args.func(args, settings)
    except HttpRequestError as exc:
        parser.exit(1, f"{exc}\n")


if __name__ == "__main__":
    raise SystemExit(main())
