import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "parsers"))

from rudof_adapter import RudofAdapter
from benchmark_template import create_benchmarks

create_benchmarks(
    adapter=RudofAdapter(),
    dataset_key="realgrid_cgmes_2_4",
    parser_name="rudof",
    dataset_name="realgrid"
)
