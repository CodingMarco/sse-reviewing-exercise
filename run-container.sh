#!/usr/bin/env bash
set -euo pipefail

if (( $# < 2 )) && [[ ${1:-} != --help && ${1:-} != -h ]]; then
    printf 'Usage: %s INPUT_IMAGE OUTPUT_DIR [SIMULATION_OPTIONS...]\n       %s --help\n' "$0" "$0" >&2
    exit 2
fi

if command -v podman >/dev/null 2>&1; then
    runtime=podman
    user_option=--userns=keep-id
elif command -v docker >/dev/null 2>&1; then
    runtime=docker
    user_option="--user=$(id -u):$(id -g)"
else
    printf 'Podman or Docker is required.\n' >&2
    exit 1
fi

project_dir=$(dirname -- "$(realpath -- "$0")")
if [[ $1 == --help || $1 == -h ]]; then
    run_args=(heat2d "$1")
else
    [[ -f $1 ]] || { printf 'Input image not found: %s\n' "$1" >&2; exit 1; }
    input=$(realpath -- "$1")
    mkdir -p -- "$2"
    output=$(realpath -- "$2")
    shift 2
    run_args=(
        --security-opt label=disable
        -v "$input:/data/input.png:ro"
        -v "$output:/data/output"
        heat2d /data/input.png /data/output "$@"
    )
fi

"$runtime" build -t heat2d "$project_dir" >&2
exec "$runtime" run --rm "$user_option" "${run_args[@]}"
