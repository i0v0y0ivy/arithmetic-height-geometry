import subprocess as s,json
def request(url,p=None):
 a=['curl','-q','-fsS','--max-time','40','--connect-timeout','20']
 if p:a+=['-H','Content-Type: application/json','--data-binary',json.dumps(p)]
 return json.loads(s.check_output(a+[url]))
def check():
 found=request('https://registry.modelcontextprotocol.io/v0.1/servers?search=arithmetic-height')
 candidates=[r['server'] for r in found['servers'] if r['server'].get('title')=='Arithmetic Height Geometry' and r['server'].get('version')=='1.2.0']
 print('Registry results using arithmetic-height',len(found['servers']),'matching title',len(candidates))
 if not candidates:return
 url=candidates[0]['remotes'][0]['url']
 assert url==json.load(open('server.json'))['remotes'][0]['url']
 def rpc(method,p):
  r=request(url,{'jsonrpc':'2.0','method':method,'id':1,'params':p})['result']
  assert not r.get('isError')
  return r.get('structuredContent',r)
 print('Found tools',len(rpc('tools/list',{})['tools']))
 hit=rpc('tools/call',{'name':'search_questions','arguments':{'q':'series for pi','limit':1}})['records'][0]
 print(hit['id'],hit['citation'])
 assert hit['id']=='Q211' and hit['read_source']=={'name':'get_paper','arguments':{'id':'PI-02','page':1}}
 print('page',rpc('tools/call',hit['read_source'])['page_text'][:62])
 assert hit['related_example']=={'name':'pi_series','arguments':{'model':'cubic','terms':80}}
 print('pi',rpc('tools/call',hit['related_example'])['piEstimate'])
if __name__=='__main__':check()
