"""Compare the public curriculum with the exact reviewed files after deployment."""
import argparse,concurrent.futures,hashlib,json,time,urllib.request
from datetime import datetime,timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
 p=argparse.ArgumentParser();p.add_argument('--base-url',default='https://catamarandan.org/');p.add_argument('--report',required=True);a=p.parse_args()
 paths=['learn.html','assets/learn-lessons.css','assets/learn-lessons.js']+[f'lessons/s{s:02}-l{n:02}.html' for s in range(1,23) for n in range(1,33)]
 stamp=str(int(time.time()))
 def check(path):
  expected=(ROOT/path).read_bytes();result={'path':path}
  try:
   request=urllib.request.Request(a.base_url.rstrip('/')+'/'+path+'?curriculum_verify='+stamp,headers={'Cache-Control':'no-cache'})
   with urllib.request.urlopen(request,timeout=40) as response:actual=response.read();result.update(status=response.status,url=response.url)
   result.update(exact_match=actual==expected,expected_sha256=hashlib.sha256(expected).hexdigest(),actual_sha256=hashlib.sha256(actual).hexdigest())
  except Exception as exc:result.update(error=str(exc),exact_match=False)
  return result
 with concurrent.futures.ThreadPoolExecutor(max_workers=12) as pool:results=list(pool.map(check,paths))
 report={'checked_at':datetime.now(timezone.utc).isoformat(),'base_url':a.base_url,'files':len(paths),'matched':sum(r['exact_match'] for r in results),'results':results}
 Path(a.report).write_text(json.dumps(report,indent=2)+'\n')
 print(json.dumps({k:v for k,v in report.items() if k!='results'},indent=2))
 failures=[r for r in results if not r['exact_match']]
 if failures:print(json.dumps(failures,indent=2));raise SystemExit(1)
if __name__=='__main__':main()
