from pathlib import Path
import json
import math
import sys

request = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
x, y = request["inputs"]["x"], request["inputs"]["y"]
value = (-20.0 * math.exp(-0.2 * math.sqrt(0.5 * (x*x + y*y)))
    - math.exp(0.5 * (math.cos(2*math.pi*x) + math.cos(2*math.pi*y))) + math.e + 20.0)
Path(sys.argv[2]).write_text(json.dumps({"measurement_id": request["measurement_id"],
    "observations": {"objective": value}}) + "\n", encoding="utf-8")
