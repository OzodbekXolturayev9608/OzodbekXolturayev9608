#!/usr/bin/env python3
"""
Entry point — run the full APEX Club outreach pipeline.

Usage:
    python -m pipeline.run
    # or
    python pipeline/run.py
"""

import asyncio
import sys
import os

# Allow running as a script from repo root
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pipeline.orchestrator import OutreachOrchestrator


async def main() -> None:
    orchestrator = OutreachOrchestrator(verbose=True)
    report = await orchestrator.run()
    # Exit with non-zero if no meetings were booked (useful in CI)
    if report.booked_meetings == 0:
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
