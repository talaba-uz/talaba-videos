# talaba-videos

> **⛔ JOYLASH TO'XTATILGAN (sahifa egasi, 2027-01-01 ~14:00): "Instagramga video joylashni to'xtat, o'zim aytmagunimcha video joylama."** Hech bir vazifa Instagramga reels ham, story ham JOYLAMAYDI — navbatda "joylanadi" qatori bo'lsa ham. Joylovchi avtomatik vazifalar o'chirildi. Faqat egasi jonli suhbatda o'zi aytsa qayta boshlanadi.

> **SAHIFA EGASINING KO'RSATMASI (2026-12-21 06:30):** 2026-12-21 kuni ertalabki 8:45 HISOBOTI YUBORILMAYDI (SendUserMessage ham, PushNotification ham yo'q) — egasi: "bugunchalik hisobot kerak emas, xato-kamchiliklarni o'zing to'g'rilab video qo'y". Statistika va video ishlari odatdagidek. Hisobot 2026-12-21 20:00 da jonli suhbatda beriladi. Postlar orasida kamida ~1.5 soat bo'lsin (12-20 da 6 post → biri 0 ko'rish oldi).


Instagram @talaba__uz uchun Reels videolar. Videolar `main` tarmog'ida turadi, Instagram ularni
`https://raw.githubusercontent.com/talaba-uz/talaba-videos/main/<fayl>.mp4` havolasidan oladi.

