#!/usr/bin/env python3
"""The First $1,000 Playbook: one concrete, honest week-one plan."""

PLAYBOOK = """Sell one fix, not "AI services": missed-call text-back + booking page for dentists, plumbers, salons.
Day 1: Agent lists 100 nearby firms with no online booking, builds a demo from one firm's services/hours, drafts a 3-line pitch. Cost $0: free agent tier, free hosting, your phone.
Days 2-3: Call/visit 40/day; agent scripts objections, logs replies. Demo live: "Missed calls get an instant text + booking link." $250 setup, $0/month month one. Expect ~5 real talks per 40, 1-2 yeses; most say no.
Day 4: 4 buyers x $250 = $1,000. Each pays a Stripe/PayPal link before you customize anything; it settles in 1-2 days, inside the week.
Days 5-7: Agent clones the demo per client, swaps logo/hours, tests booking, drafts a 2-min handover video. Deliver fast; ask each for a referral.
No ads, inventory, or guarantee: volume, demo before pitch, payment before work. Short? Repeat days 2-3."""


def main() -> None:
    assert len(PLAYBOOK) <= 900, f"playbook is {len(PLAYBOOK)} chars, over 900"
    print(PLAYBOOK)


if __name__ == "__main__":
    main()
