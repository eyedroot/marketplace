#!/bin/bash
set -euo pipefail

plugin="$(cd "$(dirname "$0")/.." && pwd)"
sandbox="$(mktemp -d)"
trap 'rm -rf "$sandbox"' EXIT
export HOME="$sandbox/test home"
repo="$HOME/Github/marketplace"
mkdir -p "$repo/plugins/software"
cp "$plugin/link-skills.sh" "$repo/plugins/software/"
names=(app-defaults design-init design-system design-review)
roots=("$HOME/.agents/skills" "$HOME/.claude/skills")
for name in "${names[@]}"; do
    mkdir -p "$repo/plugins/software/skills/$name"
    cp "$plugin/skills/$name/SKILL.md" "$repo/plugins/software/skills/$name/"
done

install_skills() {
    bash "$repo/plugins/software/link-skills.sh"
}

check_links() {
    for root in "${roots[@]}"; do
        for name in "${names[@]}"; do
            [[ -L "$root/$name" && "$root/$name" -ef "$repo/plugins/software/skills/$name" ]]
        done
    done
}

install_skills
check_links
for root in "${roots[@]}"; do
    for name in design-init design-system design-review; do
        ln -sfn "$repo/plugins/design/skills/$name" "$root/$name"
    done
done

conflict="$HOME/.claude/skills/design-review"
ln -sfn "$HOME/custom" "$conflict"
if install_skills 2>"$sandbox/error"; then exit 1; fi
grep -Fq "Existing skill left untouched: $conflict" "$sandbox/error"
[[ "$(readlink "$conflict")" == "$HOME/custom" ]]
[[ "$(readlink "$HOME/.agents/skills/design-init")" == "$repo/plugins/design/skills/design-init" ]]

ln -sfn "$repo/plugins/design/skills/design-review" "$conflict"
install_skills
check_links
install_skills
check_links
echo "Skill link tests passed"
