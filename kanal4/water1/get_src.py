# cut the public-domain source clips remotely (ffmpeg range requests) -> /dev/shm/water1/src/<name>.mp4   usage: get_src.py [names]
import subprocess, sys, os, concurrent.futures as cf
S = 'https://assets.science.nasa.gov/content/dam/science/cds/svs/a010000/'; A = 'https://archive.org/download/'; O = '/dev/shm/water1/src'; os.makedirs(O, exist_ok=True)
C = {  # name: (url, start, dur, extra video filter)
 'ocean': (S+'a014700/a014745/Perp_Oceans_Final_2.mp4', 40, 14, ''), 'nep': (S+'a014800/a014840/NEPTUNE_WIDE_FINAL.mp4', 66, 30, ''), 'ura': (S+'a014500/a014580/14580_ExploringPlanetUranus_WIDE_YouTube.mp4', 26, 14, 'crop=ih*16/9:ih'), 'ura2': (S+'a014500/a014580/14580_ExploringPlanetUranus_WIDE_YouTube.mp4', 150, 28, 'crop=ih*16/9:ih'),
 'wd': (S+'a014900/a014901/14901_WD_WIDE_MP4.mp4', 2.6, 12, ''), 'ns': (S+'a014800/a014884/14884_NeutronStarBinarySim2_good.mp4', 6, 50, ''), 'ns2': (S+'a015000/a015041/15041-_Fermi_Spies_a_Supercharged_Supernova.mp4', 50, 10.5, ''), 'boom': (S+'a015000/a015041/15041-_Fermi_Spies_a_Supercharged_Supernova.mp4', 78, 8, ''),
 'prim': (S+'a014500/a014524/PrimordialBlackHoles_Final_1080.mp4', 0, 15, ''), 'bare': (S+'a014600/a014620/2-Approaching_a_bare_black_hole-HD.mp4', 0, 15, ''), 'app': (S+'a014600/a014619/1-Approaching_a_black_hole-HD.mp4', 0, 15, ''), 'jup': (S+'a012000/a012021/G2015-085_Jupiter4k_MASTER_YouTube.mp4', 0, 41, ''),
 'snail': (A+'noaa-oe-video-deep-sea-snailfish/Seascape-Alaska-Snailfish-1920x1080_1.mp4', 7, 16, ''), 'rov': (A+'noaa-oe-video-video-playlist-marine-finest/dive3-1920x1080-3.mp4', 12, 40, ''), 'ship': (A+'noaa-pmel-acoustics-challengerdeeprecovery-mp4/ChallengerDeepRecovery.mp4', 2, 14, ''), 'bub': (A+'noaa-oe-video-video-playlist-ex1708-wow/wow-1280x720-1.mp4', 2, 14, ''),
 'navy': (A+'cus_00003/cus_00003_access.HD.mp4', 270, 16, ''), 'gauge': (A+'cus_00003/cus_00003_access.HD.mp4', 974, 9, ''), 'wave': (A+'nps-video-redw-sneaker-wave/redw-sneakerwave1minoriginal1280x720_1280x720.mp4', 6, 14, ''), 'steam': (A+'usgs-volcano-yellowstone-2025-july-grandprismatic-mp4/2025_July_GrandPrismatic.mp4', 76, 9, ''), 'steam2': (A+'usgs-volcano-yellowstone-2025-july-grandprismatic-mp4/2025_July_GrandPrismatic.mp4', 202, 14, ''),
 'lava': (A+'usgs-volcano-kilauea-dsc-7557-converted-mp4/DSC_7557_converted.mp4', 2, 12, ''), 'lava2': (A+'usgs-volcano-mauna-loa-mov-2022-12-07-12-27-29-mp4/MOV_2022-12-07_12_27_29.mp4', 0, 18, ''), 'redwing': (A+'gov.doe.0800019/gov.doe.0800019.mpeg', 826, 22, ''),
}
def run(n):
    u, a, d, vf = C[n]; o = f'{O}/{n}.mp4'
    if os.path.exists(o): return n, 'have'
    v = (vf + ',' if vf else '') + "scale='min(2560,iw)':-2:flags=lanczos,fps=30"
    r = subprocess.run(['ffmpeg', '-y', '-v', 'error', '-threads', '1', '-ss', str(a), '-i', u, '-t', str(d), '-vf', v, '-an', '-c:v', 'libx264', '-crf', '13', '-preset', 'veryfast', '-threads', '1', '-pix_fmt', 'yuv420p', o + '.part.mp4'], capture_output=True, text=True, timeout=900)
    if r.returncode: return n, r.stderr[-200:]
    os.rename(o + '.part.mp4', o); return n, 'ok'
with cf.ThreadPoolExecutor(5) as ex:
    for f in cf.as_completed([ex.submit(run, n) for n in (sys.argv[1:] or C)]): print(*f.result(), flush=True)
print('SRC_DONE')
