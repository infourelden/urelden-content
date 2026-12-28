"""python3 film.py ut.mp4   (två processer, cirka 5 minuter)"""
import sys, tempfile
from multiprocessing import Pool
from prov import *
def bit(a):
    i, n0, n1, mapp = a; F, p = Film([c() for c in KL]), P(); ut_ = f"{mapp}/b{i:02d}.mp4"; q = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "fast", "-tune", "grain", "-crf", "23", "-maxrate", "11M", "-bufsize", "16M", "-pix_fmt", "yuv420p", "-threads", "1", ut_], stdin=subprocess.PIPE)
    for n in range(n0, n1): q.stdin.write(cv2.cvtColor(F.ruta(n / FPS, p), cv2.COLOR_BGR2RGB).tobytes())
    q.stdin.close(); assert q.wait() == 0; return ut_
if __name__ == "__main__":
    import musik_zoom, musik_konsol; MU = musik_zoom if SLAG == .5 else musik_konsol; F = Film([c() for c in KL]); N = round(F.langd * FPS); m = tempfile.mkdtemp(); g = np.linspace(0, N, 13).round().astype(int)
    with Pool(2) as po: L = po.map(bit, [(i, int(g[i]), int(g[i + 1]), m) for i in range(12)], chunksize=1)
    open(f"{m}/l.txt", "w").write("".join(f"file '{x}'\n" for x in L)); MU.skriv(f"{m}/m.wav", [float(q) for q in F.st], F.langd)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{m}/l.txt", "-i", f"{m}/m.wav", "-c:v", "copy", "-af", "volume=-3.0dB,afade=t=in:d=0.004,aresample=176400,alimiter=limit=0.66:attack=1:release=60:level=0,aresample=44100", "-c:a", "aac", "-b:a", "224k", "-shortest", "-movflags", "+faststart", sys.argv[1]], check=True); print("klar", sys.argv[1])
