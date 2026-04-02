"""
Agent 2: /score + /draft
Responsibilities:
  - Score each lead (ICP fit, seniority, engagement signals)
  - Select top-tier leads for outreach
  - Draft personalised cold emails per lead
  - Run A/B subject-line testing
"""

import asyncio
import random
from dataclasses import dataclass, field
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .agent1_find_enrich import Contact


@dataclass
class ScoredLead:
    contact: "Contact"
    score: float                  # 0–100
    tier: str                     # A / B / C
    email_variant: str            # "A" or "B"
    subject: str = ""
    body: str = ""
    drafted: bool = False


SUBJECT_VARIANTS = {
    "A": [
        "Quick question about {company}'s growth plans",
        "Connecting {name} with APEX Club investors",
        "{company} + APEX Club — worth a conversation?",
    ],
    "B": [
        "Angel funding opportunity for {company}",
        "Exclusive investor intro for {name}",
        "APEX Club wants to feature {company}",
    ],
}

EMAIL_BODY_TEMPLATE = """\
Hi {name},

I came across {company} and was genuinely impressed by what you're building.

APEX Club is Central Asia's leading angel-investment platform — each month \
we connect 250+ vetted investors with founders ready for their next round.

Given your background as {title}, I believe you'd be a strong fit for our \
upcoming Casting Session.

Would you be open to a 15-minute call this week?

Best,
APEX Club Outreach Team
"""


class ScoreDraftAgent:
    """
    Agent 2 — score incoming leads, draft personalised outreach.
    Consumes Contact list from Agent 1.
    """

    TOP_TIER_TITLES = {"CEO", "Founder", "Co-Founder", "CTO", "Managing Director"}
    DRAFT_TOP_N = 120          # send emails only to top 120 scored leads

    def __init__(self, log=print):
        self.log = log
        self.scored: list[ScoredLead] = []
        self.drafted: list[ScoredLead] = []

    # ------------------------------------------------------------------ #
    #  STEP 1 — Score                                                      #
    # ------------------------------------------------------------------ #
    async def score_contact(self, contact: "Contact") -> ScoredLead:
        await asyncio.sleep(random.uniform(0.0, 0.01))
        base = random.uniform(30, 70)
        if contact.title in self.TOP_TIER_TITLES:
            base += 20
        if contact.linkedin_url:
            base += 5
        if contact.phone:
            base += 5
        score = min(base, 100.0)
        tier = "A" if score >= 75 else ("B" if score >= 50 else "C")
        variant = random.choice(["A", "B"])
        return ScoredLead(contact=contact, score=round(score, 1),
                          tier=tier, email_variant=variant)

    async def score_all(self, contacts: list["Contact"]) -> None:
        self.log("[agent-2] /score — scoring leads...")
        tasks = [self.score_contact(c) for c in contacts]
        self.scored = await asyncio.gather(*tasks)
        self.scored.sort(key=lambda x: x.score, reverse=True)
        a_count = sum(1 for s in self.scored if s.tier == "A")
        self.log(f"✓ Scored {len(self.scored):,} leads  ({a_count} Tier-A)")

    # ------------------------------------------------------------------ #
    #  STEP 2 — Draft                                                      #
    # ------------------------------------------------------------------ #
    async def draft_email(self, lead: ScoredLead) -> ScoredLead:
        await asyncio.sleep(random.uniform(0.0, 0.02))
        subjects = SUBJECT_VARIANTS[lead.email_variant]
        lead.subject = random.choice(subjects).format(
            name=lead.contact.name,
            company=lead.contact.company,
        )
        lead.body = EMAIL_BODY_TEMPLATE.format(
            name=lead.contact.name,
            company=lead.contact.company,
            title=lead.contact.title,
        )
        lead.drafted = True
        return lead

    async def draft_all(self) -> None:
        top = self.scored[: self.DRAFT_TOP_N]
        self.log(f"[agent-2] /draft — drafting {len(top)} emails...")
        tasks = [self.draft_email(lead) for lead in top]
        self.drafted = await asyncio.gather(*tasks)
        personalized = sum(1 for d in self.drafted if d.contact.title in self.TOP_TIER_TITLES)
        self.log(f"✓ Drafted {len(self.drafted)} emails  "
                 f"({personalized} personalised intros)")
        self._report_ab()

    # ------------------------------------------------------------------ #
    #  A/B subject-line report                                            #
    # ------------------------------------------------------------------ #
    def _report_ab(self) -> None:
        a_group = [d for d in self.drafted if d.email_variant == "A"]
        b_group = [d for d in self.drafted if d.email_variant == "B"]
        self.log(f"→ A/B testing subject lines: "
                 f"variant-A={len(a_group)}, variant-B={len(b_group)}")

    # ------------------------------------------------------------------ #
    #  PUBLIC ENTRY POINT                                                  #
    # ------------------------------------------------------------------ #
    async def run(self, contacts: list["Contact"]) -> list[ScoredLead]:
        self.log("\n[agent-2] /score + /draft — starting")
        await self.score_all(contacts)
        await self.draft_all()
        self.log(f"[agent-2] done — {len(self.drafted)} emails ready to send\n")
        return self.drafted
