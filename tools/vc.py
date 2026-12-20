"""Ovoz tembrini almashtirish (kNN-VC, Baas va b. 2023, qayta yozilgan).
python3 vc.py <ovoz: andrew|brian|ahmet|emma|...> in1 out1 [in2 out2 ...]
Namuna ovozlar: tools/voices/<ovoz>/*.mp3 (yangi ovoz qo'shish = papkaga 3-8 daqiqa toza nutq qo'yish).
Og'irliklar (WavLM-Large + prematched HiFi-GAN) birinchi marta github.com/bshall/knn-vc releases'dan ~/.cache/knnvc ga yuklanadi.
Kerak: pip install --break-system-packages torch soundfile s3prl --no-deps (s3prl uchun --no-deps)."""
import sys, os, torch, torch.nn as nn, torch.nn.functional as F, numpy as np, subprocess
from torch.nn.utils import weight_norm
from s3prl.upstream.wavlm.WavLM import WavLM, WavLMConfig
W = os.path.expanduser("~/.cache/knnvc"); os.makedirs(W, exist_ok=True)
for f,u in [("WavLM-Large.pt","WavLM-Large.pt"),("prematch_g.pt","prematch_g_02500000.pt")]:
    if not os.path.exists(f"{W}/{f}"):
        subprocess.run(["curl","-sfL","-o",f"{W}/{f}",f"https://github.com/bshall/knn-vc/releases/download/v0.1/{u}"],check=True)
VOICES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "voices")
torch.set_num_threads(os.cpu_count())

