#!/bin/sh
# Generado por vitrina.py scan. Uso: ./vitrina run
set -e

root="$(cd "$(dirname "$0")" && pwd)"

vitrina_script() {
    [ -f "$1/Tools/vitrina.py" ] && printf '%s\n' "$1/Tools/vitrina.py"
}

from_derived_data() {
    derived="$(defaults read com.apple.dt.Xcode IDECustomDerivedDataLocation 2>/dev/null || true)"
    derived="${derived:-$HOME/Library/Developer/Xcode/DerivedData}"
    newest=""
    for plist in "$derived"/*/info.plist; do
        [ -f "$plist" ] || continue
        workspace="$(/usr/libexec/PlistBuddy -c 'Print :WorkspacePath' "$plist" 2>/dev/null || true)"
        case "$workspace" in
            "$root"/*.xcodeproj | "$root"/*.xcworkspace) ;;
            *) continue ;;
        esac
        candidate="$(vitrina_script "$(dirname "$plist")/SourcePackages/checkouts/Vitrina")" || continue
        if [ -z "$newest" ] || [ "$candidate" -nt "$newest" ]; then
            newest="$candidate"
        fi
    done
    [ -n "$newest" ] && printf '%s\n' "$newest"
}

from_local_package() {
    for project in "$root"/*.xcodeproj; do
        [ -f "$project/project.pbxproj" ] || continue
        sed -n 's/^[[:space:]]*relativePath = "\{0,1\}\([^";]*\)"\{0,1\};$/\1/p' "$project/project.pbxproj"
    done | while IFS= read -r relative; do
        vitrina_script "$(cd "$root" && cd "$relative" 2>/dev/null && pwd)" && break
    done
}

script="$(from_derived_data || true)"
[ -n "$script" ] || script="$(from_local_package || true)"

if [ -z "$script" ]; then
    echo "vitrina: no encontré el paquete Vitrina de este proyecto. Ábrelo en Xcode y compila una vez (⌘B)." >&2
    exit 1
fi

export PYTHONDONTWRITEBYTECODE=1
exec python3 "$script" --path "$root" "$@"