## Video yasash
```
pip install --break-system-packages edge-tts playwright numpy
VOICE=madina SEED=3 python3 tools/make_video.py scenes/v1.json chiqish.mp4   # VOICE=madina yoki sardor
```
- Ovoz: uz-UZ-SardorNeural (rate -4%, pitch -2Hz) + EQ/kompressor; speech.platform.bing.com ruxsat etilgan bo'lishi kerak.
- Fon musiqa: tools/music.py (o'zimiz sintez qilamiz, mualliflik huquqi muammosiz), SEED har videoda boshqa.
  MUSIC=lofi (standart) | yangiyil (Jingle Bells kuyi, qo'ng'iroqchalar — Yangi yil videolari uchun) | quiz (soat chiqillashi — savol-javob o'yinlari uchun). Musiqani ora-sira almashtirib turing.
- Har kuni 3 xil mavzu: fakt (faqat to'g'ri fakt), kulgili, trend. Oxirida qisqa reklama, narxsiz.
- Ovozlar: Madina/Sardor to'xtatilgan (2026-12-20). VOICE=madina/sardor, A/B/C/D ISHLATILMASIN.

## Ovoz (2026-12-20 dan) — FAQAT VOICE=ASOSIY
Sahifa egasining o'z ovozi (roziligi bilan, 2026-12-20), o' va g' tuzatishlari bilan — egasi eshitib tasdiqladi.
BARCHA videolar (9:00, 13:00, 15:00, 18:00, story) faqat shu ovozda. Boshqa ovoz aralashtirilmaydi, ovoz ustida tajriba qilinmaydi — egasi o'zi aytmaguncha. Namunani qayta so'rash shart emas.
- Namuna shifrlangan holda: tools/voices/asosiy.flac.enc. Kalit claude.ai Project ichidagi `claude/ovoz-kaliti.md` hujjatida.
  make_video.py o'zi ochadi: `VOICE_KEY=<KALIT>` muhit o'zgaruvchisini bering. Qo'lda ochish: `openssl enc -d -aes-256-cbc -pbkdf2 -pass pass:<KALIT> -in tools/voices/asosiy.flac.enc -out /tmp/a.flac && mkdir -p tools/voices/asosiy && ffmpeg -y -v error -i /tmp/a.flac -ar 16000 -ac 1 tools/voices/asosiy/ref.wav`
  Ochilgan wav ni HECH QACHON commit qilma (.gitignore da). Kalitni repoga, tavsifga, hech qayerga yozma.
- Tezlik: +5% (standart, egasi 2026-12-20 da tanladi; RATE ni o'zgartirma).
- Talaffuz uz-UZ (Sardor) TTS'dan olinadi, tembr kNN-VC (tools/vc.py) bilan egasining ovoziga almashtiriladi.
- "o'" tuzatish (2026-12-20): Sardor TTS o' ni oddiy o deb o'qiydi. tools/tts.py so'z vaqtlarini <fayl>.json ga yozadi, vc.py o'-li so'zlardagi unlini egasining o'z [o] tovushi bilan almashtiradi (OFIX=0 o'chiradi).
- "g'" tuzatish (2026-12-20, egasi tanlagan A usul): make_video g'->x nusxani ham yasaydi (s*_x.mp3), vc.py shu nusxani manba qiladi va g' kadrlarini egasining ovozli kadrlaridan moslaydi (GFIX=0 o'chiradi). Logda `o' kadr=N, g' kadr=M` ko'rinadi.
- Ovoz matnida o' va g' ni oddiy apostrof (') bilan yoz.
- O'rnatish (~3 daqiqa): `pip install --break-system-packages torch soundfile praat-parselmouth && pip install --break-system-packages s3prl --no-deps`.
  Og'irliklar (~1.3 GB) birinchi ishga tushishda github.com/bshall/knn-vc releases'dan avtomatik yuklanadi.
- Misol: `MUSIC=yangiyil VOICE=ASOSIY SEED=5 python3 tools/make_video.py scenes/x.json x.mp4` (~1-2 daqiqa).
- Agar ochish/VC ishlamasa: video baribir VOICE=C bilan chiqsin va ertalabki hisobotda aytilsin.
- Shaxs oshkor qilinmaydi: egasining ismi repo, video, tavsif, javoblarda yozilmaydi.

## Video tuzilishi (MAJBURIY, 2026-12-20 dan — egasi: "video na reklamaga, na obunaga undayapti")
Odamlar ~6 s da ketyapti, oxiridagi reklama sahnasini ko'pchilik ko'rmaydi. Shuning uchun:
- Har bir sahnada avtomatik: tepada "🔔 Obuna bo'ling — har kuni yangi", pastda sariq banner "📚 Mustaqil ish, slayd 👉 profilda" (make_video.py, BANNER=1 standart; o'chirma).
- Jami 20-25 s: hook (≤6 so'z, 1-soniyada qiziqtiradi) → 3 ta qisqa fakt/savol → chaqiruv sahnasi → reklama sahnasi.
- Chaqiruv sahnasi ovozi ikkalasini aytadi: "Do'stingizga yuboring va obuna bo'ling — ertaga yana bittasi!" (seriyada: "Ertaga — Yangi yilga N-1 kun!").
- Reklama sahnasi ovozi aniq harakatga chaqirsin: "Mustaqil ish yoki slayd kerakmi? Profildagi havola orqali botimizga yozing — birinchi buyurtmaga sovg'a!" (narxsiz).
- Tavsif: 1-qator ulashish chaqiruvi, 2-qator "🔔 Obuna bo'ling — Yangi yilgacha har kuni yangi odat", keyin reklama qatori "📚 Mustaqil ish, slayd, referat — 👆 profildagi havola → bot 🎁 Birinchi buyurtmaga sovg'a".

## YANGI YO'NALISH (2026-12-20 17:30, sahifa egasi: "prosmotr yo'q, fon ko'm-ko'k, boshqacha tema, aralashtir, hammaga ketsin")
- **Fon**: eski ko'k fon ishlatilmaydi. make_video.py `BG=` qabul qiladi: yangiyil (yashil + qor + gulchambar chiroqlar), qizil (qizil + qor + chiroqlar), qishtun (tungi binafsha + qor), binafsha, quyosh (to'q sariq-pushti), zumrad, tun. BG berilmasa SEED bo'yicha avtomatik (Yangi yil musiqasida — bayram fonlari). Har videoda boshqa fon.
- **Musiqa**: Jingle Bells ko'p bo'ldi. Yangi: `MUSIC=shchedryk` (Carol of the Bells kuyi, 1916, ommaviy mulk — Yangi yil/qish videolari), `MUSIC=pop` (o'zimiz yozgan quvnoq ritm — umumiy mavzular). yangiyil (Jingle Bells) faqat ora-sira. quiz — o'yinlarda.
- **Mavzu**: faqat "Yangi yil" va "talaba" bo'lib qolmaslik. ARALASHTIR, HAMMAGA qiziq mavzular: inson tanasi/miya, psixologiya faktlari, pul va boylik, hayvonlar, kosmos, rekordlar, "1% odam topadi" mantiqiy savollar/topishmoqlar, "agar ... bo'lsa nima bo'ladi", O'zbekiston haqida hayratlanarli faktlar, kundalik hayotdagi sirlar. Kuniga ko'pi bilan 1 ta video Yangi yil mavzusida. Faqat tekshirilgan faktlar.
- Hook: birinchi soniyada shok/savol ("Buni 99% odam bilmaydi", "Telefoningiz sizni ...?"), 20-25 s.

## YANGI YO'NALISH — "IQ 200 / KATTA AURA" (sahifa egasi, 2026-12-22 kech)
Egasi 2 ta namuna yubordi va "IQ 200 darajali, katta auraga ega videolar o'ylab top" dedi:
1) PAUZA O'YINI — 6-8 s halqa, narsa faqat bir lahzada joyiga tushadi, "... da pauza qiling ⏸️". Vosita: `python3 tools/pauza.py <out.mp4> <seed>` (namuna: d1222_pauza_qutqar.mp4). Ekranda reklama YO'Q, reklama faqat tavsif va hashtagda.
2) CHUQUR MAJOZ (allegoriya) — sekin, kinematografik, qorong'i ranglar, matn so'zma-so'z KATTA HARFDA, kalit so'zlar qizil; qadimiy rivoyat → bugungi hayot (masalan telefonga qaramlik) bilan bog'lanadi; oxirida "tushungan 1% ..." xulosa.
**2026-12-23 DAN (egasi, yakuniy: "odamlarni hayron qoldiradigan, gaplarida ma'no bor videolar; shu shablon bo'yicha 5 qismli video tayyorlashda davom et; pauza o'yini bo'ldi, boshqa qilmaymiz"):** fakt videolari va PAUZA O'YINLARI TO'XTATILDI. Har kuni 5 qismli seriya "HAYOT SABOQLARI" (9:00, 13:20, 15:00, 16:30, 18:00): har qism alohida MAJOZ (rivoyat → bugungi hayot → kuchli xulosa), 45-75 s, ASOSIY ovoz, tools/majoz.py (namuna: d1222_majoz_fil.mp4 "Fil va arqon"). OXIRIDA OVOZSIZ QISQA REKLAMA KARTASI (egasi, 2026-12-22 kech: "oxirida qisqagina reklama, gapirish shart emas, shunchaki ekranga chiqsin; 'mustaqil ish kerakmi' deb aytish shart emas"): tayyor qismga `python3 tools/endcard.py qismN.mp4 out.mp4` (3 s, logo + "Mustaqil ish, slayd, referat" + "Profildagi havola → bot", faqat musiqa). Ovozda reklama YO'Q. Faqat ma'noli, odam qiziqadigan videolar. Fayllar: kun/<YYYY-MM-DD>/, "joylanadi" qatorlari pastdagi navbatda. Kechki 20:41 vazifasi tayyorlaydi. Yangi sahnalar tools/majoz_sahna.js da (qurbaqa, tulki, kapalak, bambuk, dengiz yulduzi, zamonaviy: m_kalendar m_tong m_kitob m_yolgiz m_zina); ENV: ACCENT=qizil|sariq, SERIYA="HAYOT SABOQLARI" QISM="N/5", muqova: COVER=muqovaN.jpg COVER_AT="i:t" COVER_TITLE="1-qator|2-qator". Ishlatilgan mavzular: fil va arqon, burgut va qarg'a, bo'ri va pichoq, qurbaqa va iliq suv, tulki va uzum, kapalak va pilla, bambuk, dengiz yulduzlari, quduqdagi eshak, ikki bo'ri, mix va devor, oyna va deraza, kosadagi toshlar, toshbaqa va quyon (ikkinchi poyga), bir hovuch tuz (stakan va ko'l), duradgorning oxirgi uyi, ikki qurbaqa va sut, bo'sh tuvak (qaynatilgan urug'), haykaltarosh va tosh (ot bo'lmaganini olib tashlash), to'la piyola (olim va donishmand), echki va tor uy.
Eski zaxira (ishlatilmaydi, fakt): scenes/d1222_1930_iq200.json ("IQ 200 darajali hayvonlar": qarg'a yong'oqni mashinaga chaqtiradi, sakkizoyoq kokos po'chog'ini uy qiladi, dengiz qunduzi qo'ltig'ida tosh saqlaydi — manbalar: J-STAGE/PBS, National Geographic 2009, NOAA) — hali joylanmagan.

## DIRECT: VIDEO TABRIK BUYURTMALARI (2026-12-22 dan, 31-dekabrgacha)
Sahifa egasi yangi xizmat boshladi: SHAXSIY VIDEO TABRIK (Yangi yil, ismi bilan; oilaviy paket bor; 24 soatda tayyor). NARX HECH QAYERDA YOZILMAYDI. Buyurtma va narx — BOTDA (egasi, 2026-12-22: "meni ko'rsatganingdan ko'ra botimizga yo'naltir"): "Buyurtma va narxi — botda 👉 t.me/mustaqil_ish_slayd_bot (profildagi havola)". Egasining shaxsiy lichkasi/ismi HECH QAYERDA ko'rsatilmaydi. Direct yoki izohda "tabrik", "video tabrik", ism yuborish, narx so'rash kelsa — BOT shablonini YUBORMA, bunday javob ber: "Assalomu alaykum! 🎄 Rahmat! Kimga atalganini (ismi, kim bo'ladi: farzand/ona/sevgili) yozing — buyurtma va narxi botimizda 👉 t.me/mustaqil_ish_slayd_bot 😊". So'ng HAR SAFAR sahifa egasiga qisqa PushNotification: "Video tabrik buyurtmasi: @<username> — <qisqa matn>". statistika.md ga yoz.

## KOLLAJ-HIKOYA (2026-12-23): egasi ChatGPT'da 8 ta rasm chizdiradi (men promptlarni yozaman: har biri to'liq, "savol berma, darhol chiz, rasmda yozuv bo'lmasin", qahramon tashqi ko'rinishi har promptda aynan bir xil), tools/kollaj.py qog'oz-kollaj qiladi. Musiqa: MUSIC=ilhom (egasi tanladi; tools/remiks.py bilan almashtirsa bo'ladi). Namuna: stories/oxirgi_kecha/.

## YANGI FON: NEON va CHIZMA (sahifa egasi, 2026-12-24 ~15:30: "fonni o'zgartirish kerak, krem fon yoqmayapti, boshqacha, o'zgacha fon va o'zgacha g'oyalar kerak" → 4 variantdan "4 va 3" ni tanladi)
- Krem/oq fon ENDI ISHLATILMAYDI. chiziq.py ga `THEME=neon` (qorong'i binafsha fon, chiziqlar neon chiroqdek porlaydi, pushti urg'u) yoki `THEME=chizma` (ko'k muhandis chizmasi, katakli, oq chiziqlar, sariq urg'u) bering. Muqova ham shu THEME bilan (COVER_ONLY=1 THEME=..).
- Navbat bilan almashtir: neon ↔ chizma (kechki postlarga neon, "formula/reja/qadam" mavzulariga chizma mos). Birinchisi: 2026-12-24 18:00 "Kosadagi toshlar" — NEON.
- Hook qoidasi o'z kuchida: 0-soniya bo'sh bo'lmasin (tayyor videoda 0–1.5 s ga 1.5-soniyadagi kadrni qo'yish: ffmpeg overlay enable='lt(t,1.5)').

## CHIZIQLI USLUB — 2026-12-24 DAN ASOSIY KO'RINISH (sahifa egasi, 2026-12-23: "video foni yoqdi", sokin ovoz varianti: "bo'ladi")
- Ko'rinish: oq/krem fon, rasmlar o'zi chizilib boradi, to'q sariq urg'u, katta 1-5 raqamlar (ro'yxatli mavzuda), pastda so'zma-so'z yozuv, oxirida ovozsiz talaba.uz kartasi. Vosita: tools/chiziq.py + tools/chiziq.html. Namuna: kun/namuna/chiziq_5odat_sokin.mp4.
- Buyruq: `MUSIC=lofi VOICE=ASOSIY VOICE_KEY=.. RATE=-9% SEED=.. BANNER=0 python3 tools/make_video.py x.json x_base.mp4` → `HEADER=".." SEED=.. python3 tools/chiziq.py x.json x_base.mp4 x.mp4` (SOKIN=1 standart: pastroq, iliq ovoz). endcard.py KERAK EMAS (karta ichida bor).
- **HOOK QOIDASI (egasi tasdiqladi, 2026-12-24):** chiziqli uslubda skip 53-58% (majozda ~30%), "Quduqdagi eshak" egasi tomonidan o'chirildi. Shuning uchun har chiziqli videoda: (1) 0-soniyada ekran bo'sh turmasin — birinchi kadrdayoq katta rasm va KATTA yozuv tayyor tursin (chizilish animatsiyasi keyin); (2) birinchi gap ≤6 so'z, savol yoki shok ("Uni tirik ko'mishmoqchi edi...", "Nega 99% odam shu xatoni qiladi?"), kirish/salomsiz; (3) eng kutilmagan lahza (twist) birinchi 2 soniyada aytilsin yoki ko'rsatilsin, xulosa oxirida; (4) ovoz 0.0 s dan boshlansin, musiqa intro'siz; (5) tavsifning 1-qatori ham shu hook bilan. Joylashdan oldin 0, 1 va 2-soniya kadrlarini Read bilan tekshir.
- Kechki vazifa ertangi 5 qismni shu uslubda tayyorlaydi (HAYOT SABOQLARI majozlari ham): har qism uchun yangi rasmlarni tools/chiziq.html dagi SC ga o'zing chiz (L/O/A, person()), kadrlarni Read bilan tekshir. Har video 60 s dan qisqa bo'lsin (story uchun).
- QAROR (egasi, 2026-12-23 ~10:50): ElevenLabs'ga ULANMAYMIZ — o'z ovozi (VOICE=ASOSIY, RATE=-9%, SOKIN=1) + chiziqli oq fon uslubi davom etadi. VIDEO TABRIKLAR CHIZIQLI USLUBDA EMAS (egasi qattiq aytdi): ular faqat kinematografik Yangi yil uslubida — tools/tabrik.py (qor, tungi osmon, archa, mushaklar), MUSIC=yangiyil (Jingle Bells), har safar boshqacha so'zlar va sahna tartibi. Namuna: scenes/d1223_tabrik_marjona_v2.json. Chiziqli oq fon — faqat oddiy (fakt/saboq) videolar uchun, 2026-12-24 dan.
- Muqova (2026-12-24): `COVER_ONLY=1 COVER=kun/<sana>/muqovaN.jpg COVER_I=<sahna> COVER_QISM="" (mustaqil videoda qism YO'Q) COVER_TITLE="1-QATOR|<o>2-QATOR</o>" python3 tools/chiziq.py x.json x_base.mp4 /tmp/x.mp4` (COVER_ONLY siz — video bilan birga). Yangi majoz rasmlari chiziq.html da: eshak(), bori() (ink=qora), devor(), jar()/stones(), phone(), bub(); I()=siyoh bilan to'ladigan shakl.
- (Tarix) Egasi ElevenLabs kutubxonasidan ovoz tanladi: "Azizbek" (Young Uzbek Storyteller, voice_id YLpRHzXiynpFVbph1aWm, 2026-12-23). Hali ulanmagan: obuna, API kalit (Project'da saqlanadi, repoga YOZILMAYDI) va api.elevenlabs.io ruxsati kerak. Egasi ElevenLabs'ga ulashni o'ylayapti (api.elevenlabs.io hozir tarmoqda yopiq). Ulanmaguncha VOICE=ASOSIY + sokin sozlama.

## AURA + ISM — 2026-12-27 DAN ASOSIY FORMAT (sahifa egasi, ENG SO'NGGI — pastdagi barcha uslub qarorlaridan ustun)
Egasi: "temani butunlay o'zgartir, hammasi bir xil, ko'rishlar kam" → "men tashlagan aura IQ 200 videolar va oxirida ism" → namunaga fikri:
1. **FON: kuy/melodiya YO'Q** ("judayam zerikarli"). Egasi Jasur namunasidan keyin: "bilinar-bilinmas fon qo'y, o'tgan safargi (hikoya) emas, gapga xalaqit bermasin" → `MUSIC=none` bilan ovoz yasaladi, keyin `python3 tools/music.py <sek> aura.wav <seed> aura` (qorong'i drone + yurak urishi, kuysiz) volume=0.14, sidechain ducking bilan ostiga qo'shiladi (buyruq: git log, 2026-12-27 Jasur). Endcard: `SILENT=1`.
2. **ISM: asosan O'G'IL BOLALAR ismi, qizlar ismi kamdan-kam.** Ism videoga ALOQADOR bo'lsin: ismning ma'nosi mavzuga bog'lanadi (Jasur = qo'rqmas → qo'rquv haqida; Sardor = boshliq → liderlik; Temur = temir → iroda...). Ma'no lug'atdan tekshiriladi. Oxirgi sahna: katta oltin ism + "= ma'nosi" + "Ismi X bo'lgan do'stingizga yuboring 📩".
3. **IBRATLI/MAJOZ/HIKOYA VIDEOLARI TO'XTATILDI.** Hech qanday rivoyat, masal, saboq yo'q.
4. **AURA = DANGAL (keskin, to'g'ridan-to'g'ri) GAPLAR + ISBOTLANGAN MA'LUMOT** (tadqiqot, universitet, raqam — har biri WebSearch bilan tekshirilgan, manba commit xabarida).
5. **HOOK ENG MUHIM:** 0-soniyadan ekranda ulkan porlovchi raqam/so'z (masalan "91%") va birinchi gap shok ("Qo'rqqan narsangizning 91 foizi hech qachon sodir bo'lmaydi"). Kirish, salom yo'q. 0–0.6 s ga 1.0-soniya kadri qo'yiladi.
- Vosita: tools/majoz.py + `"sc":"au"` sahnasi (tools/majoz_sahna4.js): JSON da `"big"` (ulkan oltin yozuv) va `"sub"` (ostidagi kichik yozuv), `cap` — pastdagi so'zma-so'z yozuv. `ACCENT=sariq`. Namuna: scenes/d1227_aura_jasur.json → kun/2026-12-27/aura/jasur.mp4.
- Buyruq: `MUSIC=none BANNER=0 VOICE=ASOSIY VOICE_KEY=.. SEED=.. python3 tools/make_video.py x.json x_base.mp4` → `ACCENT=sariq python3 tools/majoz.py x.json x_base.mp4 x_raw.mp4` → `SILENT=1 python3 tools/endcard.py x_raw.mp4 x_end.mp4` → hook overlay.
- Ishlatilgan: Jasur (qo'rquv: 91% xavotir ro'y bermaydi; spotlight effekti; qilinmagan ish pushaymonligi). Temur (odat: 66 kun, UCL 2009). Sardor (liderlik: Gallup 50%/70%, Google Oxygen). Dilshod (baxt: Garvard 1938-, Holt-Lunstad 2010 148 tadqiqot). Olim (xotira: testing effect, Roediger va Karpicke 2006). Zafar (taqqoslash: bronza > kumush, Medvec 1995; Matsumoto 2006). Ilhom (ijod: yurish +60% Stenford 2014; zerikish; uyqu 2 barobar, Nature 2004). Umid (Yangi yil va'dasi: boshlayman 59% / to'xtataman 47%, Oscarsson 2020). Karim (saxiylik: boshqalarga sarflash baxt beradi, Dunn 2008). Shukur (minnatdorlik: +1.5 soat sport, Emmons 2003). Navro'z (yangi boshlanish effekti: 1-yanvar "parhez" +80%, Dai 2014). Sobir (matonat: West Point 11 258 kursant, +54%, Duckworth 2019). Baxtiyor (tajriba > narsa, Van Boven va Gilovich 2003). Akmal (mukammallik bosimi +33%, Curran va Hill). Odil (adolat: kapuchin bodring/uzum, Brosnan va de Waal 2003). Sherzod (sher ovi ~23% muvaffaqiyat, Schaller 1972). Kintsugi namunasi (kun/2026-12-27/aura/kintsugi.mp4) egasiga YOQMADI (musiqa, qiz ismi, ibratli) — joylanmaydi.
- Jasur namunasi TASDIQLANDI ("normal"). Avtomatik vazifa yangi aura videolarini o'zi yasab JOYLAMAYDI; navbatda "joylanadi" qatori bo'lsagina joylaydi.

## TAYYOR VIDEO NAVBATI (avtomatik vazifa shu yerga qaraydi)
> **!!! 2027-01-01 ~13:50 DAN INSTAGRAM'GA VIDEO JOYLASH TO'XTATILGAN (sahifa egasining buyrug'i: "o'zim aytmagunimcha").** Pastdagi "joylanadi" qatorlarining hech biri joylanmaydi (2027-01-01 18:00 Sherzod ham). Reels, post, story — hech narsa joylanmaydi, toki sahifa egasi jonli suhbatda qayta ruxsat bermaguncha.
> **⛔ JOYLASH TO'XTATILGAN (sahifa egasi, 2027-01-01 ~14:00): "Instagramga video joylashni to'xtat, o'zim aytmagunimcha video joylama."** Hech bir vazifa Instagramga reels ham, story ham JOYLAMAYDI — navbatda "joylanadi" qatori bo'lsa ham. Joylovchi avtomatik vazifalar o'chirildi. Faqat egasi jonli suhbatda o'zi aytsa qayta boshlanadi.

> **2026-12-26 DAN YANGI QAROR (sahifa egasi, ~15:00, ENG SO'NGGI — pastdagi 12-25 "faqat Fil uslubi" qarorini BEKOR qiladi):** "Juda zerikarli bo'lib qolibdi" (majozlar haqida) va "Qiziqarliroq bo'lsin, avvalroq tashlaganimday REAL VOQEA VA MA'LUMOTGA asoslangan bo'lsin, keyin ham". MAJOZ/HIKOYA (Fil uslubi) TO'XTATILDI. Endi barcha videolar — ANIMATSIYALI REAL FAKT (tools/anim.py, "ASOSIY FORMAT" bo'limi): haqiqiy voqealar, dunyo xalqlarining odatlari, rekordlar, tarixiy voqealar, raqamlar; har fakt WebSearch bilan tekshiriladi. Eng yaxshi ishlagan namuna: "Yangi yilga 13 kun" (1136 ko'rish) → 31-dekabrgacha 18:00 da "Yangi yilga N kun" seriyasi davom etadi (namuna: scenes/d1226_1800_odatlar.json; ishlatilgan odatlar: Ispaniya uzum, Yaponiya 108 qo'ng'iroq, Daniya likopcha, Kolumbiya chamadon, Filippin sakrash/dog'li kiyim, Gretsiya anor, Braziliya 7 to'lqin, Ekvador qo'g'irchoq, Estoniya 7 marta ovqat, Shotlandiya birinchi mehmon (ko'mir), Irlandiya non bilan devor urish). Ishlatilgan real voqealar: Xachiko (10 yil kutgan it), 7 marta chaqmoqdan omon qolgan qo'riqchi (Ginnes). Har video oxirida ovozsiz endcard.py (ovozda reklama YO'Q), 0–1.5 s ga 1.6-soniya kadri (hook), muqova = 1.6-soniya kadri. Kechki tayyorlov vazifasi ertangi videolarni SHU uslubda tayyorlaydi (kun/<sana>/, tavsifN.txt bilan).
> **2026-12-25 DAN YANGI QAROR (sahifa egasi, 00:15: "bular ham bo'lmayapti, boshqacha g'oya kutaman"):** 30 video tahlili: deyarli hammasi 110-160 ko'rish; faqat "Fil va arqon" majozi (1241, 34 like, skip 31%), ismli tabriklar va "Yangi yilga N kun" portladi. Egasi tanladi: **faqat FIL USLUBIDAGI MAJOZ (tools/majoz.py + yangi sahnalar tools/majoz_sahna2.js: sut_*, tv_*, dg_*; 0–0.55 s ga 0.6-soniya kadri (hook), oxirida endcard.py, muqova = 0.8-soniya kadri — siluet sahnalar, KATTA HARFLI yozuv, qizil kalit so'z), kuniga 3 ta: 9:00, 13:20, 18:00.** CHIZIQLI USLUB (chiziq.py, neon/chizma) TO'XTATILDI. 15:00 va 16:30 da hech narsa joylanmaydi (izoh/statistika ishlari bajariladi). Kechki tayyorlov vazifasi ertangi 3 videoni AYNAN shu Fil uslubida tayyorlaydi (namuna: kun/2026-12-25/fil/, scenes/d1225_fil_*.json; 2026-12-26 dan fayllar kun/<sana>/qismN.mp4, yangi sahnalar tools/majoz_sahna3.js: hk_* ot/haykal, py_* piyola/choynak, ec_* echki/kulba, m_bilaman, m_oila; 60 s chegarasiga sig'masa raw'ni 3% tezlashtirish: setpts=PTS/1.03 + atempo=1.03, keyin endcard), chiziqli uslubda emas. Navbatda fayl bo'lmasa — yangi video YASAMA, faqat egasiga xabar ber.

> **2026-12-22 DAN YANGI REJIM: kuniga 5 video = bitta hikoyaning 5 qismi. Qoidalar: seriya/README.md (o'qish shart).** Vazifa matnidagi "9:00 fakt / 13:20 asosiy / 15:00 o'yin / 18:00 trend" rejasi 12-21 bilan tugadi, endi faqat zaxira. Quyidagi qatorda fayl bo'lsa — AYNAN shuni joyla.
> Joylashda: cover_url = muqovaN.jpg (thumb_offset BERMA), caption = tavsifN.txt matni aynan, keyin story.
> **KUTISHDA — JOYLAMA (egasi, 2026-12-21 kech):** d1222_eshik_v2.mp4, d1222_uzuntun_v2.mp4, d1222_kornuqta_v2.mp4 (12-21 da 0 ko'rish olib o'chirilgan videolarning tuzatilgan nusxalari). Qachon qo'yishni egasi o'zi aytadi; hech bir vazifa ularni zaxira sifatida ham joylamasin. 12-22 da faqat "Sandiq siri" 5 qismi chiqadi.
> **2027-01-01 (kechki tayyorlov vazifasi, 2026-12-31 20:41):** vazifa matni HAYOT SABOQLARI majozini so'raydi, lekin egasining eng so'nggi qarori (AURA + ISM, 2026-12-27: majoz/ibratli TO'XTATILDI) ustun — 12-28…31 dagi kabi 3 ta AURA + ISM (au sahnasi, ACCENT=sariq, kuysiz aura fon 0.14 + sidechain, SILENT endcard, 0–0.6 s ga 1.0-soniya kadri, muqova = 1.0-soniya kadri). Kuniga 3 ta (9:00/13:20/18:00), 15:00 va 16:30 bo'sh.
- (joylandi) 2027-01-01 9:00 — kun/2027-01-01/qism1.mp4 (AURA + ISM 1/3: "+33%" — "hamma mendan mukammallik kutyapti" hissi 1989–2016 da 33% oshgan, 41 641 talaba (Curran va Hill, Psychological Bulletin, APA) → 80% tayyor bo'lsa boshlang, 1-yanvar → AKMAL = eng mukammal; 44.1 s; cover_url: kun/2027-01-01/muqova1.jpg; tavsif: kun/2027-01-01/tavsif1.txt; story'ga HAM)
- (joylandi) 2027-01-01 13:20 — kun/2027-01-01/qism2.mp4 (AURA + ISM 2/3: "BODRING < UZUM" — kapuchin maymunlari: teng bodringda 95% rozi, qo'shnisiga uzum → 60%, uzum mehnatsiz → 20% (Brosnan va de Waal, Nature 2003) → ODIL = adolatli; 53.6 s; cover_url: kun/2027-01-01/muqova2.jpg; tavsif: kun/2027-01-01/tavsif2.txt; story'ga HAM)
- (TO'XTATILGAN, joylanmaydi) 2027-01-01 18:00 — kun/2027-01-01/qism3.mp4 (AURA + ISM 3/3: "77%" — sher ovining atigi ~23% i muvaffaqiyatli (Serengeti, Schaller 1972), yolg'iz sher guruhdan kam yutadi → shoh qayta turadigan → SHERZOD = sher zoti; 45.6 s; cover_url: kun/2027-01-01/muqova3.jpg; tavsif: kun/2027-01-01/tavsif3.txt; story'ga HAM)
- 2027-01-01 15:00 va 16:30 — hech narsa joylanmaydi (kuniga 3 ta).
- 2027-01-02 — video TAYYORLANMADI (kechki tayyorlov vazifasi, 2027-01-01 20:41): joylash egasi buyrug'i bilan to'xtatilgan, joylovchi vazifalar o'chirilgan, format (AURA + ISM yoki HAYOT SABOQLARI) ochiq savol. Egasi qayta boshlashni va formatni aytmaguncha kechki vazifa yangi video yasamaydi.
- 2027-01-03 — video TAYYORLANMADI (kechki tayyorlov vazifasi, 2027-01-02 20:41): joylash hali ham to'xtatilgan, egasidan yangi ko'rsatma yo'q.

## ASOSIY FORMAT (2026-12-20 18:00 dan): sahifa egasi animatsiyali videoni yoqtirdi — "shunday videolar bo'lsin, '1% odam biladi' kabi, odamlarni hayron qoldiradigan, e'tiborni tortadigan". Barcha videolar shu uslubda (anim.py), hook: "Buni 1% odam biladi", "Tanangiz hozir...", jonli hisoblagich/sanoq imkon bo'lsa.

## Animatsiyali video (2026-12-20, tools/anim.py) — sahifa egasi: "boshqacha, hayron qoldiradigan video"
Statik slayd o'rniga harakat: emoji "pop", so'zlar birma-bir chiqadi, fon zarrachalari (qon hujayralari/qor/yulduz) uchadi, pastda jarayon chizig'i, ixtiyoriy jonli hisoblagich.
1) Avval odatdagidek: `MUSIC=pop VOICE=ASOSIY VOICE_KEY=.. SEED=.. python3 tools/make_video.py scenes/x.json x_base.mp4` (ovoz+musiqa uchun)
2) Keyin: `BG=<qon|qizil|yangiyil|binafsha|quyosh|zumrad|kosmos> PART=<qon|qor|yulduz> python3 tools/anim.py scenes/x.json x_base.mp4 x.mp4` (~1.5 daqiqa)
3) Faqat x.mp4 ni commit qil (x_base.mp4 va x_frames/ ni emas).
Jonli hisoblagich: birinchi sahnaga `"counter":{"rate":<soniyasiga>,"label":"..."}` (masalan, ilik soniyasiga 2 mln qizil qon hujayrasi — MedlinePlus). Misol: scenes/d1220_1800_tana.json.

## Kontent strategiyasi (2026-12-20 dan, sahifa egasi: "obunachilar o'zi kelsin, hammaga yoqsin")
Instagram tavsiyalarida asosiy signallar: tomosha vaqti, like va ayniqsa **yuborishlar (DM orqali ulashish)**.
Yuborishlar obunachi bo'lmaganlarga ko'rsatishda biroz ko'proq og'irlik qiladi (Adam Mosseri, socialpilot.co orqali).
1. **Hook 1-soniyada**: ekranda katta matn (ovozsiz ko'radiganlar ko'p), kutilmagan gap. Eng qiziq faktni boshiga qo'y, "javob oxirida" deb ushlab turma.
2. **Seriya**: biror video yaxshi ketsa, ertasi kuni uning davomini qil. "Yangi yilga N kun" (eng yaxshisi, 1125 ko'rish) → 18:00 TREND har kuni shu seriya, 31-dekabrgacha; keyin "Sessiyaga N kun" seriyasi.
3. **Yuborishga sabab**: aniq do'st tipini ayt ("qishni yomon ko'radigan", "hamma narsani biladigan", "oxirgi kechada mustaqil ish yozadigan"). Tavsifning 1-qatori iqtibos qilsa bo'ladigan gap bo'lsin.
4. **Talabaga foydali** mavzular obunani oshiradi (saqlab qo'yadi, qaytib keladi): miya/xotira/uyqu faktlari (sessiya oldidan), tez o'qish usullari, kanikul g'oyalari. Faqat tekshirilgan faktlar.
5. **Sanalar**: OTMlarda qishki yakuniy imtihonlar 2027-yil 20-yanvardan keyin (talimxabarlari.uz/85534, Vazirlik). Qishki ta'til 21-dekabrdan boshlanishi xabar qilingan (anhor.uz; kimlar uchunligi va tugash sanasi aniq tekshirilmagan — ishlatishdan oldin tekshir).
6. **Hashtag**: socialpilot.co (2026-12) maqolasiga ko'ra Instagram hashtaglarni 5 tagacha cheklagan. 12-20 dagi 11 hashtagli post API orqali o'tdi. Cheklov tasdiqlansa, egasidan so'rab 5 ta eng mos hashtagga o'tilsin.
7. **Uzunlik va mavzu (2026-12-20 tahlili)**: 20-25 s, birinchi sahna matni ≤6 so'z. "Yangi yilga N kun" seriyasi (dunyo/xalqlar odatlari) ishlaydi — 1130 ko'rish; umumiy faktlar (qor, banan) ishlamaydi — 109-129.
8. **Sinov g'oyasi**: Trial Reels (faqat obunachi bo'lmaganlarga ko'rsatiladi) bilan 2 xil hook'ni solishtirish — egasi rozi bo'lsa.

## Yangiliklar navbati (tekshirilgan; ishlatilgach "ishlatildi" deb belgilang)
- [ ] Yangi yilda necha kun dam olamiz (kun.uz, 2026-12-14; PF-257 farmon, Mehnat kodeksi 208-modda): 5 kunlik haftada 31-dek (pay) – 3-yanvar (yak) 4 kun, 4-yanvar (dush) ishga; 6 kunlik haftada 3 kun (2-yanvar ish kuni). 2-yanvar uchun yangi farmon chiqsa o'zgaradi — joylashdan oldin qayta tekshir. Video: "Yangi yilda 4 kun dam! Kimlar 2-yanvarda ishga chiqadi?" — juda ulashiladigan.
- [ ] Maktablarda qishki ta'til: 28-dekabr – 10-yanvar (14 kun), 11-yanvardan 3-chorak (anhor.uz; VM 140-qaror, 26-band). "Ukangiz/singlingizga yuboring".
- [ ] OTMlarda qishki yakuniy imtihonlar 2027-yil 20-yanvardan keyin (talimxabarlari.uz/85534) → "Sessiyaga N kun" seriyasi Yangi yildan keyin; mustaqil ish/referat xizmatiga tabiiy ko'prik.
- [x] Termiz «San'at saroyi» Yangi yil konsertlari 23–31-dekabr (egasi bergan, Surxondaryo.uz) — 2026-12-20 12:30 joylandi.

## Hikoya videolari (tools/story.py)
1) Rasmlar (ChatGPT, 9:16) → stories/<nom>/img/01.png ... ; ssenariy stories/<nom>/story.json ({"img","cap","chart","voice"} + oxirida ad).
2) Ovoz+musiqa: story.json dan emoji/label/text qo'shilgan nusxa → `BG=tun MUSIC=hikoya VOICE=ASOSIY VOICE_KEY=.. SEED=.. python3 tools/make_video.py stories/<nom>/story_mv.json stories/<nom>/base.mp4`
3) `python3 tools/story.py stories/<nom>/story.json stories/<nom>/img stories/<nom>/base.mp4 <chiqish>.mp4` (~3.5 daqiqa)

## O'yin sahnalari (2026-12-21, anim.py)
Sahnada `"timer":3,"pad":1.8` — emoji o'rnida doiraviy 3-2-1 sanoq va ovozdan keyin o'ylash vaqti; `"tone":"ok"|"bad"` — javob yorlig'i yashil/qizil. Namuna: scenes/d1221_1500_rostyolgon.json.
