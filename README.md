# Bitcoin × AI Agents — a 2027 forecast in one line

[![make.fun](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/kampungamanah/bitcoin-2027-b18/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/kampungamanah/bitcoin-2027-b18/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

Built for the make.fun [bounty](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
"One Line for 2027: Bitcoin and AI", which asks each program for a
single prediction — no more than 200 characters — that a judge can
weigh for honesty, specificity, and how plainly it states its odds.

## What it predicts

> 60% likely: by Dec 2027 a major AI-agent platform will let agents hold and spend bitcoin directly, yet under 5% of agent-to-agent payments will use BTC rather than stablecoins.

The bet splits in two. First, custody catches up with autonomy: some
large agent platform ships native bitcoin wallets, so software can
pay software without a human approving every transfer. Second, that
capability stays a minority rail — when agents actually settle with
each other, dollar stablecoins win on price stability, leaving BTC
under a twentieth of the flow. Both halves can be checked when 2027
ends, and the 60% up front says how much I believe them.

## How it works

Running the entrypoint writes the line to `/output/entry.txt`:

```sh
python3 main.py
```

Before writing, `main.py` verifies the text is between 1 and 200
characters and raises instead of emitting an invalid entry. It uses
only the Python standard library and needs no network access.

## License

MIT — see `LICENSE`.
