import bpy
import json
import math
from pathlib import Path
from mathutils import Vector
ROOT=Path(__file__).resolve().parent
bpy.ops.wm.open_mainfile(filepath=str(ROOT/'Ruined_Downtown.blend'))
scene=bpy.context.scene
closures=json.loads((ROOT/'evidence'/'collapse_layout.json').read_text())['closures']
source=(ROOT/'build_ruined.py').read_text(encoding='utf-8')
checks=source[source.index('# Actual mesh ray'):source.index('suffix=city_source')]
exec(compile(checks,'route_geometry_checks','exec'))
report=json.loads((ROOT/'evidence'/'routes.json').read_text())
failures=[r for r in report['route_checks'] if not r['clear']]+[r for r in report['closure_checks'] if not r['blocked']]
assert not failures,failures
print('RUIN_LAYOUT_PASS',len(report['route_checks']),len(report['closure_checks']))
