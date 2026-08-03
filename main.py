#!/usr/bin/env python3
import sys
import argparse
import logging
from src.pipeline import run_customer_discovery_pipeline
import config

def main():
    parser = argparse.ArgumentParser(
        description="Blinkit Customer Discovery Engine - Multi-Agent Research CLI"
    )
    parser.add_argument(
        "--brands",
        nargs="+",
        default=config.ECOSYSTEM_BRANDS,
        help="List of quick commerce brands to ingest and analyze (default: Blinkit Zepto Instamart BigBasket 'Amazon Fresh')"
    )
    parser.add_argument(
        "--count",
        type=int,
        default=50,
        help="Maximum review count to harvest per platform channel (default: 50)"
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable detailed debug logging"
    )

    args = parser.parse_args()

    log_level = logging.DEBUG if args.verbose else logging.INFO
    logging.basicConfig(
        level=log_level,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    print("\n" + "=" * 70)
    print(" BLINKIT AI-POWERED CUSTOMER DISCOVERY ENGINE ")
    print("=" * 70)
    print(f" Target Brands: {args.brands}")
    print(f" Harvest Count / Channel: {args.count}")
    print("=" * 70 + "\n")

    summary = run_customer_discovery_pipeline(
        brands=args.brands,
        count_per_channel=args.count
    )

    print("\n" + "=" * 70)
    print(" PIPELINE COMPLETED SUCCESSFULLY ")
    print("=" * 70)
    print(f" Raw Feedback Ingested : {summary.get('raw_feedback_count')}")
    print(f" Clean Relevant Items  : {summary.get('clean_feedback_count')}")
    print(f" Topic Clusters Found  : {summary.get('clusters_count')}")
    print(f" Customer Personas     : {summary.get('personas_count')}")
    print(f" Product Opportunities : {summary.get('opportunities_count')}")
    print("=" * 70 + "\n")

if __name__ == "__main__":
    main()
