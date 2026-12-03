import json
from web.app import CASES, run, clean
if __name__=='__main__':print(json.dumps(clean(run('7',CASES['7'][1])),ensure_ascii=False,indent=2))
