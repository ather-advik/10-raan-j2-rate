import argparse, json
from . import solve
p=argparse.ArgumentParser(description='Estimate secular nodal precession from the first-order J2 model.')
p.add_argument("payload",help="JSON object of function inputs")
a=p.parse_args()
print(json.dumps(solve(**json.loads(a.payload)),indent=2))
