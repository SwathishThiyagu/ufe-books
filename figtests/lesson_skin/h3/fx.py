"""Frame finishing shared by the panel and the sequence tools: no scenery (flat ink backdrop), one line colour."""
import numpy as np, cv2
INK = np.array([58, 33, 24], np.float32)                                     # the lesson's ink colour #18213A, as BGR


def key_bg(im, flat=INK, soft=5.0):
    """The backdrop (the dark-blue region connected to the frame border) becomes one flat colour.
    Glow and shadow survive: inside the backdrop the frame keeps its difference from the smooth backdrop it had."""
    f = im.astype(np.float32); b, g, r = f[..., 0], f[..., 1], f[..., 2]
    cand = (((b - r) > 16) & (r < 95) & (g < 115)).astype(np.uint8)
    n, lab = cv2.connectedComponents(cand, connectivity=4)
    edge = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])); edge = edge[edge != 0]
    keep = np.zeros(n, bool); keep[edge] = True
    if n > 1:                                                                  # backdrop seen through a gap (an island): as blue as the backdrop itself
        cnt = np.bincount(lab.ravel(), minlength=n).astype(np.float32); sat = np.bincount(lab.ravel(), weights=(b - r).ravel(), minlength=n) / np.maximum(cnt, 1)
        red = np.bincount(lab.ravel(), weights=r.ravel(), minlength=n) / np.maximum(cnt, 1); ref = sat[edge].max() if len(edge) else 99
        keep |= (cnt > 40) & (sat > 0.75 * ref) & (red < 50); keep[0] = False
    m = keep[lab].astype(np.float32)
    if m.mean() < 0.05: return im
    w = cv2.GaussianBlur(m, (0, 0), 40) + 1e-4; est = np.dstack([cv2.GaussianBlur(f[..., i] * m, (0, 0), 40) / w for i in range(3)])     # the smooth backdrop
    d = f - est; d = np.sign(d) * np.maximum(np.abs(d) - soft, 0)             # drop the banding, keep glow and shadow
    a = cv2.GaussianBlur(m, (0, 0), 1.2)[..., None]
    return np.clip(f * (1 - a) + (flat[None, None, :] + d) * a, 0, 255).astype(np.uint8)


def cyan_lines(im):
    """lines of light that came out green-teal are turned to the one line colour (pale cyan)"""
    h = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); H, S, V = h[..., 0].astype(np.int16), h[..., 1], h[..., 2]
    m = (H >= 62) & (H <= 93) & (S > 50) & (V > 70)
    if m.mean() < 0.001: return im
    h[..., 0] = np.where(m, 96, H).astype(np.uint8); h[..., 1] = np.where(m, (S * 0.8).astype(np.uint8), S)
    return cv2.cvtColor(h, cv2.COLOR_HSV2BGR)


def finish(im): return key_bg(cyan_lines(im))
