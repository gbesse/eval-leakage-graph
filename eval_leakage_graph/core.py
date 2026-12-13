from collections import deque
import re,itertools
from .common import unique_ids,identifier

def run(data):
    records=data['records'];links=data.get('links',[])
    if len(records)>2000 or len(links)>10000:raise ValueError('size')
    ids=set(unique_ids(records));unique_ids(links);by={r['id']:r for r in records};graph={key:[] for key in ids};hashes={};ignored=[]
    def edge(a,b,reason):graph[a].append((b,reason));graph[b].append((a,reason))
    for r in records:
        identifier(r['split']);h=r.get('content_sha256')
        if h is not None:
            if not isinstance(h,str) or not re.fullmatch('[0-9a-f]{64}',h):raise ValueError('hash')
            if h in hashes:edge(r['id'],hashes[h],{'kind':'equal_declared_hash','sha256':h})
            else:hashes[h]=r['id']
    for link in links:
        a,b=link['from'],link['to']
        if a not in ids or b not in ids or type(link['confirmed']) is not bool:raise ValueError('link')
        if link['confirmed']:edge(a,b,{'kind':'confirmed_declared_lineage','link':link['id']})
        else:ignored.append(link['id'])
    seen=set();components=[]; remaining_witnesses = 200
    for root in sorted(ids):
        if root in seen:continue
        queue=deque([root]);seen.add(root);members=[]
        while queue:
            a=queue.popleft();members.append(a)
            for b,_ in graph[a]:
                if b not in seen:seen.add(b);queue.append(b)
        splits={by[k]['split'] for k in members};witnesses=[]
        witness_total = len(splits) * (len(splits) - 1) // 2
        witness_count = min(witness_total, remaining_witnesses)
        remaining_witnesses -= witness_count
        sample = itertools.islice(itertools.combinations(sorted(splits),2), witness_count)
        for a_split,b_split in sample:
            start=min(k for k in members if by[k]['split']==a_split);queue=deque([start]);paths={start:[]};found=None
            while queue:
                a=queue.popleft()
                if by[a]['split']==b_split:
                    found=[]
                    while a!=start:
                        previous,why=paths[a]
                        found.append({'from':previous,'to':a,**why})
                        a=previous
                    found.reverse()
                    break
                for b,why in graph[a]:
                    if b not in paths:
                        paths[b]=(a,why)
                        queue.append(b)
            witnesses.append({'splits':[a_split,b_split],'path':found})
        components.append({'records':sorted(members),'splits':sorted(splits),'crosses_split':len(splits)>1,'witnesses':witnesses,'omitted_split_pair_witnesses':witness_total-witness_count})
    return {'components':components,'leaking_component_count':sum(c['crosses_split'] for c in components),'ignored_unconfirmed_links':ignored,'scope':'supplied hashes and lineage declarations; no semantic duplicate discovery or file-hash authenticity verification'}
