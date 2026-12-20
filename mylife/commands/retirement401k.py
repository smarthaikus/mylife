"""401(k) contribution percentages for the remaining pay periods.

Given pay per period, pay periods left, and year-to-date amounts,
work out the per-paycheck deferral (pre-tax/Roth) that exactly fills
the deferral limit, the expected employer match on it, and the
after-tax (mega backdoor) amount that fills the overall limit.
"""

import argparse


def plan(pay_per_period, periods_left, ytd_deferral=0.0, ytd_match=0.0,
         ytd_after_tax=0.0, deferral_limit=34000.0, overall_limit=83500.0,
         match_rate=0.5):
    if pay_per_period <= 0:
        raise ValueError("pay per period must be positive")
    if periods_left <= 0:
        raise ValueError("pay periods left must be positive")

    deferral_left = max(deferral_limit - ytd_deferral, 0.0)
    match_left = match_rate * deferral_left
    ytd_total = ytd_deferral + ytd_match + ytd_after_tax
    after_tax_left = max(
        overall_limit - ytd_total - deferral_left - match_left, 0.0)

    per_period = {
        "deferral": deferral_left / periods_left,
        "match": match_left / periods_left,
        "after_tax": after_tax_left / periods_left,
    }
    return {
        "per_period": per_period,
        "percent_of_pay": {
            name: amount / pay_per_period * 100
            for name, amount in per_period.items()
        },
        "projected_totals": {
            "deferral": ytd_deferral + deferral_left,
            "match": ytd_match + match_left,
            "after_tax": ytd_after_tax + after_tax_left,
            "overall": ytd_total + deferral_left + match_left
            + after_tax_left,
        },
        "limits": {
            "deferral": deferral_limit,
            "overall": overall_limit,
        },
    }


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="mylife 401k",
        description="401(k) contribution percentages for the remaining "
                    "pay periods. Limits default to 2027 with age-50 "
                    "catch-up: $34,000 deferral, $83,500 overall.")
    parser.add_argument("--pay-per-period", type=float, required=True,
                        help="gross pay per pay period")
    parser.add_argument("--periods-left", type=int, required=True,
                        help="pay periods remaining this year")
    parser.add_argument("--ytd-deferral", type=float, default=0.0)
    parser.add_argument("--ytd-match", type=float, default=0.0)
    parser.add_argument("--ytd-after-tax", type=float, default=0.0)
    parser.add_argument("--deferral-limit", type=float, default=34000.0)
    parser.add_argument("--overall-limit", type=float, default=83500.0)
    parser.add_argument("--match-rate", type=float, default=0.5,
                        help="employer match as a fraction of deferral")
    args = parser.parse_args(argv)

    result = plan(
        pay_per_period=args.pay_per_period,
        periods_left=args.periods_left,
        ytd_deferral=args.ytd_deferral,
        ytd_match=args.ytd_match,
        ytd_after_tax=args.ytd_after_tax,
        deferral_limit=args.deferral_limit,
        overall_limit=args.overall_limit,
        match_rate=args.match_rate,
    )

    print(f"Per paycheck ({args.periods_left} left, "
          f"pay ${args.pay_per_period:,.2f}):")
    for name in ("deferral", "match", "after_tax"):
        amount = result["per_period"][name]
        percent = result["percent_of_pay"][name]
        label = name.replace("_", "-")
        print(f"  {label:<10} ${amount:>10,.2f}  {percent:5.2f}% of pay")
    totals = result["projected_totals"]
    limits = result["limits"]
    print(f"Projected year totals: deferral ${totals['deferral']:,.2f} "
          f"of ${limits['deferral']:,.2f}, overall "
          f"${totals['overall']:,.2f} of ${limits['overall']:,.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
