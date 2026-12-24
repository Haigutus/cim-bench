# Sourced by run_single.sh and run_benchmark.sh for --quick: one round per test,
# results kept apart from the published ones.
export PYTEST_ADDOPTS="--benchmark-min-rounds=1 --benchmark-max-time=0.000001 --benchmark-warmup=off"
export RESULTS_DIR="$PWD/temp/quick"
echo "⚠️  Quick mode: one round per test, the times are not usable. Results: $RESULTS_DIR"
