import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "parsers"))

from rdf4j_adapter import Rdf4jAdapter
from benchmark_template import create_benchmarks

create_benchmarks(
    adapter=Rdf4jAdapter(),
    dataset_key="svedala_igm_cgmes_3",
    parser_name="rdf4j",
    dataset_name="svedala"
)
