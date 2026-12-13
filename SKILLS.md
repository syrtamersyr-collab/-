# Video skills installed at session start

`scripts/install-skills.sh` runs as the cloud environment's setup script. It downloads these skills
from their original repositories (pinned commits) into `~/.claude/skills`. Nothing is copied into this repository.

| Skills | Source | License |
|---|---|---|
| higgsfield | github.com/robonuggets/higgsfield-skill | CC BY 4.0 |
| motion-design | github.com/cth9191/motion-design | none stated |
| seedance-* (15), higgsfield-image-auto, seedance-auto-generate, ugc-video-auto, ugc-hot-girl | github.com/AKCodez/higgsfield-claude-skills | none stated |
| arabic-subtitling-guidelines | github.com/EngDawood/arabic-video-subtitles-skill | MIT |
| Herk Edit Kit (15 skills) + kit files in `~/herk-edit-kit` | github.com/nateherkai/herk-edit-kit | MIT |

To update a skill, change its commit hash in the script and in the environment's setup script.
