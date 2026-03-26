# 10. Crowdfunding Strategiyasi

---

## APEX Crowdfunding Nima?

APEX Club tadbirlarida bir investor yetarli kapitalga ega bo'lmasa yoki riskni bo'lishmoqchi bo'lsa, bir nechta a'zo birgalikda investitsiya qiladi. Bu APEX Crowdfunding modeli.

**Farqi:**
- Oddiy crowdfunding: Internet orqali minglab kichik investorlar
- APEX Crowdfunding: Yuzma-yuz uchrashgan, puxta tekshirilgan 5-20 investor birgalikda

---

## Model Tuzilmasi

```
APEX Club Tadbiri
     |
Investor A qiziqdi ($10K) ──┐
Investor B qiziqdi ($20K) ──┤──→ APEX SPV ──→ Biznes
Investor C qiziqdi ($15K) ──┤    (Special
Investor D qiziqdi ($5K)  ──┘     Purpose
                                  Vehicle)
Jami: $50K yagona paket sifatida o'tadi
```

**SPV (Special Purpose Vehicle):**
- Har bir deal uchun alohida yuridik shaxs
- Investorlar SPV orqali ulush oladi
- Biznes faqat bitta shaxs (SPV) bilan shartnoma qiladi

---

## Crowdfunding Jarayoni

### 1-bosqich: Tadbirdagi Qiziqish (Pitch kuni)
- Investor pitch ko'radi va qiziqishini bildiradi
- APEX moderator qiziqish kartasini to'ldiradi
- Minimal: Qancha investitsiya ko'rib chiqilmoqda?

### 2-bosqich: Deal Room (Tadbir + 24-48 soat)
- Qiziquvchi investorlar maxfiy guruhga qo'shiladi
- Biznes egasi batafsil material yuboradi
- Savol-javob sessiyasi (Zoom yoki jonli)

### 3-bosqich: Soft Commit
- Har bir investor miqdorini tasdiqlaydi
- Non-binding letter of intent imzolanadi
- APEX maqsad miqdori yig'ilganini tekshiradi

### 4-bosqich: Due Diligence (1-2 hafta)
- Huquqiy hujjatlar tekshiruvi
- Moliyaviy audit (asosiy)
- Founder background check
- APEX Advisory Board fikri (katta deallar uchun)

### 5-bosqich: SPV Tashkil etish
- Huquqshunos SPV ro'yxatdan o'tkazadi
- Investorlar ulushlarini tasdiqlaydi
- Shartnomalar imzolanadi

### 6-bosqich: Kapital O'tkazish
- Investorlar SPV hisobiga pul o'tkazadi
- SPV biznes hisobiga o'tkazadi
- Closing hudujatlar tayyorlanadi

### 7-bosqich: Post-Investment Monitoring
- Choraklik hisobotlar
- APEX Members Chat orqali yangiliklar
- Chiqish strategiyasi (exit) belgilanadi

---

## Crowdfunding Shartlari

| Mezon | Qiymat |
|---|---|
| Minimum investitsiya (bir investor) | $5,000 |
| Minimum deal hajmi | $25,000 |
| Maksimum investor soni (bir deal) | 20 kishi |
| APEX komissiyasi | 2-5% (deal hajmiga qarab) |
| Due diligence muddati | 5-15 kun ish kuni |
| Kapital o'tkazish muddati | 30 kun (soft commit dan) |

---

## Qonuniy Asoslar (O'zbekiston)

**E'tibor bering:**
- O'zbekistonda angel investitsiya va crowdfunding regulatsiyasi rivojlanmoqda
- SPV sifatida MChJ (mas'uliyati cheklangan jamiyat) tashkil etiladi
- Investitsiya shartnomalari yuridik tekshiruvdan o'tishi shart
- Soliq maslahatchi bilan ishlash tavsiya etiladi

**Kerakli hujjatlar:**
- [ ] Investitsiya shartnomasi (template tayyor)
- [ ] SPV (MChJ) ta'sis hujjatlari
- [ ] Ishtirokchilar shartnomasi (SHA)
- [ ] Disclosure dokumenti (risklar haqida)

---

## APEX Crowdfunding Platformasi (Texnik)

**Bosqich 1 (Minimal — 0-6 oy): Telegram + Google Sheets**
- Deal tracking: Google Sheets
- Kommunikatsiya: Telegram Deal Room
- Shartnomalar: PDF + Telegram imzolash

**Bosqich 2 (6-18 oy): Custom Web Platform**
- apexclub.uz/deals — deal board
- Investor kabineti (portfel ko'rish)
- Elektron imzo integratsiyasi
- Avtomatik hisobot generatsiya

**Bosqich 3 (18+ oy): Litsenziyalangan Platforma**
- Moliyaviy regulyator ruxsati
- To'liq crowdfunding platforma
- Xalqaro investorlar uchun imkoniyat

---

## Muvaffaqiyat Keyslar (Maqsad)

### Yil 1 Maqsad:
- 10-15 ta muvaffaqiyatli deal
- O'rtacha deal hajmi: $30,000–$100,000
- Jami jalb qilingan kapital: $500,000+
- APEX komissiyasi: $15,000–$25,000

### Yil 3 Maqsad:
- 50+ deal yiliga
- O'rtacha deal hajmi: $75,000–$300,000
- Jami jalb qilingan kapital: $5,000,000+
- APEX komissiyasi: $150,000+

---

## Risklarni Boshqarish

| Risk | Ehtimollik | Ta'sir | Yumshatish |
|---|---|---|---|
| Biznes muvaffaqiyatsiz bo'ladi | O'rta | Yuqori | Puxta due diligence, diversifikatsiya |
| Huquqiy kelishmovchilik | Past | Yuqori | Aniq shartnomalar, yuridik maslahat |
| Kapital qaytmaydi | Past-O'rta | Yuqori | Investor onboarding + risk disclosure |
| Regulyator cheklov | Past | O'rta | Huquqshunos bilan ishlash |

---

## Investor Onboarding (Crowdfunding Uchun)

Har bir investordan imzolash talab etiladi:
- [ ] Akkreditsatsiya deklaratsiyasi (daromad/kapital tasdiqi)
- [ ] Risk disclosure formi
- [ ] Anti-money laundering (AML) forma
- [ ] Investitsiya maqsadlari anketa
