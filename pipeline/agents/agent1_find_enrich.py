"""
Agent 1: /find + /enrich
Responsibilities:
  - Scrape webinar/event attendee lists
  - Enrich contact data (name, title, company, LinkedIn)
  - Deduplicate records
  - Verify email addresses
"""

import asyncio
import hashlib
import random
import re
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class Contact:
    email: str
    name: str
    title: str
    company: str
    source: str
    linkedin_url: Optional[str] = None
    phone: Optional[str] = None
    verified: bool = False
    enriched: bool = False

    def fingerprint(self) -> str:
        """Unique key for deduplication."""
        return hashlib.md5(self.email.lower().strip().encode()).hexdigest()


class FindEnrichAgent:
    """
    Agent 1 — parallel find + enrich pipeline.
    Emits structured Contact objects for Agent 2.
    """

    WEBINAR_SOURCES = [
        "uzbekistan_startups_webinar_2025",
        "centralasia_investors_summit",
        "apex_club_casting_waitlist",
        "uzstartup_demo_day",
        "silk_road_fintech_forum",
        "tashkent_angel_network",
    ]

    def __init__(self, log=print):
        self.log = log
        self.raw_contacts: list[Contact] = []
        self.enriched_contacts: list[Contact] = []
        self.verified_contacts: list[Contact] = []

    # ------------------------------------------------------------------ #
    #  STEP 1 — Scrape                                                     #
    # ------------------------------------------------------------------ #
    async def scrape_source(self, source: str) -> list[Contact]:
        """Simulate scraping one webinar/event attendee list."""
        await asyncio.sleep(random.uniform(0.3, 0.8))          # network delay
        count = random.randint(400, 600)
        contacts = []
        for i in range(count):
            contacts.append(Contact(
                email=f"lead{i}@{source.replace('_', '')}.uz",
                name=f"User {i}",
                title=random.choice(["CEO", "Founder", "CTO", "Investor", "BD Manager"]),
                company=f"Company_{source}_{i}",
                source=source,
            ))
        self.log(f"  [agent-1] scraped {len(contacts):,} contacts from '{source}'")
        return contacts

    async def scrape_all(self) -> None:
        tasks = [self.scrape_source(s) for s in self.WEBINAR_SOURCES]
        results = await asyncio.gather(*tasks)
        for batch in results:
            self.raw_contacts.extend(batch)
        self.log(f"✓ Scraped {len(self.WEBINAR_SOURCES)} webinar lists  "
                 f"({len(self.raw_contacts):,} raw contacts)")

    # ------------------------------------------------------------------ #
    #  STEP 2 — Enrich                                                     #
    # ------------------------------------------------------------------ #
    async def enrich_contact(self, contact: Contact) -> Contact:
        """Simulate LinkedIn/Clearbit enrichment for one contact."""
        await asyncio.sleep(random.uniform(0.0, 0.02))
        contact.linkedin_url = f"https://linkedin.com/in/{contact.name.lower().replace(' ', '-')}"
        contact.phone = f"+998 9{random.randint(0,9)} {random.randint(100,999)} {random.randint(10,99)} {random.randint(10,99)}"
        contact.enriched = True
        return contact

    async def enrich_all(self) -> None:
        tasks = [self.enrich_contact(c) for c in self.raw_contacts]
        self.enriched_contacts = await asyncio.gather(*tasks)
        self.log(f"✓ Enriched {len(self.enriched_contacts):,} contacts")

    # ------------------------------------------------------------------ #
    #  STEP 3 — Deduplicate                                                #
    # ------------------------------------------------------------------ #
    def deduplicate(self) -> None:
        seen: dict[str, Contact] = {}
        dupes = 0
        for c in self.enriched_contacts:
            fp = c.fingerprint()
            if fp in seen:
                dupes += 1
            else:
                seen[fp] = c
        self.enriched_contacts = list(seen.values())
        self.log(f"✓ Deduplicated {dupes:,} records  "
                 f"({len(self.enriched_contacts):,} unique contacts remain)")

    # ------------------------------------------------------------------ #
    #  STEP 4 — Verify emails                                              #
    # ------------------------------------------------------------------ #
    async def verify_email(self, contact: Contact) -> Contact:
        """Simulate SMTP / Hunter.io email verification."""
        await asyncio.sleep(random.uniform(0.0, 0.03))
        # ~86 % pass rate (realistic bounce threshold)
        contact.verified = random.random() < 0.86
        return contact

    async def verify_all(self) -> None:
        self.log("→ Verifying emails...")
        tasks = [self.verify_email(c) for c in self.enriched_contacts]
        results = await asyncio.gather(*tasks)
        self.verified_contacts = [c for c in results if c.verified]
        self.log(f"✓ Verified emails  ({len(self.verified_contacts):,} deliverable)")

    # ------------------------------------------------------------------ #
    #  PUBLIC ENTRY POINT                                                  #
    # ------------------------------------------------------------------ #
    async def run(self) -> list[Contact]:
        self.log("\n[agent-1] /find + /enrich — starting")
        await self.scrape_all()
        await self.enrich_all()
        self.deduplicate()
        await self.verify_all()
        self.log(f"[agent-1] done — {len(self.verified_contacts):,} clean leads ready\n")
        return self.verified_contacts
