import os,json
M=lambda a:sorted(a)[len(a)//2]
f=os.listdir('/input')[0]
t,v=json.load(open('/input/'+f)).values()
m=M(v)
A=[z for z in zip(t,v)if z[1]>m/3]
n=len(A);L=4;o=None
if n>14:
 ta,va=zip(*A)
 j=next((i for i in range(20,n)if M(va[i:i+3])>1.18*M(va[i-20:i])),0)
 if 0<j<n-6 and ta[-1]-ta[j]>=14:
  o=ta[j];Q,e,p=M(va[j-20:j]),M(va[-6:]),max(va);L=2*(e<.65*Q+.35*p)or 1*(e<=1.2*M(va[j+3:j+9]))
 elif j<1 and ta[-1]-ta[0]>=14:L=3
json.dump(dict(label='sustained_rise step_stable spike_recovery no_change insufficient_data'.split()[L],onset_time=o),open(f'/output/{f[:-2]}out','w'))