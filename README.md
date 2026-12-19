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
- Ovozlar: FAKT va TREND videolar — Madina (VOICE=madina), KULGILI — Sardor (VOICE=sardor).
