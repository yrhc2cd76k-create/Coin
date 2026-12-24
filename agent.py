import csv,json,math,os,urllib.request,xml.etree.ElementTree as ET
from datetime import datetime,timezone
import numpy as np
from scipy.special import logsumexp
ROOT=os.path.dirname(__file__)
def weibull(x,t):
 a=np.linspace(np.log(.2),np.log(12),450);b=np.linspace(np.log(20),np.log(600),450)
 k=np.exp(a[:,None]);l=np.exp(b[None,:]);H=lambda z:(z/l)**k
 ll=np.zeros((len(a),len(b)))
 for v in x:ll+=-H(v-1)+np.log(-np.expm1(-(H(v)-H(v-1))))
 ll-=H(t)
 prior=-.5*((a[:,None]-np.log(1.5))/.9)**2-.5*((b[None,:]-np.log(105))/.8)**2
 w=np.exp(ll+prior-logsumexp(ll+prior))
 return {str(n):round(float(np.sum(w * (1 - np.exp(-(H(t+n)-H(t)))))),4) for n in [1,5,8,10,15,20,50]}
def main():
 cfg=json.load(open(ROOT+'/config.json'));videos=json.load(open(ROOT+'/data/videos.json'));seen={v['url'] for v in videos}
 for channel in cfg['youtube_channel_ids']:
  try:
   with urllib.request.urlopen('https://www.youtube.com/feeds/videos.xml?channel_id='+channel,timeout=15) as r:tree=ET.fromstring(r.read())
   ns={'a':'http://www.w3.org/2005/Atom','yt':'http://www.youtube.com/xml/schemas/2015'}
   for e in tree.findall('a:entry',ns):
    v=e.findtext('yt:videoId',namespaces=ns);url='https://www.youtube.com/watch?v='+v
    if url not in seen:videos.append({'url':url,'title':e.findtext('a:title',namespaces=ns),'status':'metadata only'});seen.add(url)
  except Exception as ex:print('Channel unavailable:',channel,ex)
 json.dump(videos,open(ROOT+'/data/videos.json','w'),indent=2)
 counters=cfg['counters'].copy();multipliers={};rows=list(csv.DictReader(open(ROOT+'/data/spins.csv')))
 for row in rows:
  if not row.get('spin_id') or not row.get('multiplier'):continue
  m=row['multiplier'];d=multipliers.setdefault(m,{'spins':0,**{n:0 for n in counters}});d['spins']+=1
  for n in counters:
   hit=row[n.lower()]=='1';d[n]+=int(hit);counters[n]=0 if hit else counters[n]+1
 x=cfg['diamond_intervals'];t=counters['Diamond'];alpha=1+len(x);beta=1+sum(x)-len(x)+t
 geo={str(n):round(1-math.exp(sum(math.log(beta+i)-math.log(alpha+beta+i) for i in range(n))),4) for n in [1,5,8,10,15,20,50]}
 result={'updated':datetime.now(timezone.utc).isoformat(),'counters':counters,'verified_spins':sum(d['spins'] for d in multipliers.values()),'multiplier_results':multipliers,'videos_discovered':len(videos),'diamond_predictions':{'beta_geometric':geo,'bayesian_weibull':weibull(x,t)},'caution':'Model dependent; video metadata is not spin-by-spin evidence.'}
 json.dump(result,open(ROOT+'/docs/results.json','w'),indent=2)
 print('Updated dashboard data:',result['verified_spins'],'verified spins')
if __name__=='__main__':main()
