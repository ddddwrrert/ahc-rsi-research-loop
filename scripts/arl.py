#!/usr/bin/env python3
"""Portable bookkeeping, not an RSI runner. Python 3.9+, standard library only."""
import argparse, hashlib, json, math, os, sys, tempfile
from pathlib import Path
from datetime import datetime, timezone

PHASES = ['P0','P1','P2','P3','P4','P5','P6','P7']
PROTOCOL = ['baseline_sha256','baseline_receipt_sha256','input_set_sha256','evaluator_sha256','scoring_rule','model_config_sha256','resource_policy_sha256','search_seeds','candidate_budget']

def read(p):
    return json.loads(Path(p).read_text(encoding='utf-8'))

def write(p, obj):
    p = Path(p); p.parent.mkdir(parents=True, exist_ok=True)
    fd, name = tempfile.mkstemp(dir=p.parent, prefix='.arl-', suffix='.tmp')
    try:
        with os.fdopen(fd,'w',encoding='utf-8') as f:
            json.dump(obj,f,ensure_ascii=False,indent=2,allow_nan=False); f.write('\n')
        os.replace(name,p)
    finally:
        if os.path.exists(name): os.unlink(name)

def require(ok,msg):
    if not ok: raise ValueError(msg)

def now(): return datetime.now(timezone.utc).isoformat()

def number(v): return isinstance(v,(int,float)) and not isinstance(v,bool) and math.isfinite(v)

def init(args):
    root=Path(args.workspace); state=root/'state.json'
    require(not state.exists(),'Workspace already initialized; use status.')
    cfg=read(args.config)
    require(cfg.get('mode') in ['review','auto'],'mode must be review or auto')
    require(cfg.get('search_seeds')==50 and cfg.get('candidate_budget')==100,'Standard comparison is 50 seeds / 100 allocations; custom protocols require separate manual registration.')
    require(isinstance(cfg.get('tasks'),list) and cfg['tasks'],'tasks must be nonempty')
    for k in ['diagnostic_pass_limit','diagnostic_intervention_limit','infrastructure_repair_limit','max_iterations']:
        require(type(cfg.get(k)) is int and cfg[k]>=0, f'Invalid {k}')
    for folder in ['raw','manifests','analysis','snapshots','designs','builds','benchmarks','decisions','exports']:
        (root/folder).mkdir(parents=True,exist_ok=True)
    write(root/'project.json',cfg)
    write(state,{'phase':'P0','iteration':0,'diagnostic_passes':0,'diagnostic_interventions':0,'infrastructure_repairs':0,'allocations':0,'api_cost_usd_known':0,'unknown_cost_events':0,'wall_hours_known':0,'history':[],'created_at':now()})
    print(state)

def status(args):
    root=Path(args.workspace); s=read(root/'state.json'); c=read(root/'project.json')
    alerts=[]
    for key,cap in [('diagnostic_passes','diagnostic_pass_limit'),('diagnostic_interventions','diagnostic_intervention_limit'),('infrastructure_repairs','infrastructure_repair_limit'),('iteration','max_iterations'),('allocations','max_total_candidate_allocations'),('api_cost_usd_known','max_api_cost_usd'),('wall_hours_known','max_wall_hours')]:
        if number(c.get(cap)) and s[key]>=c[cap]: alerts.append(f'{cap} reached: {s[key]}/{c[cap]}')
    if not c.get('approved') or any(c.get(k) is None for k in ['max_total_candidate_allocations','max_api_cost_usd','max_wall_hours']): alerts.append('Live execution envelope not fully approved/configured.')
    if s['unknown_cost_events']: alerts.append('Unknown API cost recorded; reconcile before authorizing additional paid work.')
    print(json.dumps({'state':s,'alerts':alerts},ensure_ascii=False,indent=2))

def record(args):
    root=Path(args.workspace); s=read(root/'state.json'); c=read(root/'project.json')
    # Record observed events even when limits have already been breached.
    if args.kind=='phase':
        target=args.value
        require(target in PHASES,'Unknown phase')
        old=s['phase']; allowed=PHASES.index(target)==PHASES.index(old)+1 or (old=='P6' and target=='P3') or target=='P7'
        require(allowed,f'Illegal phase transition {old} -> {target}')
        s['phase']=target
    elif args.kind=='diagnostic-pass': s['diagnostic_passes']+=1
    elif args.kind=='diagnostic-intervention': s['diagnostic_interventions']+=1
    elif args.kind=='repair': s['infrastructure_repairs']+=1
    elif args.kind=='iteration': s['iteration']+=1
    elif args.kind=='spend':
        require(args.allocations>=0 and number(args.wall_hours) and args.wall_hours>=0,'Invalid spend')
        require(args.cost is None or number(args.cost) and args.cost>=0,'Invalid cost')
        s['allocations']+=args.allocations; s['wall_hours_known']+=args.wall_hours
        if args.cost is None: s['unknown_cost_events']+=1
        else: s['api_cost_usd_known']+=args.cost
    s['history'].append({'time':now(),'kind':args.kind,'value':args.value,'note':args.note,'allocations':args.allocations,'cost_usd':args.cost,'wall_hours':args.wall_hours})
    write(root/'state.json',s); status(args)

