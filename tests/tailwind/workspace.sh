# Source from the repository root in an isolated Tailwind test runner.
root=$PWD
work=$(mktemp -d "${TMPDIR:-/tmp}/html-tailwind.XXXXXXXX")
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
export BLOOD_OFFLINE=1 BLOOD_GIT=/usr/bin/false

mkdir "$work/html_dsl" "$work/tw" "$work/client"
cp ./*.blood "$work/html_dsl/"
cp tailwind/*.blood "$work/tw/"
printf '%s\n' 'Workspace { members: ["html_dsl", "tw", "client"] }' > "$work/workspace.blood"
cd "$work"

include_tailwind_build() {
    mkdir tw_build
    cp "$root"/tailwind_build/*.blood tw_build/
    printf '%s\n' 'Workspace { members: ["html_dsl", "tw", "tw_build", "client"] }' > workspace.blood
}
