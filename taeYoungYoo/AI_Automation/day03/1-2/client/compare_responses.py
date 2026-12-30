import argparse,json,pathlib
p=argparse.ArgumentParser(description="Compare two saved n8n result JSON files")
p.add_argument("first");p.add_argument("second")
a=p.parse_args()
def load(path):
 x=json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
 if isinstance(x,list): x=x[0]
 if isinstance(x,dict) and "json" in x:x=x["json"]
 return x
for label,path in (("첫 번째",a.first),("두 번째",a.second)):
 d=load(path)
 print(f"\n[{label} 실행]")
 for k in ("customer_name","inquiry","ai_response"):
  print(f"{k}: {d.get(k,'(없음)')}")
