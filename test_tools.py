import json
from tools.registry import run_tool

order = '{"a":4821,"b":2309,"operation":"multiply"}'   # exactly what the brain sent

print(run_tool("calculate", json.loads(order)))
print(run_tool("delete_everything", {}))