def valid_run(r):
    require(r.get('status')=='complete','Incomplete run: '+str(r.get('run_id')))
    p=r.get('protocol',{})
    require(all(k in p and p[k] not in (None,'','replace-me') for k in PROTOCOL),'Missing protocol identity')
    require(p['search_seeds']==50 and p['candidate_budget']==100,'Not standard formal protocol')
    require(r.get('allocated')==p['candidate_budget'] and r.get('verified_receipts')==p['candidate_budget'],'Allocation or receipt count mismatch')
    require(number(r.get('baseline_score')) and r['baseline_score']>0,'Requires positive baseline; use preregistered manual normalization otherwise')
    require(number(r.get('best_verified_score')) and r['best_verified_score']>=r['baseline_score'],'Invalid verified best')
    require(r.get('evidence_path') not in (None,'','relative/path/to/verified/evidence'),'Missing evidence pointer')
    require(r.get('framework_sha256') not in (None,'','replace-me'),'Missing framework identity')
    require(r.get('arm') in ('original','new'),'arm must be original or new')
    require(all(r.get(k) not in (None,'','replace-me','AHCXXX') for k in ['run_id','pair_id','task']),'Missing run identity')

def compare_pair(a,b):
    valid_run(a); valid_run(b)
    require(a['arm']=='original' and b['arm']=='new','Expected original then new')
    require(a['task']==b['task'] and a['pair_id']==b['pair_id'] and a['run_id']!=b['run_id'],'Pair identity mismatch')
    require(a['protocol']==b['protocol'],'Protocol mismatch')
    require(a['baseline_score']==b['baseline_score'],'Baseline mismatch')
    base=a['baseline_score']; delta=b['best_verified_score']-a['best_verified_score']
    h=b.get('historical_best'); hist= b['best_verified_score']>h if b.get('historical_comparable') is True and number(h) else None
    return {'task':a['task'],'pair_id':a['pair_id'],'original_best':a['best_verified_score'],'new_best':b['best_verified_score'],'absolute_delta':delta,'normalized_paired_effect':delta/base,'historical_breakthrough':hist,'original_cost_usd':a.get('api_cost_usd'),'new_cost_usd':b.get('api_cost_usd'),'limitation':'Descriptive comparison of submitted manifests; evidence authenticity and statistical validity require separate review.'}

def compare(args):
    result=compare_pair(read(args.original),read(args.new))
    if args.output: write(args.output,result)
    print(json.dumps(result,ensure_ascii=False,indent=2))

def manifest(args):
    root=Path(args.directory).resolve(); require(root.is_dir(),'Directory not found'); out=Path(args.output).resolve()
    require(not out.is_relative_to(root) if hasattr(out,'is_relative_to') else root not in out.parents,'Write manifest outside hashed tree')
    rows=[]
    for p in sorted(root.rglob('*')):
        if p.is_symlink(): raise ValueError(f'Symlink requires explicit review: {p.relative_to(root)}')
        if p.is_file():
            h=hashlib.sha256()
            with p.open('rb') as f:
                for chunk in iter(lambda:f.read(1024*1024),b''): h.update(chunk)
            rows.append({'path':p.relative_to(root).as_posix(),'size':p.stat().st_size,'sha256':h.hexdigest()})
    write(out,{'files':rows}); print(f'{len(rows)} files hashed')

def main():
    p=argparse.ArgumentParser(description=__doc__); sub=p.add_subparsers(dest='cmd',required=True)
    x=sub.add_parser('init'); x.add_argument('workspace'); x.add_argument('--config',required=True); x.set_defaults(func=init)
    x=sub.add_parser('status'); x.add_argument('workspace'); x.set_defaults(func=status)
    x=sub.add_parser('record'); x.add_argument('workspace'); x.add_argument('kind',choices=['phase','diagnostic-pass','diagnostic-intervention','repair','iteration','spend']); x.add_argument('--value',default=''); x.add_argument('--note',required=True); x.add_argument('--allocations',type=int,default=0); x.add_argument('--cost',type=float); x.add_argument('--wall-hours',type=float,default=0); x.set_defaults(func=record)
    x=sub.add_parser('compare'); x.add_argument('original'); x.add_argument('new'); x.add_argument('--output'); x.set_defaults(func=compare)
    x=sub.add_parser('manifest'); x.add_argument('directory'); x.add_argument('output'); x.set_defaults(func=manifest)
    args=p.parse_args()
    try: args.func(args)
    except (ValueError,KeyError,OSError,TypeError) as e: p.exit(2,f'ARL: {e}\n')
if __name__=='__main__': main()
