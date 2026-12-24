from fake_adapter import FakeAdapter
from benchmark_template import create_benchmarks

create_benchmarks(adapter=FakeAdapter(), dataset_key="tiny", parser_name="fake", dataset_name="tiny")
