import os
import json
from statistics import median
os.chdir(os.getenv('MAKEFUN_INPUT_DIR', '/input'))
for file in os.listdir():
 x, y=json.load(open(file)).values();b=median(y)/2;x, y=zip(*[(x, y) for x, y in zip(x, y)if y>b]);n=len(y);b=median(y[:n//2])*1.2;s=None;l='insufficient_data'
 if n>14 and x[-1]-x[0]>13:
  l='no_change'
  for i in range(6, n-2):
   if min(y[i:i+3])>b:
    s=x[i];r=y[-1]/y[i+2];l='spike_recovery step_stable sustained_rise'.split()[(r>.8)+(r>2)];break
 json.dump(dict(label=l, onset_time=s), open(os.getenv('MAKEFUN_OUTPUT_DIR', '/output')+'/'+file[:-2]+'out', 'w'))