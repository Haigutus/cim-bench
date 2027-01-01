import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "parsers"))

from cimhare_adapter import CimhareAdapter
from benchmark_template import create_benchmarks

create_benchmarks(
    adapter=CimhareAdapter(),
    dataset_key="realgrid_cgmes_2_4",
    parser_name="cimhare",
    dataset_name="realgrid"
)
