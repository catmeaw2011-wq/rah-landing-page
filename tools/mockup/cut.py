import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB"); a = np.asarray(im).astype(int)
W,H = im.size; hw, hh = W//2, H//2
nonwhite = (a.min(axis=2) < 244)
k=0
for (y0,x0) in [(0,0),(0,hw),(hh,0),(hh,hw)]:
    k+=1
    m = nonwhite[y0:y0+hh, x0:x0+hw]
    # close small gaps so card+illustration join
    mc = nd.binary_closing(m, iterations=3)
    lab, n = nd.label(mc)
    sizes = nd.sum(mc, lab, range(1,n+1))
    keep = lab == (np.argmax(sizes)+1)
    keep = nd.binary_fill_holes(keep)          # interior whites (vase, white fur) stay opaque
    alpha = nd.gaussian_filter(keep.astype(float), 0.7)
    ys, xs = np.where(keep); bb = (xs.min(), ys.min(), xs.max()+1, ys.max()+1)
    tile = np.asarray(im)[y0:y0+hh, x0:x0+hw]
    rgba = np.dstack([tile, (alpha*255).astype(np.uint8)])
    Image.fromarray(rgba).crop(bb).save(f"{out}-{k}.png")
