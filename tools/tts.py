import sys, os, asyncio, certifi, json
B=os.path.expanduser("~/.ccr/ca-bundle.crt")
if os.path.exists(B): certifi.where=lambda: B
import edge_tts
async def main(voice,text,out,rate="+0%",pitch="+0Hz"):
    c=edge_tts.Communicate(text,voice,rate=rate,pitch=pitch,boundary="WordBoundary")
    words=[]
    with open(out,"wb") as f:
        async for ch in c.stream():
            if ch["type"]=="audio": f.write(ch["data"])
            elif ch["type"]=="WordBoundary": words.append({"t":ch["text"],"s":ch["offset"]/1e7,"d":ch["duration"]/1e7})
    json.dump(words,open(out+".json","w"),ensure_ascii=False)   # so'z vaqtlari (o' tuzatish uchun)
asyncio.run(main(*sys.argv[1:]))
