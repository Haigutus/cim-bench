#!/usr/bin/env bash
set -e

# Build and run one tool on one dataset, then refresh the generated outputs.
#
# Usage: ./docker/run_single.sh <tool> <dataset> [--rebuild] [--quick]
# Example: ./docker/run_single.sh triplets svedala
#   --rebuild  Force rebuild of the base image (otherwise built only if missing)
#   --quick    One round per test, results in temp/quick - checks that a tool
#              works, the times are not usable

cd "$(dirname "$0")/.."

COMPOSE="podman-compose -f docker/docker-compose.yml --profile cli"

if [ $# -lt 2 ]; then
    echo "Usage: $0 <tool> <dataset> [--rebuild] [--quick]"
    echo "Available <tool>-<dataset>:"
    $COMPOSE config --services | sed 's/^/  - /'
    exit 1
fi

SERVICE="$1-$2"
shift 2
REBUILD=""
for arg in "$@"; do
    case "$arg" in
        --rebuild) REBUILD="--rebuild" ;;
        --quick) source docker/quick_mode.sh ;;
        *) echo "Unknown option: $arg"; exit 1 ;;
    esac
done

# The compose file is the single source of truth: the service names its image,
# and the image name is the dockerfile name
IMAGE_TOOL=$($COMPOSE config | awk -v service="  $SERVICE:" '
    /^  [^ ]/ { found = ($0 == service) }
    found && /image: cim-bench\// { gsub(/.*cim-bench\/|:.*/, ""); print; exit }')
if [ -z "$IMAGE_TOOL" ]; then
    echo "Error: no service '$SERVICE' in docker/docker-compose.yml"
    exit 1
fi

export RESULTS_DIR="${RESULTS_DIR:-$PWD/results-docker}"
# The temp mount points are not in git
mkdir -p "$RESULTS_DIR" benchmarks/temp temp

./docker/setup.sh $REBUILD "$IMAGE_TOOL"

# Failing tests must not skip the output regeneration below
FAILED=0
if $COMPOSE run --rm "$SERVICE"; then
    echo "✓ $SERVICE complete"
else
    echo "✗ $SERVICE had failing tests - see the output above"
    FAILED=1
fi

./docker/generate_outputs.sh "$RESULTS_DIR"
exit $FAILED
