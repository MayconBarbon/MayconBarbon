"""PDF de impressão (jornal): CMYK via ICC (sRGB -> ISO Coated v2) + limite de tinta 240% (UCR), 600 dpi, JPEG q100, 245x200 mm."""
import sys, numpy as np, img2pdf
from PIL import Image, ImageCms
src, out, ICC = sys.argv[1], sys.argv[2], sys.argv[3]
Image.MAX_IMAGE_PIXELS = None
rgb = Image.open(src).convert("RGB")
t = ImageCms.buildTransform(ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")), ImageCms.ImageCmsProfile(ICC), "RGB", "CMYK", renderingIntent=0)
c = np.asarray(ImageCms.applyTransform(rgb, t)).astype(np.float32)
TAC = 240 * 2.55
tot = c.sum(2); x = np.clip((tot - TAC) / 2, 0, None)
x = np.minimum(x, np.minimum(c[..., :3].min(2), 255 - c[..., 3]))
c[..., :3] -= x[..., None]; c[..., 3] += x
cm = Image.fromarray(np.clip(c, 0, 255).astype(np.uint8), "CMYK")
print("TAC max %.0f%%" % (c.sum(2).max() / 2.55))
jp = out[:-4] + "_tmp.jpg"; cm.save(jp, quality=100, subsampling=0, dpi=(600, 600))
mm = img2pdf.mm_to_pt
open(out, "wb").write(img2pdf.convert(jp, layout_fun=img2pdf.get_layout_fun((mm(245), mm(200)))))
import os; os.remove(jp)
