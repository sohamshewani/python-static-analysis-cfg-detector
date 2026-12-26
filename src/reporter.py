```python
from typing import Dict, List, Tuple
from .analyzer import DeadCode, MemoryLeak
def generate_report(graph: ControlFlowGraph, config: Config) -> Dict[str, str]:
    report = {}
    for function_name, blocks in graph.items():
        report[function_name] = f'Function: {function_name}\nBlocks: {[block[:2] for block in blocks]}\nDead Code: {[code for code in analyze_dead_code(graph, config) if code[0] == function_name]}\nMemory Leaks: []'
    return report
```
