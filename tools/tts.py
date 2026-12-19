import sys, os, asyncio, certifi
B=os.path.expanduser("~/.ccr/ca-bundle.crt")
certifi.where=lambda: B
import edge_tts
async def main(voice,text,out,rate="+0%",pitch="+0Hz"):
    await edge_tts.Communicate(text,voice,rate=rate,pitch=pitch).save(out)
asyncio.run(main(*sys.argv[1:]))
