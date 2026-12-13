#!/bin/bash
# Install video/montage skills for every session, straight from their original repos (pinned commits)
SK="$HOME/.claude/skills"; T=/tmp/skills-src; mkdir -p "$SK"; rm -rf "$T"; mkdir -p "$T"
get() { # repo sha dir [sparse patterns...]
  local r=$1 s=$2 d="$T/$3"; shift 3
  git init -q "$d" && cd "$d" || return 1
  if [ $# -gt 0 ]; then git sparse-checkout set --no-cone "$@" >/dev/null 2>&1; fi
  git fetch -q --depth 1 "https://github.com/$r.git" "$s" && git checkout -q FETCH_HEAD; local rc=$?; cd /; return $rc
}
put() { rm -rf "$SK/$2"; cp -r "$1" "$SK/$2"; }
get robonuggets/higgsfield-skill 4a97a1e6bc0f29e15fe28a231f439d242d0dacd9 hf && put "$T/hf/.claude/skills/higgsfield" higgsfield
get cth9191/motion-design b1a35f44c069591476d0dbd8a11559ce843a3890 md && put "$T/md/skills/motion-design" motion-design
get EngDawood/arabic-video-subtitles-skill ae1db5e816606e516749ac6db9f83efcc4d70db1 ar && put "$T/ar/skills/arabic-subtitling-guidelines" arabic-subtitling-guidelines
if get AKCodez/higgsfield-claude-skills f6698ab7a87223b67a76ce748ca1b936a8b5d399 ak; then
  for d in "$T"/ak/*/; do
    n=$(sed -n 's/^name: *//p' "$d/SKILL.md" 2>/dev/null | head -1 | tr -d '"')
    [ -n "$n" ] && put "$d" "$n"
  done
fi
if get nateherkai/herk-edit-kit 10511e5af86fc47756ea89803b397422e2d89284 hk '/*' '!/examples/' '!/video-projects/'; then
  for d in "$T"/hk/.claude/skills/*/; do put "$d" "$(basename "$d")"; done
  rm -rf "$HOME/herk-edit-kit" "$T/hk/.git"; cp -r "$T/hk" "$HOME/herk-edit-kit"
fi
rm -rf "$T"
echo "skills in $SK: $(ls "$SK" | wc -l)"
exit 0
