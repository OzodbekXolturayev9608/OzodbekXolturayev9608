"""
Agent 3: /monitor-replies
Responsibilities:
  - Watch all sent email threads for incoming replies
  - Auto-classify replies (positive / objection / unsubscribe / no-reply)
  - Flag objections for human review
  - Emit "booking-ready" signals for Agent 4
"""

import asyncio
import random
from dataclasses import dataclass, field
from enum import Enum
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .agent2_score_draft import ScoredLead


class ReplyClass(str, Enum):
    POSITIVE = "positive"
    OBJECTION = "objection"
    UNSUBSCRIBE = "unsubscribe"
    AUTO_REPLY = "auto_reply"
    NO_REPLY = "no_reply"


OBJECTION_PHRASES = [
    "not interested",
    "not the right time",
    "already have funding",
    "please remove me",
    "too busy",
]

POSITIVE_PHRASES = [
    "sounds interesting",
    "tell me more",
    "let's chat",
    "open to a call",
    "yes please",
    "happy to connect",
]


@dataclass
class ThreadResult:
    lead: "ScoredLead"
    reply_text: str
    classification: ReplyClass
    booking_ready: bool = False
    flagged: bool = False


class MonitorRepliesAgent:
    """
    Agent 3 — continuously polls threads and classifies incoming replies.
    """

    POLL_INTERVAL_SECONDS = 5       # real impl: IMAP idle / webhook
    POSITIVE_RATE = 0.15            # ~15 % reply positive
    OBJECTION_RATE = 0.025          # ~2.5 % objection
    UNSUBSCRIBE_RATE = 0.005

    def __init__(self, log=print):
        self.log = log
        self.threads: list["ScoredLead"] = []
        self.results: list[ThreadResult] = []
        self.positive_replies: list[ThreadResult] = []
        self.flagged_objections: list[ThreadResult] = []

    # ------------------------------------------------------------------ #
    #  STEP 1 — Register threads to watch                                  #
    # ------------------------------------------------------------------ #
    def register_threads(self, sent_emails: list["ScoredLead"]) -> None:
        self.threads = sent_emails
        self.log(f"[agent-3] /monitor-replies — watching {len(self.threads)} threads")

    # ------------------------------------------------------------------ #
    #  STEP 2 — Simulate poll + classify                                   #
    # ------------------------------------------------------------------ #
    def _simulate_reply(self, lead: "ScoredLead") -> tuple[str, ReplyClass]:
        r = random.random()
        if r < self.POSITIVE_RATE:
            text = random.choice(POSITIVE_PHRASES)
            return text, ReplyClass.POSITIVE
        elif r < self.POSITIVE_RATE + self.OBJECTION_RATE:
            text = random.choice(OBJECTION_PHRASES)
            return text, ReplyClass.OBJECTION
        elif r < self.POSITIVE_RATE + self.OBJECTION_RATE + self.UNSUBSCRIBE_RATE:
            return "please unsubscribe me", ReplyClass.UNSUBSCRIBE
        else:
            return "", ReplyClass.NO_REPLY

    def _classify(self, text: str) -> ReplyClass:
        lower = text.lower()
        if any(p in lower for p in POSITIVE_PHRASES):
            return ReplyClass.POSITIVE
        if any(p in lower for p in OBJECTION_PHRASES):
            return ReplyClass.OBJECTION
        if "unsubscribe" in lower:
            return ReplyClass.UNSUBSCRIBE
        if "out of office" in lower or "auto" in lower:
            return ReplyClass.AUTO_REPLY
        return ReplyClass.NO_REPLY

    async def poll_once(self) -> None:
        """One poll cycle across all watched threads."""
        for lead in self.threads:
            reply_text, classification = self._simulate_reply(lead)
            if classification == ReplyClass.NO_REPLY:
                continue
            result = ThreadResult(
                lead=lead,
                reply_text=reply_text,
                classification=classification,
                booking_ready=(classification == ReplyClass.POSITIVE),
                flagged=(classification == ReplyClass.OBJECTION),
            )
            self.results.append(result)
            if result.booking_ready:
                self.positive_replies.append(result)
            if result.flagged:
                self.flagged_objections.append(result)

    # ------------------------------------------------------------------ #
    #  PUBLIC ENTRY POINT                                                  #
    # ------------------------------------------------------------------ #
    async def run(self, sent_emails: list["ScoredLead"]) -> list[ThreadResult]:
        self.register_threads(sent_emails)
        self.log("✓ Watching threads...")
        await self.poll_once()

        pos = len(self.positive_replies)
        obj = len(self.flagged_objections)
        total = len(self.results)

        self.log(f"✓ {pos} positive replies detected")
        self.log(f"✓ Flagged {obj} objections for review")
        self.log(f"→ Auto-classifying {total - pos - obj} remaining replies...")
        self.log(f"[agent-3] done — {pos} leads ready for booking\n")
        return self.positive_replies
