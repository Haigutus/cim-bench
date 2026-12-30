import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "parsers"))

from powerio_adapter import PowerIOAdapter
from benchmark_template import create_benchmarks

create_benchmarks(
    adapter=PowerIOAdapter(),
    dataset_key="svedala_igm_cgmes_3",
    parser_name="powerio",
    dataset_name="svedala"
)
