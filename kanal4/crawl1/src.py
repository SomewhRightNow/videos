# NASA sources of crawl1 (all public domain). python3 src.py probe | python3 src.py URLKEY  -> prints url. Used by shorts.py for remote range reads.
import json, sys, urllib.parse, urllib.request, subprocess, os
from concurrent.futures import ThreadPoolExecutor
ID = {'broll': 'KSC_SLS_ART II Rollout 2 to Pad broll 16-9', 'driver': 'KSC-20190403-MH-CMS01_0001-Crawler_Move_Driver_Daniel_Zapata_H265-3216946',
 'drone': 'KSC-20241003-MH-JBP01-0002-Artemis_II_ML_Rollback_to_VAB_DRONE-M9350', 'hist': 'KSC-19640101-MH-NAS01-0001-The_Crawler_Transporter_The_Beginning_Historical_Footage-B_2309',
 'tl39b': 'KSC-20260320-MH-JBS01-0001-Artemis_II_Rollout_Timelapse_Arrival_at_LC_39B-M19827', 'rover': 'KSC-20260117-MH-JBS01-0001-Artemis_II_Rollout_Rover-M18870',
 'ct2vab': 'KSC-20220601-MH-GEB01-0001-CT-2_Roll_to_VAB_Highbay_3-3305899', 'launchroll': 'KSC-20260320-MH-GEB01-0001-Artemis_II_Rollout_For_Launch-M19827',
 'm2500': 'KSC-20240925-MH-GEB01-0050-CT-2_Crawler_2500_Miles_Milestone-M9307', 'launch1': 'KSC ART II Cause Way Launch low angle', 'launch2': 'KSC-04012026-C4829',
 'apollo': 'KSC-1960s-MH-NAS01-0001-Apollo_Saturn_V_Crawler,_VAB_Pad_Film_To_Tape', 'sunset': 'SLS_KSC_01282026_ART II at Pad sunset anamorphic', 'sts': 'ksc_060111_sts135_rollout'}
q = lambda s: urllib.parse.quote(s, safe=':/~')
def variants(k):
    d = json.load(urllib.request.urlopen('https://images-api.nasa.gov/asset/' + urllib.parse.quote(ID[k]), timeout=25))
    return [q(i['href'].replace('http://', 'https://')) for i in d['collection']['items'] if i['href'].lower().endswith(('.mp4', '.mov'))]
def pick(k, want='orig'):
    v = variants(k); return ([x for x in v if '~' + want in x] or [x for x in v if '~large' in x] or [x for x in v if '~orig' in x] or v)[0]
if __name__ == '__main__' and sys.argv[1:] == ['probe']:
    def one(a):
        k, w = a
        try:
            u = pick(k, w); r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=codec_name,width,height,r_frame_rate:format=duration,size', '-of', 'csv=p=0', u], capture_output=True, text=True, timeout=45)
            return f"{k:11s}{w:6s}{r.stdout.strip()!r} {u[-14:]} {r.stderr[:80]}"
        except Exception as e: return f'{k} {w} ERR {e!r}'[:160]
    with ThreadPoolExecutor(8) as ex: print('\n'.join(ex.map(one, [(k, w) for k in ID for w in ('orig', 'large')])))
