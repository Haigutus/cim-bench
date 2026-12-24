#!/usr/bin/env bash
set -e

# SHACL validation with the manifests in validation/ (see validation/README.md).
#
# Usage: ./docker/validation.sh prepare
#            Write the inputs of the engines to validation/build
#        ./docker/validation.sh check <tool> [manifest [entry ...]]
#            Validate, and compare with the expected results
#        ./docker/validation.sh expected
#            Write new expected results: those of TopBraid that fastrdf or
#            pySHACL confirms. Takes hours, because pySHACL is slow

cd "$(dirname "$0")/.."

COMPOSE="podman-compose -f docker/docker-compose.yml --profile validation"
mkdir -p validation/build

case "$1" in
    prepare)
        $COMPOSE run --rm validation-prepare
        ;;
    check)
        tool="$2"
        shift 2
        $COMPOSE run --rm "$tool-validation" python run_validation.py "$tool" "$@"
        ;;
    expected)
        export RESULTS_DIR="$PWD/temp/validation"
        rm -rf "$RESULTS_DIR"  # results for older data or shapes must not count
        mkdir -p "$RESULTS_DIR"
        $COMPOSE run --rm validation-prepare
        for tool in topbraid fastrdf pyshacl; do
            # Exit code 2: other results than the old expected ones, which is the point here
            $COMPOSE run --rm "$tool-validation" python run_validation.py "$tool" --save "/output/$tool" || [ $? -eq 2 ]
        done
        CONFIRMED=0
        python3 tools/write_expected.py "$RESULTS_DIR"/{topbraid,fastrdf,pyshacl} || CONFIRMED=$?
        $COMPOSE run --rm validation-prepare  # it also reads the expected results
        exit $CONFIRMED
        ;;
    *)
        sed -n '4,14s/^# \?//p' "$0"
        exit 1
        ;;
esac
