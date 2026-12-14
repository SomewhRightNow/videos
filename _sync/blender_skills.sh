#!/bin/bash
# Clone Blender/animation skill repos (user 05.12) into _refs/blender and install their skills. Fast, no Blender needed.
D=/home/user/Filmler; mkdir -p $D/_refs/blender ~/.claude/skills; cd $D/_refs/blender
for r in ahujasid/mcp-for-blender HoldMyBeer-gg/blenderwright EL4CTEO/blender-skills DisturbedMediaGroup/claude-animation-skill mromidev/claude-blender-skills Leonxlnx/escapement; do
  n=${r#*/}; [ -d "$n" ] || git clone -q --depth 1 https://github.com/$r $n 2>/dev/null; done
[ -d ~/.claude/skills/animation-direction ] || cp -r claude-animation-skill ~/.claude/skills/animation-direction 2>/dev/null
for s in claude-blender-skills/skills/*/ blender-skills/skills/*/; do n=$(basename $s); [ -d ~/.claude/skills/$n ] || cp -r $s ~/.claude/skills/$n; done 2>/dev/null
# 8 code-video reference repos (X @lwssfxhj 04.12): prompts, MG styles, code-made MVs, cartoon expressions. Small files only (no videos/.git).
mkdir -p $D/_refs/video8; cd $D/_refs/video8
for r in yihui-dev/awesome-opus5-5-videos Vincentwei1021/mg-styles-15 mexicat/pdoom-video JohnHeibel/PDoomVideo JohnHeibel/ClaudeAnimationBase athemeroy/awesome-claude-5-5-videos joeseesun/opus-video-prompts; do
  n=${r#*/}; [ -d "$n" ] && continue
  git clone -q --depth 1 --filter=blob:limit=2m --no-checkout https://github.com/$r $n 2>/dev/null || continue
  (cd $n && f=$(git ls-tree -r -l HEAD | awk '$4!="-" && $4<2000000 {print $5}') && git checkout HEAD -- $f 2>/dev/null; rm -rf .git)
  find $n -type f \( -iname '*.mp4' -o -iname '*.mov' -o -iname '*.webm' -o -iname '*.wav' -o -iname '*.mp3' \) -delete
done
# 14.12 (kullanıcı 'bunları oku, işine yarayanları göm'): 8 depo -> _refs/repos1412 + beceriler. Ayrıntı REFS.md '14.12 YENİ DEPOLAR'.
mkdir -p $D/_refs/repos1412; cd $D/_refs/repos1412
for r in storytold/effectcraft ACE-Music/ACE-Step-1.5 arjun988/blender-skills Vincentwei1021/video-shotcraft mromidev/claude-animated-shorts 0xsline/OpenChatCut; do
  n=${r#*/}; [ -d "$n" ] || { git clone -q --depth 1 https://github.com/$r $n 2>/dev/null && rm -rf $n/.git; }; done
[ -d ~/.claude/skills/cartoon-3d-short ] || cp -r claude-animated-shorts ~/.claude/skills/cartoon-3d-short 2>/dev/null
[ -d ~/.claude/skills/video-shotcraft ] || cp -r video-shotcraft ~/.claude/skills/video-shotcraft 2>/dev/null
for k in blender-director camera-cinematography cartoon-style stylized-style cozy-wholesome-mood dark-gritty-mood noir-style character-artist set-dressing scene-assembly realistic-style lookdev; do
  [ -d ~/.claude/skills/$k ] || cp -r blender-skills/.claude/skills/$k ~/.claude/skills/$k 2>/dev/null; done
[ -f $D/_refs/openmontage/README.md ] && grep -q 'Paste A Video' $D/_refs/openmontage/README.md || { rm -rf $D/_refs/openmontage; git clone -q --depth 1 https://github.com/OpenMontageInc/OpenMontage $D/_refs/openmontage 2>/dev/null && rm -rf $D/_refs/openmontage/.git; }
