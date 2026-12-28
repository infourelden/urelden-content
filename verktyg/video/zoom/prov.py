import sys, varldar as V, inspect
from motor import *
KL = [c for n, c in sorted(inspect.getmembers(V, inspect.isclass), key=lambda q: (len(q[0]), q[0])) if n[0] == "V" and n[1:].isdigit()]
if __name__ == "__main__":
    F = Film([c() for c in KL]); p = P(); ims = [cv2.resize(F.ruta(F.st[int(a.split(":")[0]) - 1] + float(a.split(":")[1]), p), (540, 960), interpolation=cv2.INTER_AREA) for a in sys.argv[2].split(",")]; n = int(sys.argv[3]) if len(sys.argv) > 3 else 5; ims += [ims[0] * 0] * (-len(ims) % n); cv2.imwrite(sys.argv[1], np.vstack([np.hstack(ims[k:k + n]) for k in range(0, len(ims), n)]))
