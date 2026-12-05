#!/bin/bash
# Clone Blender/animation skill repos (user 05.12) into _refs/blender and install their skills. Fast, no Blender needed.
D=/home/user/Filmler; mkdir -p $D/_refs/blender ~/.claude/skills; cd $D/_refs/blender
for r in ahujasid/mcp-for-blender HoldMyBeer-gg/blenderwright EL4CTEO/blender-skills DisturbedMediaGroup/claude-animation-skill mromidev/claude-blender-skills Leonxlnx/escapement; do
  n=${r#*/}; [ -d "$n" ] || git clone -q --depth 1 https://github.com/$r $n 2>/dev/null; done
[ -d ~/.claude/skills/animation-direction ] || cp -r claude-animation-skill ~/.claude/skills/animation-direction 2>/dev/null
for s in claude-blender-skills/skills/*/ blender-skills/skills/*/; do n=$(basename $s); [ -d ~/.claude/skills/$n ] || cp -r $s ~/.claude/skills/$n; done 2>/dev/null
