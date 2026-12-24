reject() {
    cat > "$probe" <<BLOOD
namespace client
test "dsl invalid" {
    let h = html_dsl.Builder.new()
    $2
}
BLOOD
    if blood test --no-color -k 'dsl invalid' >log 2>&1; then
        echo "Unexpected acceptance: $2" >&2
        exit 1
    fi
    grep -E "^refused .* (rejected|unsupported) $1[: ]" log | grep -Fq "$probe:${3-4}:" ||
        { echo "Expected $1 for $2" >&2; cat log >&2; exit 1; }
    echo "$1 rejected: $2"
}
