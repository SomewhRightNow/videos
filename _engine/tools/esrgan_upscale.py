# Real-ESRGAN realesr-animevideov3 (xinntao/Real-ESRGAN, BSD-3) upscaler for animation frames, CPU.
# Usage: python upscale.py <in_video_or_dir> <out_dir> [scale_to_w scale_to_h]   (frames written as PNG; x4 then resize to target)
import sys, os, subprocess, glob, torch, torch.nn as nn, torch.nn.functional as F, numpy as np
from PIL import Image
class SRVGGNetCompact(nn.Module):
    def __init__(self, num_in_ch=3, num_out_ch=3, num_feat=64, num_conv=16, upscale=4):
        super().__init__(); self.upscale = upscale; self.body = nn.ModuleList()
        self.body.append(nn.Conv2d(num_in_ch, num_feat, 3, 1, 1)); self.body.append(nn.PReLU(num_parameters=num_feat))
        for _ in range(num_conv): self.body.append(nn.Conv2d(num_feat, num_feat, 3, 1, 1)); self.body.append(nn.PReLU(num_parameters=num_feat))
        self.body.append(nn.Conv2d(num_feat, num_out_ch * upscale * upscale, 3, 1, 1)); self.upsampler = nn.PixelShuffle(upscale)
    def forward(self, x):
        out = x
        for m in self.body: out = m(out)
        out = self.upsampler(out); return out + F.interpolate(x, scale_factor=self.upscale, mode='nearest')
torch.set_num_threads(4)
net = SRVGGNetCompact(); sd = torch.load(os.path.join(os.path.dirname(__file__), 'animevideov3.pth'), map_location='cpu')
net.load_state_dict(sd.get('params', sd)); net.eval()
src, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
tw, th = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (None, None)
if os.path.isdir(src): frames = sorted(glob.glob(f'{src}/*.png'))
else:
    tmp = out + '/_in'; os.makedirs(tmp, exist_ok=True); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, f'{tmp}/f_%04d.png'], check=True); frames = sorted(glob.glob(f'{tmp}/*.png'))
for i, f in enumerate(frames):
    x = torch.from_numpy(np.asarray(Image.open(f).convert('RGB'))).permute(2, 0, 1).float()[None] / 255
    with torch.no_grad(): y = net(x)[0].clamp(0, 1)
    im = Image.fromarray((y.permute(1, 2, 0).numpy() * 255).round().astype('uint8'))
    if tw: im = im.resize((tw, th), Image.LANCZOS)
    im.save(f'{out}/f_{i + 1:04d}.png')
print('frames', len(frames))
