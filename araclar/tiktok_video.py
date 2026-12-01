"""Günlük TikTok/Reels videosu: story.jpg + post.jpg -> 16 sn 1080x1920 MP4, telifsiz sözsüz sakin müzikle.
Kullanım: python3 tiktok_video.py <klasör: içinde story.jpg ve post.jpg> <çıktı.mp4> [tohum]
Müzik her gün tohuma göre farklı akor dizisiyle bu betikte üretilir (telif yok)."""
import sys, wave, subprocess, numpy as np
d, outp = sys.argv[1], sys.argv[2]
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 0
sr = 44100; dur = 16.0; n = int(sr * dur); t = np.arange(n) / sr
def note(m): return 440 * 2 ** ((m - 69) / 12)
progs = [
    [[48,55,64,71,74],[45,52,60,67,71],[41,48,57,64,67],[43,50,57,62,69]],
    [[41,48,57,64,67],[43,50,57,62,69],[45,52,60,67,71],[48,55,64,71,74]],
    [[50,57,65,72,76],[46,53,62,69,72],[48,55,64,71,74],[45,52,60,67,71]],
]
chords = progs[seed % len(progs)]
out = np.zeros(n)
for i, ch in enumerate(chords):
    s = int(i * 4 * sr); e = min(n, int((i + 1) * 4 * sr + 1.5 * sr)); tt = np.arange(e - s) / sr
    env = np.minimum(1, tt / 1.2) * np.exp(-np.maximum(0, tt - 4) / 0.6)
    for m in ch:
        f = note(m)
        out[s:e] += 0.05 * (np.sin(2*np.pi*f*tt) + 0.3*np.sin(2*np.pi*f*1.003*tt) + 0.15*np.sin(2*np.pi*2*f*tt)) * env
    for k, m in enumerate([ch[2]+12, ch[3]+12, ch[4]+12, ch[3]+12] * 2):
        ps = s + int(k * 0.5 * sr); pe = min(n, ps + int(2.5 * sr)); pt = np.arange(pe - ps) / sr; f = note(m)
        tone = np.sin(2*np.pi*f*pt) + 0.4*np.sin(2*np.pi*2*f*pt)*np.exp(-pt*3) + 0.15*np.sin(2*np.pi*3*f*pt)*np.exp(-pt*5)
        out[ps:pe] += 0.06 * tone * np.exp(-pt * 1.6) * np.minimum(1, pt / 0.01)
rev = out.copy()
for dl, g in [(0.113,0.35),(0.171,0.28),(0.239,0.22),(0.331,0.16)]:
    k = int(dl * sr); r = np.zeros(n); r[k:] = out[:-k] * g; rev += r
rev *= np.minimum(1, t / 2.0) * np.minimum(1, (dur - t) / 2.5)
rev = rev / np.max(np.abs(rev)) * 0.6
st = np.stack([rev, np.roll(rev, int(0.012 * sr))], 1)
w = wave.open('/tmp/_muzik.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((st * 32767).astype('<i2').tobytes()); w.close()
fc = ("[0:v]scale=1188:2112,zoompan=z='min(zoom+0.0006,1.06)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=255:s=1080x1920:fps=30,setsar=1[a];"
      "[1:v]scale=1080:1350,pad=1080:1920:0:285:color=0x252526,zoompan=z='min(zoom+0.0005,1.05)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=255:s=1080x1920:fps=30,setsar=1[b];"
      "[a][b]xfade=transition=fade:duration=1:offset=7.5,format=yuv420p[v]")
subprocess.run(["ffmpeg","-y","-loglevel","error","-loop","1","-t","8.5","-i",f"{d}/story.jpg","-loop","1","-t","8.5","-i",f"{d}/post.jpg",
                "-i","/tmp/_muzik.wav","-filter_complex",fc,"-map","[v]","-map","2:a","-c:v","libx264","-preset","medium","-crf","20",
                "-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",outp], check=True)
print("ok", outp)
