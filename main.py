"""Write one honest, checkable 2027 prediction about Bitcoin and AI agents."""

import os

LINE = (
    "60% likely: by Dec 2027 a major AI-agent platform will let agents "
    "hold and spend bitcoin directly, yet under 5% of agent-to-agent "
    "payments will use BTC rather than stablecoins."
)


def main() -> None:
    # The gate allows at most 200 characters; fail loudly rather than
    # silently shipping an over-long prediction if the line is edited.
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"prediction must be 1-200 characters, got {len(LINE)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
