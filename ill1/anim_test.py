import sys, torch, numpy as np, time
sys.path.insert(0, '/home/user/models/animegan'); from model import Generator
from PIL import Image
torch.set_num_threads(4)
src = Image.open(sys.argv[1]).convert('RGB'); out = []
for w in ['paprika', 'face_paint_512_v2', 'celeba_distill']:
    g = Generator(); g.load_state_dict(torch.load(f'/home/user/models/animegan/{w}.pt', map_location='cpu')); g.eval()
    im = src.resize((1088, 616)); x = torch.from_numpy(np.asarray(im)).permute(2, 0, 1).float()[None] / 127.5 - 1
    t = time.time()
    with torch.no_grad(): y = g(x)[0].clamp(-1, 1)
    print(w, round(time.time() - t, 2)); out.append(Image.fromarray(((y.permute(1, 2, 0).numpy() + 1) * 127.5).astype('uint8')))
s = Image.new('RGB', (1088, 616 * 4)); s.paste(src.resize((1088, 616)), (0, 0)); [s.paste(o, (0, 616 * (i + 1))) for i, o in enumerate(out)]; s.resize((544, 1232)).save(sys.argv[2])
