# APEX Club — Angel Pitch Exchange
### O'zbekiston va Markaziy Osiyoning Yetakchi Investitsiya Klubi

---

## Loyiha Haqida

**APEX Club** — O'zbekiston va Markaziy Osiyo bo'ylab istalgan biznes angel investorlar oldida taqdimot qilib, mablag' jalb qila oladigan platforma va eksklyuziv investitsiya klubi.

> **APEX** = **A**ngel **P**itch **Ex**change

---

## Asosiy Ko'rsatkichlar

| Ko'rsatkich | Ma'lumot |
|---|---|
| Tadbir hajmi | 250 kishi bir vaqtda |
| A'zolik badali | $1,000 / yillik |
| Yig'ilish chastotasi | Oyda 1-2 marta |
| Casting joyi | Uzcore Ofisi |
| Call Center | Sarbon Universiteti Talabalari |
| Taqdimotchi talabi | Biznes Egasi yoki CEO |

---

## Hujjatlar

- [01. Loyiha Nomi va Brending](./docs/01_loyiha_nomi.md)
- [02. Funksiya va Foydalar](./docs/02_funksiya_foydalar.md)
- [03. Mijoz Portreti](./docs/03_mijoz_portreti.md)
- [04. Jamoa Tarkibi](./docs/04_jamoa.md)
- [05. Chat va Kommunikatsiya](./docs/05_chat_kommunikatsiya.md)
- [06. Ro'yxatdan O'tish (Registration)](./docs/06_registratsiya.md)
- [07. Call Center](./docs/07_call_center.md)
- [08. Casting Jarayoni](./docs/08_casting.md)
- [09. Moliyalashtirish Rejasi](./docs/09_moliyalashtirish.md)
- [10. Crowdfunding Strategiyasi](./docs/10_crowdfunding.md)

---

## Biznes Jarayon Diagrammasi (FigJam)

[FigJam'da ko'rish va tahrirlash](https://www.figma.com/online-whiteboard/create-diagram/5066d18b-6c7f-4d47-8a1a-c445854196a8?utm_source=claude&utm_content=edit_in_figjam)

---

## Multi-Agent Outreach Pipeline

APEX Club lead-generation va outreach jarayonini to'liq avtomatlashtiruvchi **4 ta parallel agent**:

```
Agent 1  /find + /enrich        → 3,000 kontakt yig'ish, boyitish, tasdiqlash
Agent 2  /score + /draft        → 120 ta yuqori ball leads uchun email tayyorlash
Agent 3  /monitor-replies       → 120 ta thread kuzatish, javoblarni klassifikatsiya
Agent 4  /book-calls            → Ijobiy javoblar bo'yicha uchrashuv belgilash
```

### Ishga tushirish

```bash
python -m pipeline.run
```

### Pipeline arxitekturasi

```
pipeline/
├── run.py                        # Kirish nuqtasi
├── orchestrator.py               # 4 agentni muvofiqlashtiradi
└── agents/
    ├── agent1_find_enrich.py     # Scrape → Enrich → Dedup → Verify
    ├── agent2_score_draft.py     # Score → Draft → A/B test
    ├── agent3_monitor_replies.py # Watch → Classify → Flag
    └── agent4_book_calls.py      # Intent → Book → Confirm → Follow-up
```

### Natija (namuna chiqish)

```
====================================================
  APEX Club — Outreach Pipeline Report
====================================================
  Raw contacts scraped   :    3,000+
  Verified deliverables  :    2,500+
  Leads scored           :    2,500+
  Emails drafted         :      120
  Positive replies       :       18
  Meetings booked        :        7
----------------------------------------------------
  Pipeline runtime       :     ~2.5s
====================================================
```
