```python
import pytest
from src.config import Config
from src.parser import parse_source_file
from src.graph_builder import build_control_flow_graph
from src.analyzer import analyze_dead_code, check_memory_leaks
from src.reporter import generate_report

@pytest.fixture()
def config():
    return Config()

@pytest.fixture()
def sample_source(config):
    source_code = "def test_function(a):\n    if a > 0:\n        return True\n    else:\n        return False"\n    return parse_source_file(source_code, config)

@pytest.fixture()
def sample_graph(sample_source):
    return build_control_flow_graph(sample_source)

def test_parse_source_file(sample_source):
    assert 'test_function' in sample_source.functions
    assert len(sample_source.functions) == 1

def test_build_control_flow_graph(sample_graph):
    assert isinstance(sample_graph, dict)
    function_name = list(sample_graph.keys())[0]
    basic_blocks = sample_graph[function_name]
    assert all(isinstance(bb, tuple) for bb in basic_blocks)

@pytest.mark.parametrize('config', [Config()], indirect=True)
def test_analyze_dead_code(config, sample_graph):
    dead_code = analyze_dead_code(sample_graph, config)
    assert isinstance(dead_code, list)
    assert len(dead_code) == 0  # No dead code in this simple example

@pytest.mark.parametrize('config', [Config()], indirect=True)
def test_check_memory_leaks(config, sample_source):
    leaks = check_memory_leaks(sample_source, config)
    assert isinstance(leaks, list)
    assert len(leaks) == 0  # No memory leaks in this simple example

@pytest.mark.parametrize('config', [Config()], indirect=True)
def test_generate_report(config, sample_graph):
    report = generate_report(sample_graph, config)
    assert 'test_function' in report.keys()
```
