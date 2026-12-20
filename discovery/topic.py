"""Discover a candidate using topic words alone. Check the selected origin before connecting.
Run with Python 3.10+ and curl. Search results can change."""
from discover import request
import json,re
def run():
 query='geometry'
 words={'pi','ranks','proofs','math','questions'}
 result=request('https://registry.modelcontextprotocol.io/v0.1/servers?limit=100&search='+query)
 servers=[s['server'] for s in result['servers']]
 candidates=[]
 for s in servers:
  terms=set(re.findall(r'[a-z]+',s.get('description','').lower()))
  candidates.append((len(words&terms),s))
 score,srv=max(candidates,key=lambda p:p[0])
 assert score>0 and len([p for p in candidates if p[0]==score])==1
 print('Query:',query,'| records:',len(servers),'| topic words:',sorted(words),'| matches:',score)
 print('Chosen:',srv.get('title'),'-',srv['description'])
 remote=next(x['url'] for x in srv['remotes'] if x['type']=='streamable-http')
 # The selected endpoint is compared with an approved service *after* selection.
 assert remote==json.load(open('server.json'))['remotes'][0]['url']
 def tool(name,args):
  payload={'jsonrpc':'2.0','id':1,'method':'tools/call','params':{'name':name,'arguments':args}}
  r=request(remote,payload)['result']
  assert not r['isError']
  return r['structuredContent']
 hit=tool('search_questions',{'q':'series for pi','limit':1})['records'][0]
 print(hit['citation'])
 src=hit['read_source']
 assert src['name']=='get_paper'
 paper=tool(src['name'],src['arguments'])
 print('Source:',paper['id'],'page',paper['page'],'|',paper['title']['en'])
 ex=hit['related_example']
 assert ex['name']=='pi_series' and ex['arguments'].get('terms')==80
 v=tool(ex['name'],ex['arguments'])
 print('Approximation:',v['piEstimate'],v['precisionCaveat'])
if __name__=='__main__':run()
