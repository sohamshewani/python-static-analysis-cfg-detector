```python
from typing import Dict, Tuple
import ast

FunctionName = str
BasicBlock = Tuple[int, int]
ControlFlowGraph = Dict[FunctionName, List[BasicBlock]]
def build_control_flow_graph(function: ast.FunctionDef, config: Config) -> ControlFlowGraph:
    graph: ControlFlowGraph = {}
    basic_blocks = []
    current_block = (0, 0)

    def add_block(block: BasicBlock):
        nonlocal basic_blocks
        basic_blocks.append(block)
        if len(basic_blocks) > config.max_depth or abs(current_block[1] - block[1]) > config.min_block_length:
            graph[current_block[0]] = tuple(basic_blocks)
            basic_blocks.clear()
            current_block = (block[0], block[1])

    for node in ast.walk(function):
        if isinstance(node, ast.If) or isinstance(node, ast.Return):
            add_block((node.lineno, node.col_offset))
    graph[current_block[0]] = tuple(basic_blocks)
    return graph
```
