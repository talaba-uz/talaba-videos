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

@torch.inference_mode()
def main(voice, pairs, k=4):
    import glob
    refs = sorted(glob.glob(f"{VOICES}/{voice}/*.mp3") + glob.glob(f"{VOICES}/{voice}/*.wav"))
    assert refs, f"tools/voices/{voice}/ bo'sh"
    m = torch.cat([feats(load_audio(r)) for r in refs]); mn = F.normalize(m,dim=-1)
    for src, out in pairs:
        q = feats(load_audio(src))
        idx = (F.normalize(q,dim=-1) @ mn.T).topk(k, dim=-1).indices
        y = g(m[idx].mean(1)[None])[0,0].numpy()
        subprocess.run(["ffmpeg","-y","-v","error","-f","f32le","-ar","16000","-ac","1","-i","-","-ar","44100",out],input=y.astype(np.float32).tobytes(),check=True)
    print(f"vc ok: {voice}, {len(pairs)} fayl, {len(m)*0.02:.0f}s namuna")
if __name__ == "__main__":
    a = sys.argv[2:]; main(sys.argv[1], list(zip(a[0::2], a[1::2])))
