"""usage: LATER=<folder of commentary .txt> python3 -I src/later/find.py [-n CONTEXT] [-f FILE_SUBSTRING] PATTERN [PATTERN...]
Search the later commentaries (whitespace, punctuation and common variant characters ignored). Prints source file + context."""
import sys,re,glob,os
P=os.environ.get('LATER',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','sources','commentaries')).rstrip('/')+'/'
a=sys.argv[1:]; n=120; fs=''
while a and a[0] in('-n','-f'):
    if a[0]=='-n': n=int(a[1])
    else: fs=a[1]
    a=a[2:]
VAR=dict(zip('爲无衆旣眞僞溟㝠耶徧遍閒羣囘顏廻迴己巳己强彊尸屍説','為無眾既真偽冥冥邪遍遍間群回顔回回已已已強強屍屍說'))
def key(s):
    k=[];ix=[]
    for i,c in enumerate(s):
        if re.match(r'[\u3400-\u9fff\U00020000-\U0003ffff]',c): k.append(VAR.get(c,c)); ix.append(i)
    return ''.join(k),ix
if __name__=='__main__':
    for pat in a:
        k,_=key(pat); print('####',pat)
        for f in sorted(glob.glob(P+'*.txt')):
            if fs not in f: continue
            s=open(f).read(); t,ix=key(s); p=-1; last=-10**9; c=0
            while True:
                p=t.find(k,p+1)
                if p<0 or c>=6: break
                if p-last<n: continue
                last=p; c+=1
                x=s[ix[max(0,p-n//3)]:ix[min(len(ix)-1,p+n)]]
                print(f'[{os.path.basename(f)[:-4]}]',re.sub(r'\s+','',x))
