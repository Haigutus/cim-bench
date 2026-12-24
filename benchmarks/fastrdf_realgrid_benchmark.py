import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "parsers"))

from fastrdf_adapter import FastrdfAdapter
from benchmark_template import create_benchmarks

create_benchmarks(
    adapter=FastrdfAdapter(),
    dataset_key="realgrid_cgmes_2_4",
    parser_name="fastrdf",
    dataset_name="realgrid"
)
