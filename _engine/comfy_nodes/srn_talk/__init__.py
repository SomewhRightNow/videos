"""SRN talk node: WanInfiniteTalkToVideo in 'para' (parallel) multi-audio mode.

The core node concatenates the two speakers' audio one after the other ('add'): speaker 1 talks,
then speaker 2. For real back-and-forth dialogue we pass two FULL-LENGTH tracks (each speaker's lines
at their real times, silence elsewhere) and want them aligned in parallel. This copies the core
node's code at import time and flips that single switch, so it follows ComfyUI updates.
Install: copy this folder to ComfyUI/custom_nodes/srn_talk
"""
import inspect, textwrap, logging
import comfy_extras.nodes_wan as W

_src = textwrap.dedent(inspect.getsource(W.WanInfiniteTalkToVideo))
if 'multi_audio_type = "add"' not in _src:
    raise RuntimeError("srn_talk: core WanInfiniteTalkToVideo changed; update srn_talk")
_src = (_src.replace('class WanInfiniteTalkToVideo(', 'class WanInfiniteTalkToVideoPara(')
            .replace('node_id="WanInfiniteTalkToVideo"', 'node_id="WanInfiniteTalkToVideoPara"')
            .replace('multi_audio_type = "add"', 'multi_audio_type = "para"'))
_ns = dict(vars(W))
exec(compile(_src, "srn_talk_para", "exec"), _ns)
WanInfiniteTalkToVideoPara = _ns["WanInfiniteTalkToVideoPara"]

from comfy_api.latest import ComfyExtension, io


class SrnTalkExtension(ComfyExtension):
    async def get_node_list(self):
        return [WanInfiniteTalkToVideoPara]


async def comfy_entrypoint():
    logging.info("srn_talk: WanInfiniteTalkToVideoPara loaded")
    return SrnTalkExtension()
