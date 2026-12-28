import sys; sys.path[:0]=['/dev/shm/ses/zon/pkgs','/dev/shm/ses/zon/zac/repo']
import torch,time,json,types,os; torch.set_num_threads(int(os.environ.get('TH','2'))); import soundfile as sf
from safetensors.torch import load_file
from transformers import AutoTokenizer, Zonos3MiniForConditionalGeneration as M
from transformers.models.zonos3_mini.processing_zonos3_mini import Zonos3MiniProcessor as P
from zac import load_decoder
p='/dev/shm/ses/zon/model'; c=json.load(open(p+'/processor_config.json')); at=c.pop('audio_tokenizer',None)
for k in ('processor_class','codec_feature_extractor','feature_extractor'): c.pop(k,None)
from transformers.models.auto.feature_extraction_auto import AutoFeatureExtractor
t=time.time(); D=load_decoder(checkpoint='/dev/shm/ses/zon/zac/dec_keep2.safetensors',device='cpu')
class Stub:
    device=torch.device('cpu'); dtype=torch.float32; config=types.SimpleNamespace(hop_length=2940,sampling_rate=44100)
    def decode(s,codes,audio_codes_mask=None): return types.SimpleNamespace(audio_values=D.decode(codes.transpose(1,2)))
P.check_argument_for_proper_class=lambda s,*a,**k: None
tok=AutoTokenizer.from_pretrained(p); pr=P(None,tok,None,audio_tokenizer=None,chat_template=open(p+'/chat_template.jinja').read(),**{k:v for k,v in c.items() if k!='chat_template'}); pr.audio_tokenizer=Stub()
m=M.from_pretrained(p,dtype=torch.bfloat16).eval(); print('yük',round(time.time()-t),flush=True)
def oku(text,voice,out,rate=15.,seed=7,**g):
    v=load_file(f'{p}/voices/{voice}.safetensors') if '/' not in voice else load_file(voice); torch.manual_seed(seed); t=time.time()
    x=pr.apply_chat_template([{"role":"user","content":[{"type":"audio"},{"type":"text","text":text}]}],tokenize=True,return_dict=True,processor_kwargs={"text_normalization":False,"language":"en","speaker_audio_codes":[v["codes"]],"condition_values":{"speaking_rate":rate,"loudness":-20.0,"fmax":20000.0}})
    o=m.generate(**x,return_dict_in_generate=True,**g); a=pr.decode(o.audio_sequences,o.sequences)[0]; sf.write(out,a.float().numpy(),44100); print(voice,out,'süre',round(len(a)/44100,1),'hesap',round(time.time()-t),flush=True)
if __name__=='__main__':
    T=json.load(open('/dev/shm/ses/metin.json'))
    for v in sys.argv[2].split(','): oku(T,v,f'/dev/shm/ses/zon/{v}.wav',float(sys.argv[1]))
