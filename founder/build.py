from pathlib import Path
import json
folder=Path(__file__).resolve().parent
brief=json.loads((folder/'brief.json').read_text())
runs=[json.loads(p.read_text()) for p in sorted(folder.glob('*-rehearsal.json'))]
(folder/'launch-rehearsal.html').write_text((folder/'template.html').read_text().replace('/*BRIEF*/null', json.dumps(brief).replace('<',r'\u003c')).replace('/*RUNS*/[]',json.dumps(runs).replace('<',r'\u003c')))
