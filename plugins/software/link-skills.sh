#!/bin/bash
set -euo pipefail

plugin="$(cd "$(dirname "$0")" && pwd -L)"
physical_plugin="$(cd "$plugin" && pwd -P)"
names=(app-defaults design-init design-system design-review)
roots=("$HOME/.agents/skills" "$HOME/.claude/skills")

is_previous_link() {
    [[ "$2" == design-* && -L "$1" ]] || return 1
    local previous
    previous="$(readlink "$1")"
    [[ "$previous" == "${plugin%/*}/design/skills/$2" || "$previous" == "${physical_plugin%/*}/design/skills/$2" ]]
}

for name in "${names[@]}"; do
    skill="$plugin/skills/$name"
    if [[ ! -f "$skill/SKILL.md" ]]; then
        echo "Missing $name. Update the marketplace checkout and retry." >&2
        exit 1
    fi
    for root in "${roots[@]}"; do
        target="$root/$name"
        if [[ -e "$target" || -L "$target" ]] && [[ ! "$target" -ef "$skill" ]] && ! is_previous_link "$target" "$name"; then
            echo "Existing skill left untouched: $target" >&2
            exit 1
        fi
    done
done

for root in "${roots[@]}"; do
    mkdir -p "$root"
    for name in "${names[@]}"; do
        target="$root/$name"
        if is_previous_link "$target" "$name"; then
            ln -sfn "$plugin/skills/$name" "$target"
        elif [[ ! -e "$target" ]]; then
            ln -s "$plugin/skills/$name" "$target"
        fi
    done
done
echo "Linked four software skills for Codex and Claude Code."
