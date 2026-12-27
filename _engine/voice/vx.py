# low-memory CPU loader for VoxCPM2 (bf16 layers, no init, weights memory-mapped)
import sys,time,os; sys.path.insert(0,'/dev/shm/vox/pkgs')
import torch, torch.nn as nn; torch.set_num_threads(int(os.environ.get('TH','4')))
def load(path='/dev/shm/vox/model'):
    oi=nn.Linear.__init__; oe=nn.Embedding.__init__; ls=nn.Module.load_state_dict
    def li(s,i,o,bias=True,device=None,dtype=None): oi(s,i,o,bias=bias,device=device,dtype=dtype or torch.bfloat16)
    def ei(s,*a,**k): k.setdefault('dtype',torch.bfloat16); oe(s,*a,**k)
    rl,re_=nn.Linear.reset_parameters,nn.Embedding.reset_parameters
    nn.Linear.__init__=li; nn.Embedding.__init__=ei; nn.Linear.reset_parameters=lambda s:None; nn.Embedding.reset_parameters=lambda s:None
    nn.Module.load_state_dict=lambda s,sd,strict=True,assign=False: ls(s,sd,strict=strict,assign=True)
    try:
        from voxcpm import VoxCPM
        return VoxCPM.from_pretrained(path,load_denoiser=False,optimize=False,device='cpu',local_files_only=True)
    finally:
        nn.Linear.__init__=oi; nn.Embedding.__init__=oe; nn.Linear.reset_parameters=rl; nn.Embedding.reset_parameters=re_; nn.Module.load_state_dict=ls