class RB(nn.Module):
    def __init__(s, ch, k, d=(1,3,5)):
        super().__init__()
        s.convs1 = nn.ModuleList([weight_norm(nn.Conv1d(ch,ch,k,1,dilation=x,padding=(k*x-x)//2)) for x in d])
        s.convs2 = nn.ModuleList([weight_norm(nn.Conv1d(ch,ch,k,1,dilation=1,padding=(k-1)//2)) for _ in d])
    def forward(s, x):
        for c1,c2 in zip(s.convs1,s.convs2):
            xt = c2(F.leaky_relu(c1(F.leaky_relu(x,0.1)),0.1)); x = xt + x
        return x

class Gen(nn.Module):
    def __init__(s):
        super().__init__()
        s.lin_pre = nn.Linear(1024,512)
        s.conv_pre = weight_norm(nn.Conv1d(512,512,7,1,padding=3))
        ur, uk = [10,8,2,2], [20,16,4,4]
        s.ups = nn.ModuleList([weight_norm(nn.ConvTranspose1d(512//2**i,512//2**(i+1),k,u,padding=(k-u)//2)) for i,(u,k) in enumerate(zip(ur,uk))])
        s.resblocks = nn.ModuleList([RB(512//2**(i+1),k) for i in range(4) for k in (3,7,11)])
        s.conv_post = weight_norm(nn.Conv1d(32,1,7,1,padding=3))
    def forward(s, x):  # x: (B,T,1024)
        x = s.conv_pre(s.lin_pre(x).transpose(1,2))
        for i in range(4):
            x = s.ups[i](F.leaky_relu(x,0.1))
            x = sum(s.resblocks[i*3+j](x) for j in range(3))/3
        return torch.tanh(s.conv_post(F.leaky_relu(x)))

def load_audio(f):
    a = subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True,check=True).stdout
    return torch.from_numpy(np.frombuffer(a,np.float32).copy())

ck = torch.load(f"{W}/WavLM-Large.pt", map_location="cpu", weights_only=True)
wl = WavLM(WavLMConfig(ck["cfg"])); wl.load_state_dict(ck["model"]); wl.eval()
g = Gen(); gs = torch.load(f"{W}/prematch_g.pt", map_location="cpu", weights_only=True); g.load_state_dict(gs["generator"] if "generator" in gs else gs); g.eval()

@torch.inference_mode()
def feats(x):
    out = []
    for i in range(0, len(x), 16000*20):     # 20 s bo'laklar
        c = x[i:i+16000*20]
        if len(c) < 1600: continue
        c = F.pad(c, (40,40))[None]
        out.append(wl.extract_features(c, output_layer=6, ret_layer_results=False)[0][0])
    return torch.cat(out)

# --- o' tuzatish ---------------------------------------------------------------
# uz-UZ Sardor TTS "o'" ni oddiy "o" [ɒ] deb o'qiydi (formantlar bir xil chiqdi). Shuning uchun so'z vaqtlari
# (tts.py yozgan <in>.json) bo'yicha o'-li so'zlardagi unli kadrlarni topib, ularni egasining o'zining [o] (o')
# kadrlari orasidan moslaymiz. protos.npy: [turkcha "o" [o], Sardor "o"] WavLM 6-qatlam prototiplari.
import json, re
PR = torch.from_numpy(np.load(os.path.join(VOICES, "protos.npy")))
OQ = re.compile(r"o['‘’ʻ`]", re.I)
def o_mask(qn, words, thr=0.6):
    so = PR[1]; mask = torch.zeros(len(qn), dtype=torch.bool)
    for w in words:
        t = w["t"]
        if not OQ.search(t): continue
        a, b = int(w["s"]/0.02), min(int((w["s"]+w["d"])/0.02)+1, len(qn))
        cand = [i for i in range(a, b) if float(qn[i] @ so) > thr]
        runs = []
        for i in cand:
            if runs and i == runs[-1][-1]+1: runs[-1].append(i)
            else: runs.append([i])
        letters = [(m.start(), bool(re.match(r"o['‘’ʻ`]", t[m.start():m.start()+2], re.I))) for m in re.finditer(r"o", t, re.I)]
        if len(runs) == len(letters):
            sel = [r for r, (_, isq) in zip(runs, letters) if isq]
        else:
            sel = []
            for pos, isq in letters:
                if not isq or not runs: continue
                fr = a + (b-a)*(pos+0.5)/len(t)
                sel.append(min(runs, key=lambda r: abs((r[0]+r[-1])/2 - fr)))
        for r in sel: mask[r] = True
    return mask

# --- g' tuzatish (2026-12-20, egasi tanlagan "A usul") ----------------------------
# Sardor TTS g' ni "g" deb o'qiydi. make_video g' -> x qilingan nusxani <in>_x.mp3 ga yozadi (uvulyar [χ]).
# Shu nusxa manba qilinadi; g'-li so'zlarda ikki nusxa farq qilgan kadrlar egasining ovozli (voiced) kadrlari
# orasidan moslanadi -> [ʁ] ga yaqin tovush.
GQ = re.compile(r"g['‘’ʻ`]", re.I)
def g_mask(qxn, qgn, wx, wg):
    mask = torch.zeros(len(qxn), dtype=torch.bool)
    for a, b in zip(wg, wx):
        if not GQ.search(a["t"]): continue
        s0, s1 = int(b["s"]/0.02), min(int((b["s"]+b["d"])/0.02)+6, len(qxn)); off = int(round((a["s"]-b["s"])/0.02))
        if s1 <= s0: continue
        d = np.array([1-float(qxn[i] @ qgn[min(max(i+off,0),len(qgn)-1)]) for i in range(s0, s1)])
        k = int(d.argmax()); thr = max(0.3, 0.6*d[k]); lo = hi = k
        if d[k] < 0.3: continue
        while lo > 0 and d[lo-1] > thr: lo -= 1
        while hi < len(d)-1 and d[hi+1] > thr: hi += 1
        mask[s0+lo:s0+hi+1] = True
    return mask

def voiced_idx(path, n):
    import parselmouth
    p = parselmouth.Sound(path).to_pitch(time_step=0.02)
    return torch.tensor([i for i in range(n) if (p.get_value_at_time(i*0.02+0.01) or 0) > 0])

@torch.inference_mode()
def main(voice, pairs, k=4):
    import glob
    refs = sorted(glob.glob(f"{VOICES}/{voice}/*.mp3") + glob.glob(f"{VOICES}/{voice}/*.wav"))
    assert refs, f"tools/voices/{voice}/ bo'sh"
    m = torch.cat([feats(load_audio(r)) for r in refs]); mn = F.normalize(m,dim=-1)
    sub = torch.topk(mn @ PR[0] - mn @ PR[1], min(300, len(m))).indices   # egasining [o] (o') kadrlari
    vix = None; no = ng = 0
    for src, out in pairs:
        alt = src[:-4] + "_x.mp3"; gfix = os.path.exists(alt) and os.path.exists(alt+".json") and os.environ.get("GFIX","1")=="1"
        if gfix:
            qgn = F.normalize(feats(load_audio(src)), dim=-1)
            words_g = json.load(open(src+".json")); src = alt
        q = feats(load_audio(src)); qn = F.normalize(q,dim=-1)
        x = m[(qn @ mn.T).topk(k, dim=-1).indices].mean(1)
        if os.path.exists(src+".json") and os.environ.get("OFIX","1")=="1":
            mk = o_mask(qn, json.load(open(src+".json")))
            no += int(mk.sum())
            if mk.any():
                x[mk] = m[sub][(qn[mk] @ mn[sub].T).topk(k, dim=-1).indices].mean(1)
        if gfix:
            gm = g_mask(qn, qgn, json.load(open(src+".json")), words_g)
            ng += int(gm.sum())
            if gm.any():
                if vix is None:
                    vix = voiced_idx(refs[0], len(m)) if len(refs)==1 else torch.arange(len(m))
                x[gm] = m[vix][(qn[gm] @ mn[vix].T).topk(k, dim=-1).indices].mean(1)
        y = g(x[None])[0,0].numpy()
        subprocess.run(["ffmpeg","-y","-v","error","-f","f32le","-ar","16000","-ac","1","-i","-","-ar","44100",out],input=y.astype(np.float32).tobytes(),check=True)
    print(f"vc ok: {voice}, {len(pairs)} fayl, {len(m)*0.02:.0f}s namuna, o' kadr={no}, g' kadr={ng}")
if __name__ == "__main__":
    a = sys.argv[2:]; main(sys.argv[1], list(zip(a[0::2], a[1::2])))
