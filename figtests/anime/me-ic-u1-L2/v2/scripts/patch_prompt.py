import json,sys,re
P=json.load(open('/workspace/v2/anime_prompts_v2.json'))
name,text=sys.argv[1],sys.argv[2]
for L in P['layers']:
    if L['name']==name:
        L['text_v2']=text
        L['prompt_v2']=' '.join([P['style'],text]+([P['isolated']] if L['kind']=='obj' else [])+[P['end']])
        s=L['prompt_v2'].lower()
        assert s.endswith(P['end'].lower())
        for b in ('face','faces','helmet','helmets','rider','riders'): assert not re.search(r'\b'+b+r'\b',s)
        print(L['prompt_v2'])
json.dump(P,open('/workspace/v2/anime_prompts_v2.json','w'),indent=1)
