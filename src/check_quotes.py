"""Every 「…」 in the notes of a 老子 authoring file must be found in the source files (punctuation ignored).
python3 -I check_quotes.py <file.txt> <source files...>   Prints quotations not found: look at each by hand."""
import re,sys
H=lambda t:''.join(re.findall(r'[\u3400-\u9fff\U00020000-\U0003ffff]',t))
src=[(f,H(open(f,encoding='utf-8').read())) for f in sys.argv[2:]]
n=bad=0; sid=0
for line in open(sys.argv[1],encoding='utf-8'):
    if line.startswith('T: '): sid+=1
    if line[:3] in ('N: ','D: ','C: '):
        body=line.split('|')[2] if line[0]=='N' else line[3:]
        for q in re.findall(r'「([^「」]*)」',body):
            for part in re.split('……|…',q):
                h=H(part)
                if len(h)<4: continue
                n+=1
                if not any(h in t for _,t in src): bad+=1; print(f'{sid:03d} {line[0]} NOT FOUND 「{part}」')
print('quotations of 4+ characters',n,'not found',bad)
