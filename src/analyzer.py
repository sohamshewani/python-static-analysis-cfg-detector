```python
from typing import List, Tuple, Dict
from .graph_builder import ControlFlowGraph
DeadCode = Tuple[int, int]
def analyze_dead_code(graph: ControlFlowGraph, config: Config) -> List[DeadCode]:
    dead_code: List[DeadCode] = []
    for function_name, blocks in graph.items():
        last_block_end_line = max(block[0] for block in blocks)
        current_line = 1
        while current_line <= last_block_end_line:
            if (current_line, 0) not in [block[:2] for block in blocks]:
                dead_code.append((function_name, current_line))
            current_line += 1
    return dead_code
```
