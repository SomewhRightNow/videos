"""BLENDER İNSANI (MPFB2 / MakeHuman; model ve hedefler CC0) — 28.12. Ölçekli, iskeletli insan: 'bu makinenin yanında bir insan ne kadar?' sahneleri, siluetler, kalabalık.
Kurulum: bash setup_film12.sh insan. Kullanım (Blender içinde): from insan import insan; ob, iskelet = insan(cinsiyet=1, yas=.5, kas=.6, yer=(0,0,0))
Deneme: BLENDER_USER_RESOURCES=/dev/shm/film12/bl blender -b --addons bl_ext.user_default.mpfb --python insan.py -- cikti.blend
cinsiyet 0 kadın - 1 erkek; yas 0 bebek, .19 çocuk, .5 25 yaş, 1 yaşlı. Gövde çıplak manken: yakın planda KULLANMA; siluet/uzak plan ya da düz renk tulum malzemesi ver. Gerçek kişiye benzetme yok."""
import bpy, importlib, sys
def _dyn(p, k):
    for a in list(sys.modules):
        if a.endswith(p): return getattr(importlib.import_module(a), k)
    raise RuntimeError('MPFB yok: --addons bl_ext.user_default.mpfb ile başlat')
def insan(cinsiyet=1., yas=.5, kas=.5, kilo=.5, yer=(0, 0, 0), renk=(.12, .2, .35), iskelet='default'):
    HS = _dyn('mpfb.services.humanservice', 'HumanService'); TS = _dyn('mpfb.services.targetservice', 'TargetService'); HP = _dyn('mpfb.entities.objectproperties', 'HumanObjectProperties')
    h = HS.create_human(); h.location = yer
    for k, v in (('gender', cinsiyet), ('age', yas), ('muscle', kas), ('weight', kilo)): HP.set_value(k, v, entity_reference=h)
    TS.reapply_macro_details(h); r = HS.add_builtin_rig(h, iskelet) if iskelet else None
    m = bpy.data.materials.new('tulum'); m.use_nodes = True; b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value = (*renk, 1); b.inputs['Roughness'].default_value = .8
    h.data.materials.clear(); h.data.materials.append(m); return h, r
if __name__ == '__main__':
    out = sys.argv[sys.argv.index('--') + 1]; o, r = insan(); print('INSAN', [round(x, 2) for x in o.dimensions], len(r.data.bones), 'kemik'); bpy.ops.wm.save_as_mainfile(filepath=out)
