import json,sys,glob,base64,os
f=glob.glob('/tmp/claude-tool-results/*/*'+sys.argv[1]+'*')[0];out='/home/claude/lot/'+sys.argv[2];os.makedirs(out,exist_ok=True)
a=json.load(open(f));t=a[0]['text'].split('\n\n(captured at')[0];d=json.loads(t);d=json.loads(d) if isinstance(d,str) else d
for k,v in list(d.items()):
    if isinstance(v,str) and v.startswith('data:image'):open(f'{out}/{k}.jpg','wb').write(base64.b64decode(v.split(',')[1]));d.pop(k);print('img',k)
d.pop('_pad',None);print(json.dumps(d,ensure_ascii=False,indent=0)[:3000])
