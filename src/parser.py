```python
from typing import Dict, Tuple
import ast

SourceFile = str
FunctionName = str
def parse_source_file(source_code: SourceFile, config: Config) -> Dict[FunctionName, ast.AST]:
    tree = ast.parse(source_code)
    functions = {node.name: node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)}
    return functions
```
