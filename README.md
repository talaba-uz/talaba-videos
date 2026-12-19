# talaba-videos

Instagram @talaba__uz uchun Reels videolar. Videolar `main` tarmog'ida turadi, Instagram ularni
`https://raw.githubusercontent.com/talaba-uz/talaba-videos/main/<fayl>.mp4` havolasidan oladi.

## Video yasash
```
pip install --break-system-packages edge-tts playwright numpy
SEED=3 python3 tools/make_video.py scenes/v1.json chiqish.mp4
```
- Ovoz: uz-UZ-SardorNeural (rate -4%, pitch -2Hz) + EQ/kompressor; speech.platform.bing.com ruxsat etilgan bo'lishi kerak.
- Fon musiqa: tools/music.py (o'zimiz sintez qilamiz, mualliflik huquqi muammosiz), SEED har videoda boshqa.
- Har kuni 3 xil mavzu: fakt (faqat to'g'ri fakt), kulgili, trend. Oxirida qisqa reklama, narxsiz.
