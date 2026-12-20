# talaba-videos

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
- Ovozlar: ~~Madina/Sardor~~ — sahifa egasi 2026-12-20 da TO'XTATDI ("bu ovozlarni yoqtirmayman"). VOICE=madina/sardor ISHLATILMASIN.

## Yangi ovoz (2026-12-20 dan) — VOICE=A|B|C|D
O'zbekcha talaffuz Microsoft uz-UZ ovozidan olinadi, ovoz tembri esa kNN-VC (tools/vc.py) bilan boshqa, tabiiyroq
diktor ovoziga almashtiriladi. Namuna ovozlar tools/voices/ da.
- A — erkak (andrew), B — erkak (brian), C — erkak (ahmet), D — ayol (emma).
- sahifa egasi tanlaguncha: erkak ovozli videolar VOICE=C, ayol ovozli videolar VOICE=D. Tanlangach shu yer yangilanadi.
- sahifa egasi o'z ovoz namunasini yuborsa: tools/voices/asosiy/ ga 3-8 daqiqa toza nutq qo'yiladi va VC lug'atiga qo'shiladi.
- O'rnatish (har yangi muhitda, ~3 daqiqa): `pip install --break-system-packages torch soundfile && pip install --break-system-packages s3prl --no-deps`.
  Og'irliklar (~1.3 GB) birinchi ishga tushishda github.com/bshall/knn-vc releases'dan avtomatik yuklanadi.
- Misol: `MUSIC=yangiyil VOICE=C SEED=5 python3 tools/make_video.py scenes/x.json x.mp4` (~1-2 daqiqa).

## Kontent strategiyasi (2026-12-20 dan, sahifa egasi: "obunachilar o'zi kelsin, hammaga yoqsin")
Instagram tavsiyalarida asosiy signallar: tomosha vaqti, like va ayniqsa **yuborishlar (DM orqali ulashish)**.
Yuborishlar obunachi bo'lmaganlarga ko'rsatishda biroz ko'proq og'irlik qiladi (Adam Mosseri, socialpilot.co orqali).
1. **Hook 1-soniyada**: ekranda katta matn (ovozsiz ko'radiganlar ko'p), kutilmagan gap. Eng qiziq faktni boshiga qo'y, "javob oxirida" deb ushlab turma.
2. **Seriya**: biror video yaxshi ketsa, ertasi kuni uning davomini qil. "Yangi yilga N kun" (eng yaxshisi, 1125 ko'rish) → 18:00 TREND har kuni shu seriya, 31-dekabrgacha; keyin "Sessiyaga N kun" seriyasi.
3. **Yuborishga sabab**: aniq do'st tipini ayt ("qishni yomon ko'radigan", "hamma narsani biladigan", "oxirgi kechada mustaqil ish yozadigan"). Tavsifning 1-qatori iqtibos qilsa bo'ladigan gap bo'lsin.
4. **Talabaga foydali** mavzular obunani oshiradi (saqlab qo'yadi, qaytib keladi): miya/xotira/uyqu faktlari (sessiya oldidan), tez o'qish usullari, kanikul g'oyalari. Faqat tekshirilgan faktlar.
5. **Sanalar**: OTMlarda qishki yakuniy imtihonlar 2027-yil 20-yanvardan keyin (talimxabarlari.uz/85534, Vazirlik). Qishki ta'til 21-dekabrdan boshlanishi xabar qilingan (anhor.uz; kimlar uchunligi va tugash sanasi aniq tekshirilmagan — ishlatishdan oldin tekshir).
6. **Hashtag**: socialpilot.co (2026-12) maqolasiga ko'ra Instagram hashtaglarni 5 tagacha cheklagan. 12-20 dagi 11 hashtagli post API orqali o'tdi. Cheklov tasdiqlansa, egasidan so'rab 5 ta eng mos hashtagga o'tilsin.
7. **Sinov g'oyasi**: Trial Reels (faqat obunachi bo'lmaganlarga ko'rsatiladi) bilan 2 xil hook'ni solishtirish — sahifa egasi rozi bo'lsa.
