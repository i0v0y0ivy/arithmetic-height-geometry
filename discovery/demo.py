"""Run this public terminal demo with python -u demo.py. No account or secrets required."""
import json,subprocess,time,textwrap,sys
from urllib.parse import urlsplit
def request(url,p=None):
 a=['curl','-q','-fsS','--max-time','38','--connect-timeout','22']
 if p:a+=['-H','Content-Type: application/json','--data-binary',json.dumps(p)]
 return json.loads(subprocess.check_output(a+[url]))
def wrap(value):
 print('\n'.join(textwrap.wrap(str(value),83,break_on_hyphens=False)))
def panel(n,prompt):
 print('\033[2J\033[H'+'AHG   /   Michael Li     +     Public MCP client                '+n+'  /  06')
 print('-'*82)
 wrap(prompt)
 print()
def call(name,arguments,err=False):
 args=arguments
 print('> '+name+' '+json.dumps(args,ensure_ascii=False))
 r=rpc('tools/call',{'name':name,'arguments':args})
 if err:
  assert r['isError']
  return r['content'][0]['text']
 assert not r['isError']
 return r['structuredContent']
def rpc(method,p):
 return request(url,{'jsonrpc':'2.0','method':method,'id':1,'params':p})['result']
def wait(sec):
 sys.stdout.flush()
 time.sleep(sec)
panel('01','Where can I find a public service for arithmetic height research?')
print('> registry.modelcontextprotocol.io/v0.1/servers?search=arithmetic-height')
found=request('https://registry.modelcontextprotocol.io/v0.1/servers?search=arithmetic-height')
entry=next(r['server'] for r in found['servers'] if r['server']['title']=='Arithmetic Height Geometry' and r['server']['version']=='1.2.0')
url=entry['remotes'][0]['url']
assert url=='https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/mcp'
print('  '+entry['title']+'    v'+entry['version'])
print('  '+url)
tools=rpc('tools/list',{})['tools']
print('> tools/list  ('+str(len(tools))+')')
wrap('  '.join(x['name'] for x in tools))
wait(4)
panel('02','How can a first determination depth lead to a series for pi?')
hit=call('search_questions',{'q':'series for pi','limit':1})['records'][0]
assert hit['id']=='Q211'
print(hit['id']+'    '+hit['author']+'    '+hit['license'])
wrap(hit['question']['en']);print()
wrap(hit['answer']['en'])
wait(8)
panel('03','Find the source and give me the exact PDF page.')
ref=call('get_question',{'id':hit['id']})
wrap(ref['citation']);print()
assert ref['read_source']=={'name':'get_paper','arguments':{'id':'PI-02','page':1}}
page=call(**ref['read_source'])
print(page['title']['en']+'   |   page '+str(page['page'])+' of '+str(page['pages']))
wrap(page['scope']['en'])
wait(7)
panel('04','Evaluate the cubic example with 80 terms. How precise is the result?')
assert ref['related_example']=={'name':'pi_series','arguments':{'model':'cubic','terms':80}}
v=call(**ref['related_example'])
print('Estimate of pi     '+v['piEstimate'])
print('Mean depth         '+v['mean'])
print('Series base        '+str(v['beta'])+'\n')
wrap(v['precisionCaveat'])
wait(6)
panel('05','Which theorem covers the rank gap? Compute the rank for [1,2,4,-6].')
res=call('get_theorem',{'id':'AHG-03','lang':'en','section':'scope'})
print(res['en']['title']);print()
wrap(res['en']['scope_tex'][:246])
print()
v=call('cubic_rank',{'coefficients':[1,2,4,-6]})
print('Exact second rank  '+str(v['rank']))
assert v['rank']==3
wait(6)
panel('06','What happens when I request 81 terms?')
print('Response from the public validation check')
wrap(call('pi_series',{'model':'cubic','terms':81},True))
print()
print('Use 1 to 80 terms for this computation.')
print('Research drafts  /  Check all hypotheses in the original paper.')
print(url.rsplit('/api/mcp',1)[0]+'/questions')
wait(5)
