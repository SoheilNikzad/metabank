"""Prepare a Compose override to reuse existing storage when changing project name.
No stop, deletion or migration is performed by this generator.
"""
import json, subprocess, sys, pathlib, yaml
old, target, out = sys.argv[1:]
def docker(*args):
    return subprocess.check_output(['docker',*args],text=True)
ids=docker('ps','-aq','--filter',f'label=com.docker.compose.project={old}').split()
assert len(ids)==24
cs=json.loads(docker('inspect',*ids))
assert all(c['State']['Running'] for c in cs)
volumes={}; services={}
for c in cs:
    service=c['Config']['Labels']['com.docker.compose.service']
    assert set(c['NetworkSettings']['Networks'])=={old+'_default'}
    for m in c['Mounts']:
        if m['Type']!='volume':continue
        name=m['Name']
        assert name
        if name.startswith(old+'_'):
            key=name[len(old)+1:]
        else:
            key='retained-'+service+'-'+str(len(volumes))
            services.setdefault(service,{'volumes':[]})['volumes'].append({'type':'volume','source':key,'target':m['Destination'],'read_only':not m['RW']})
        volumes[key]={'external':True,'name':name}
result={'name':target,'services':services,'volumes':volumes,'networks':{'default':{'external':True,'name':old+'_default'}}}
pathlib.Path(out).write_text(yaml.safe_dump(result,sort_keys=False))
print('Retained existing volumes:',len(volumes),'including anonymous:',sum(k.startswith('retained-') for k in volumes))
