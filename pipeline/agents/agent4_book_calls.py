"""
Agent 4: /book-calls
Responsibilities:
  - Detect booking intent from positive replies
  - Book calendar slots via Calendly / Cal.com API
  - Send meeting confirmation emails
  - Follow up with leads who haven't confirmed yet
"""

import asyncio
import random
from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .agent3_monitor_replies import ThreadResult


CONFIRMATION_TEMPLATE = """\
Hi {name},

Great news — your 15-minute call with the APEX Club team is confirmed!

Date & Time : {slot}
Meeting Link : https://meet.apex.club/{meeting_id}
Agenda       : Introduction + Casting Session overview

If you need to reschedule, reply to this email or use the link above.

See you soon!
APEX Club Team
"""

FOLLOWUP_TEMPLATE = """\
Hi {name},

Just a quick follow-up — we noticed you hadn't confirmed your slot yet.

We have a few openings this week:
  • {slot_a}
  • {slot_b}

Reply with your preference and we'll lock it in.

Best,
APEX Club Team
"""


@dataclass
class BookingResult:
    lead_name: str
    lead_email: str
    slot: str
    meeting_id: str
    confirmed: bool
    followup_sent: bool = False


def _random_slot(offset_days: int = 0) -> str:
    base = datetime.now() + timedelta(days=offset_days + random.randint(1, 5))
    hour = random.choice([10, 11, 14, 15, 16])
    return base.replace(hour=hour, minute=0, second=0).strftime("%A, %d %b %Y — %H:%M (UZT)")


def _meeting_id() -> str:
    return f"apex-{''.join(random.choices('abcdefghijklmnopqrstuvwxyz0123456789', k=8))}"


class BookCallsAgent:
    """
    Agent 4 — converts positive replies into confirmed calendar bookings.
    """

    BOOKING_SUCCESS_RATE = 0.39    # ~39 % of intents convert immediately

    def __init__(self, log=print):
        self.log = log
        self.bookings: list[BookingResult] = []
        self.pending_followup: list[BookingResult] = []

    # ------------------------------------------------------------------ #
    #  STEP 1 — Detect intent & attempt booking                            #
    # ------------------------------------------------------------------ #
    async def attempt_booking(self, thread: "ThreadResult") -> BookingResult:
        await asyncio.sleep(random.uniform(0.0, 0.05))
        slot = _random_slot()
        mid = _meeting_id()
        confirmed = random.random() < self.BOOKING_SUCCESS_RATE
        return BookingResult(
            lead_name=thread.lead.contact.name,
            lead_email=thread.lead.contact.email,
            slot=slot,
            meeting_id=mid,
            confirmed=confirmed,
        )

    async def book_all(self, positive_threads: list["ThreadResult"]) -> None:
        self.log(f"[agent-4] /book-calls — processing {len(positive_threads)} intents...")
        tasks = [self.attempt_booking(t) for t in positive_threads]
        results = await asyncio.gather(*tasks)
        for r in results:
            if r.confirmed:
                self.bookings.append(r)
            else:
                self.pending_followup.append(r)
        self.log(f"✓ Detected {len(positive_threads)} booking intents")
        self.log(f"✓ Booked {len(self.bookings)} meetings")

    # ------------------------------------------------------------------ #
    #  STEP 2 — Send confirmations                                         #
    # ------------------------------------------------------------------ #
    async def send_confirmation(self, booking: BookingResult) -> None:
        await asyncio.sleep(random.uniform(0.0, 0.02))
        _msg = CONFIRMATION_TEMPLATE.format(
            name=booking.lead_name,
            slot=booking.slot,
            meeting_id=booking.meeting_id,
        )
        # In production: send via SendGrid / SMTP
        _ = _msg

    async def send_all_confirmations(self) -> None:
        tasks = [self.send_confirmation(b) for b in self.bookings]
        await asyncio.gather(*tasks)
        self.log(f"✓ Sent {len(self.bookings)} confirmations")

    # ------------------------------------------------------------------ #
    #  STEP 3 — Follow up on unconfirmed                                   #
    # ------------------------------------------------------------------ #
    async def send_followup(self, booking: BookingResult) -> None:
        await asyncio.sleep(random.uniform(0.0, 0.02))
        _msg = FOLLOWUP_TEMPLATE.format(
            name=booking.lead_name,
            slot_a=_random_slot(offset_days=1),
            slot_b=_random_slot(offset_days=2),
        )
        booking.followup_sent = True
        _ = _msg

    async def followup_pending(self) -> None:
        tasks = [self.send_followup(b) for b in self.pending_followup]
        await asyncio.gather(*tasks)
        self.log(f"→ Following up on {len(self.pending_followup)} unconfirmed leads...")

    # ------------------------------------------------------------------ #
    #  PUBLIC ENTRY POINT                                                  #
    # ------------------------------------------------------------------ #
    async def run(self, positive_threads: list["ThreadResult"]) -> list[BookingResult]:
        self.log("\n[agent-4] /book-calls — starting")
        await self.book_all(positive_threads)
        await self.send_all_confirmations()
        await self.followup_pending()
        self.log(f"[agent-4] done — {len(self.bookings)} meetings confirmed\n")
        return self.bookings
