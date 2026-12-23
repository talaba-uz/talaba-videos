"""Tayyor videoning faqat FON MUSIQASINI almashtiradi (kadrlar qayta chizilmaydi).
Usage: MUSIC=hujjatli SEED=3 END=3.5 SOKIN=1 python3 tools/remiks.py <base_work papka> <video.mp4> <out.mp4>
 - ovoz: <base_work>/voice.mp4 (make_video.py yozgan, musiqasiz); musiqa tools/music.py dan; oxirgi END soniya — faqat musiqa (ovozsiz karta).
"""
import sys, os, subprocess
work, vid, out = sys.argv[1:4]; T = os.path.dirname(os.path.abspath(__file__))
dur = lambda f: float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]).strip())
V = dur(f"{work}/voice.mp4"); END = float(os.environ.get("END", "3.5")); M = os.environ.get("MUSIC", "hujjatli")
mw = out + ".m.wav"; subprocess.run(["python3", T + "/music.py", str(V + END + 1), mw, os.environ.get("SEED", "3"), M], check=True)
SOK = "asetrate=44100*0.94,aresample=44100,atempo=1.0638,equalizer=f=140:t=q:w=1:g=2.5,equalizer=f=4500:t=q:w=1.5:g=-1.5,aecho=0.8:0.5:45|70:0.12|0.07," if os.environ.get("SOKIN","1")=="1" else ""
vol = os.environ.get("MVOL", "0.24")
fc = (f"[0:a]aresample=44100,{SOK}loudnorm=I=-15:TP=-1.5,apad=pad_dur={END}[v];"
      f"[1:a]volume={vol},afade=out:st={V+END-1.2}:d=1.2[m];[v]asplit=2[v1][v2];"
      f"[m][v2]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[md];[v1][md]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]")
subprocess.run(["ffmpeg","-v","error","-y","-i",f"{work}/voice.mp4","-i",mw,"-i",vid,"-filter_complex",fc,"-map","2:v","-map","[a]",
                "-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out], check=True)
os.remove(mw); print("ok", out, dur(out))
