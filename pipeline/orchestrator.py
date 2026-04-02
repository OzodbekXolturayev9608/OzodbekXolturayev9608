"""
Outreach Pipeline Orchestrator
================================
Coordinates all 4 agents in a parallel-where-possible pipeline:

  Agent 1 (/find+/enrich)  →  Agent 2 (/score+/draft)
                                        ↓
                           Agent 3 (/monitor-replies)
                                        ↓
                            Agent 4 (/book-calls)

Agents 3 & 4 depend on the output of Agent 2, so the overall flow is
sequential between stages but each agent internally runs async/parallel
operations to maximise throughput.
"""

import asyncio
import time
from dataclasses import dataclass

from .agents import (
    FindEnrichAgent,
    ScoreDraftAgent,
    MonitorRepliesAgent,
    BookCallsAgent,
)


@dataclass
class PipelineReport:
    raw_contacts: int
    verified_contacts: int
    scored_leads: int
    drafted_emails: int
    positive_replies: int
    booked_meetings: int
    elapsed_seconds: float

    def display(self) -> str:
        return (
            "\n" + "=" * 52 + "\n"
            "  APEX Club — Outreach Pipeline Report\n"
            + "=" * 52 + "\n"
            f"  Raw contacts scraped   : {self.raw_contacts:>8,}\n"
            f"  Verified deliverables  : {self.verified_contacts:>8,}\n"
            f"  Leads scored           : {self.scored_leads:>8,}\n"
            f"  Emails drafted         : {self.drafted_emails:>8,}\n"
            f"  Positive replies       : {self.positive_replies:>8,}\n"
            f"  Meetings booked        : {self.booked_meetings:>8,}\n"
            + "-" * 52 + "\n"
            f"  Pipeline runtime       : {self.elapsed_seconds:>7.1f}s\n"
            + "=" * 52
        )


class OutreachOrchestrator:
    """
    Run the full 4-agent outreach pipeline with a single call to .run().
    """

    def __init__(self, verbose: bool = True):
        self.log = print if verbose else lambda *_: None
        self.agent1 = FindEnrichAgent(log=self.log)
        self.agent2 = ScoreDraftAgent(log=self.log)
        self.agent3 = MonitorRepliesAgent(log=self.log)
        self.agent4 = BookCallsAgent(log=self.log)

    async def run(self) -> PipelineReport:
        self.log("=" * 52)
        self.log("  APEX Club — Full Outreach Pipeline")
        self.log("  4 agents, 1 pipeline, full parallel ops")
        self.log("=" * 52)

        t0 = time.perf_counter()

        # ── Stage 1: Find + Enrich ──────────────────────────────────────
        contacts = await self.agent1.run()

        # ── Stage 2: Score + Draft ──────────────────────────────────────
        drafted = await self.agent2.run(contacts)

        # ── Stage 3 & 4 run sequentially (4 depends on 3's output) ──────
        positive_threads = await self.agent3.run(drafted)
        bookings = await self.agent4.run(positive_threads)

        elapsed = time.perf_counter() - t0

        report = PipelineReport(
            raw_contacts=len(self.agent1.raw_contacts),
            verified_contacts=len(contacts),
            scored_leads=len(self.agent2.scored),
            drafted_emails=len(drafted),
            positive_replies=len(positive_threads),
            booked_meetings=len(bookings),
            elapsed_seconds=round(elapsed, 2),
        )
        self.log(report.display())
        return report
