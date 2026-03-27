# 05. Chat va Kommunikatsiya (Chat Place)

---

## Kommunikatsiya Arxitekturasi

APEX Club uchta asosiy kommunikatsiya qatlamiga ega:

```
1. Jamoat kanali    →  Barcha uchun ochiq (Instagram, Telegram)
2. A'zolik kanali   →  Faqat to'liq to'lagan a'zolar ($1,000/yil)
3. Deal kanali      →  Aktiv investitsiya davomida (deal-specific)
```

---

## Telegram Ekotizimi (Asosiy Platform)

### Kanal 1: @apexclubuz (Ommaviy Kanal)
- **Tur:** Bir tomonlama kanal (faqat post)
- **Kontent:** Tadbir e'lonlari, muvaffaqiyat keyslar, startup yangiliklari
- **Maqsad:** Auditoriya o'stirish, brand awareness
- **Chastota:** Kuniga 1-2 post

### Kanal 2: APEX Members Chat (Maxfiy Guruh)
- **Tur:** Yopiq guruh (invite-only)
- **Kirish:** Faqat $1,000 badal to'lganlar
- **Kontent:**
  - Kelgusi pitch uchun biznes profillari
  - A'zolar o'rtasida savol-javob
  - Tadbir tafsilotlari va logistika
  - Eksklyuziv takliflar va imkoniyatlar
- **Moderatsiya:** BD Manager + bot

### Kanal 2b: Rotary × APEX Bridge Chat (Miroda boshqaradi)
- **Tur:** Yopiq guruh
- **Ishtirokchilar:** Rotary/Rotaract a'zolari + APEX investorlari
- **Kontent:**
  - Ijtimoiy startap pitch imkoniyatlari
  - Rotary Foundation grant yangiliklari
  - Xalqaro hamkorlik takliflari
  - CSR loyiha e'lonlari
- **Moderatsiya:** Miroda (Rotary Koordinatori)

### Kanal 3: Deal Rooms (Vaqtinchalik Guruhlar)
- **Tur:** Har bir deal uchun alohida guruh
- **Ishtirokchilar:** Investor + Biznes egasi + APEX moderator
- **Maqsad:** Due diligence, muzokaralar, shartnoma
- **Muddat:** Deal yakunlanguncha aktiv

---

## Bot Funksionalligi (Telegram Bot)

**@apexclub_bot** quyidagi funksiyalarni bajaradi:

### Taqdimotchilar uchun:
```
/apply         — Casting arizasi topshirish
/status        — Ariza holati tekshirish
/brief         — Pitch brief va ko'rsatmalar olish
/schedule      — Casting vaqtini ko'rish
```

### Investorlar uchun:
```
/membership    — A'zolik ma'lumotlari va to'lov
/upcoming      — Kelgusi tadbir va biznes profillari
/portfolio     — Investitsiyalarim ro'yxati
/contact       — Moderator bilan bog'lanish
```

### Miroda (Rotary Koordinatori) uchun:
```
/rotary_grant  — Rotary Foundation grant imkoniyatlari
/social_pitch  — Ijtimoiy startapni ro'yxatga olish
/rotary_net    — Rotary xalqaro sheriklar bazasi
/grant_status  — Grant ariza holati
```

---

## Boshqa Platformalar

### Instagram: @apexclub.uz
- **Format:** Reels, Stories, Carousels
- **Kontent:** Behind-the-scenes, pitch highlights, investor quotes
- **Maqsad:** Brand building, taqdimotchi jalb qilish

### LinkedIn: APEX Club Uzbekistan
- **Maqsad:** Korporativ a'zolar, xalqaro investorlar
- **Kontent:** Biznes keyslar, mintaqaviy investitsiya tahlillari
- **Chastota:** Haftada 3-4 post

### YouTube: APEX Club
- **Kontent:**
  - Pitch highlight videolari (ruxsat bilan)
  - "APEX Talk" — investor intervyu seriyasi
  - "Pitch School" — taqdimot ko'nikmasi o'rgatish
- **Chastota:** Oyda 4-6 video

---

## Kommunikatsiya Matritsi

| Xabar Turi | Kanal | Mas'ul | Vaqt |
|---|---|---|---|
| Tadbir e'loni | Telegram kanal + Instagram | CMO | 2 hafta oldin |
| Biznes profillari | Members Chat | BD Manager | Tadbir kuni -3 |
| Pitch natijalari | Members Chat + Ommaviy | CMO | Tadbir kuni |
| Deal Room ochilishi | Alohida guruh | BD Manager | Tadbir dan keyin |
| Oylik Newsletter | Email + Telegram | CMO | Har oy 1-si |
| Treninglar va webinarlar | Members Chat | COO | Hafta oldin |

---

## CRM va Ma'lumot Bazasi

**Tavsiya etiladigan vositalar:**
- **Notion** — A'zolar bazasi, kontent kalendarı
- **Airtable** — Pitch pipeline, deal tracking
- **Mailchimp / Sendinblue** — Email marketing
- **Trello / Asana** — Jamoa vazifalari

---

## Muloqot Standartlari

### Javob berish vaqti:
- Telegram bot: Darhol (avtomatik)
- Call Center: 2 soat ichida
- Email: 24 soat ichida
- Deal aloqasi: 4 soat ichida

### Ton:
- Professionallik bilan do'stona
- O'zbek va Rus tillarida (inglizcha variantlar ham)
- Aniq, qisqa, harakatga chorlovchi
