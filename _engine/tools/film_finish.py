# "Film look" finishing pass (12.12) for animation/CG renders: gentle filmic S-curve, warm highlights / teal shadows, halation (red-orange glow
# around bright lights, like 35mm film), fine temporal grain, soft vignette. Pure ffmpeg, no new deps. Keep it SUBTLE (YouTube re-encode).
# Usage: python3 film_finish.py in.mp4 out.mp4 [--strength 1.0] [--no-grain]   or import CHAIN(strength) into an ffmpeg -filter_complex.
import sys, subprocess
def chain(s=1.0, grain=True):
    g = (f"[f0]noise=c0s={int(5 * s)}:c0f=t+u:c1s={int(2 * s)}:c1f=t+u:c2s={int(2 * s)}:c2f=t+u[f1];" if grain else "[f0]null[f1];")
    return (f"[0:v]format=gbrp,curves=all='0/0 0.25/{0.25 - 0.03 * s:.3f} 0.75/{0.75 + 0.03 * s:.3f} 1/1',"
            f"colorbalance=rs={-0.03 * s:.3f}:bs={0.04 * s:.3f}:rh={0.02 * s:.3f}:bh={-0.03 * s:.3f},split[base][hl];"
            f"[hl]lutrgb=r='if(gt(val,225),val,0)':g='if(gt(val,215),val*0.45,0)':b='if(gt(val,230),val*0.25,0)',gblur=sigma={18 * s:.1f}[glow];"
            f"[base][glow]blend=all_mode=screen:all_opacity={0.18 * s:.2f},format=yuv420p[f0];" + g +
            f"[f1]vignette=angle=PI/5:mode=forward[v]")
if __name__ == '__main__':
    a = sys.argv; s = float(a[a.index('--strength') + 1]) if '--strength' in a else 1.0
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', a[1], '-filter_complex', chain(s, '--no-grain' not in a), '-map', '[v]', '-map', '0:a?', '-c:a', 'copy',
                    '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', a[2]], check=True)
    print('ok', a[2])
