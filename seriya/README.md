# KUNLIK HIKOYA — 5 qism (2026-12-22 dan, sahifa egasining qarori 2026-12-21)
Egasi: "bir kunda 5 ta video — bitta uzun hikoyaning 5 ta qismi. Har doim qiziq joyida tugasin, oxirgi qism — zo'r final. Har qismda video nomi va nechanchi qismligi ko'rinib tursin; muqovada nom doim bir xil, faqat qismi farqlansin. Tavsifda shu qism aynan nima haqida ekani yozilsin."
Bu rejim avvalgi kunlik rejani (9:00 fakt, 13:20 asosiy, 15:00 o'yin, 18:00 trend, 16:30/19:00 qo'shimcha) TO'LIQ almashtiradi. Eski turlar faqat zaxira: qism fayli umuman bo'lmasa.

| Vaqt | Qism | Kim joylaydi |
|---|---|---|
| 9:00 | 1 | asosiy vazifa (8:45) |
| 13:20 | 2 | asosiy vazifa (12:45) |
| 15:00 | 3 | asosiy vazifa (14:45) |
| 16:30 | 4 | qo'shimcha vazifa (16:15) |
| 18:00 | 5 — FINAL | asosiy vazifa (17:45) |
19:00 da video YO'Q.

## Joylash
Papka: seriya/<YYYY-MM-DD>_<nom>/ — qismN.mp4, muqovaN.jpg, tavsifN.txt. Yangisini yasama, aynan shuni joyla.
- instagram_create_video_post: video_url=.../main/seriya/<papka>/qismN.mp4, **cover_url=.../main/seriya/<papka>/muqovaN.jpg (thumb_offset BERMA)**, share_to_feed=true, caption = tavsifN.txt matni aynan. Keyin shu video story'ga (60 s dan qisqa bo'lsa).
- Faqat ketma-ket. Oldingi qism chiqmagan bo'lsa — avval o'shani joyla, keyingisi ~1 soatdan keyin yoki keyingi slotda. joylanganlar.md ga "HIKOYA <nom> N/5" qatori.

## Hikoya yozish (har kuni kechqurun ertangi kun uchun)
- 5 qism, har biri 8 sahna + avtomatik reklama, 65-90 so'z (~35-50 s, 60 s dan oshmasin). O'zimiz o'ylab topgan, ibratli, oilaviy; siyosat, din, qo'rqinchli zo'ravonlik, real odamlar, ismlar YO'Q. Mavzu, joy va qahramonlar har kuni boshqa (joylanganlar.md ni ko'r). Janrlar almashsin: sir, sarguzasht, do'stlik, oila, kulgili, fantastik, "nima qilgan bo'lardingiz".
- Har qism: 1-sahna — zarba (hook, ovozi ham birinchi soniyadan); 7-sahna — kutilmagan burilish; 8-sahna ("cliff":1) — ENG QIZIQ joyida uziladi, ovozda "Davomi N-qismda!". Har qism yangi odamga ham tushunarli bo'lsin.
- Final (5-qism, "final":1): kutilmagan, lekin mantiqli yechim + hissiyot + ulashishga sabab ("... do'stingizga yuboring"). 1-qismdagi hamma savolga javob bersin. AVVAL finalni o'yla, keyin 1-4 ni yoz.
- "mavzu" (tavsifda chiqadi) — shu qism aynan nima haqida, 1-2 gap, yechimini sotmasdan. "savol" — izohga chorlaydi.
- "nom" 2 so'z, har so'z ≤8 harf (muqovaga sig'sin). "muqova" — butun hikoya uchun BITTA rasm.

## Vosita: tools/seriya.py + tools/seriya.html (namuna: seriya/2026-12-22_sandiq_siri/hikoya.json)
1) hikoya.json yoz → `python3 tools/seriya.py varaq seriya/<papka> N /tmp/vN.jpg` bilan 5 qismni ham ko'zdan kechir (yuz/matn to'silmasin).
2) `VOICE_KEY=.. SEED=<yangi> MUSIC=hikoya python3 tools/seriya.py ovoz seriya/<papka>` (faqat VOICE=ASOSIY; raqamlar so'z bilan; o' g' oddiy apostrof)
3) `python3 tools/seriya.py video seriya/<papka>` ; `python3 tools/seriya.py tavsif seriya/<papka>`
4) mp4, muqova, tavsif, hikoya.json ni commit qil (build/ emas), README.md navbatiga "joylanadi" qatorlarini yoz.
Joylar (bg): qora, ustaxona, qishloq, choyxona, yol, shahar, hovli (qo'shimcha: "tun":1, "kech":1, "tong":1). Qahramonlar (who): yigit, bobo, dost, ona, qiz, bola, boy, siluet; mood: oddiy, kulgi, hayrat, xavotir, xafa, yosh, jiddiy, charchoq; l/r — qo'l nuqtasi [x,y]; "point":1; "kiyim":"#rang"; sahnada "gap": gapirayotgan qahramon raqami (-1 = hech kim; berilmasa yigit).
Narsalar (k): sandiq(locks "yyo", open, glow), kalit(zang, burash, spark, glow), singan, telefon(x_), randa, surat, suratorqa(t), choy(steam), chiroqlar, avtobus, nur, xat(t), varaq(t), emoji(e). Yetmaganini seriya.html ga o'zing chizib qo'sh (yangi joy, qahramon, narsa) — hikoyalar bir-biriga o'xshab qolmasin. sfx: boom, click, click2.

## SIFAT (sahifa egasi, 2026-12-22: "oddiy multfilm bo'lib qolgan — iloji boricha tiniq, real qil, sen eng zo'r mobilografsan")
- Eng yaxshi yo'l: kinodagidek REAL rasmlar (egasi ChatGPT'da chiqaradi; namuna promt: stories/sandiq/Sandiq siri - real rasmlar.txt) + tools/story.py (sekin kamera, yorug'lik). Ertangi hikoya uchun shunday promt faylini tayyorlab, egasiga kechqurun yubor; rasmlar kelsa — rasmli video, kelmasa — seriya.py.
- seriya.py ishlatilsa ham sodda multfilm bo'lmasin: seriya.html da qahramon/joyni boyit (soya, yorug'lik, fon detallari, chuqurlik, chang/zarrachalar, kamera zoom/pan), har kadrni Read bilan "telefonda tiniq va jonli ko'rinadimi?" deb tekshir.
- Kodlash: libx264 -preset slow -crf 16, kadr jpeg quality 97 (vositalarda o'rnatildi, pasaytirma).
