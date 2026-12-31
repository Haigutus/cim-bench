import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "parsers"))

from cimhare_adapter import CimhareAdapter
from benchmark_template import create_benchmarks

create_benchmarks(
    adapter=CimhareAdapter(),
    dataset_key="svedala_igm_cgmes_3",
    parser_name="cimhare",
    dataset_name="svedala"
)
