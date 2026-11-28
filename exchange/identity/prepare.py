"""Prepare private, disposable OPEX realm copy. Never modifies upstream."""
import json, pathlib, secrets, sys
src=pathlib.Path(sys.argv[1]).resolve()
dest=pathlib.Path(sys.argv[2]).resolve()
dest.mkdir(parents=True, exist_ok=True, mode=0o700)
env=dest/'.env'
if env.exists():
    if not (dest/'realms'/'opex-realm.json').is_file():
        raise SystemExit('Existing environment incomplete; inspect manually')
    print('Existing sandbox configuration retained')
    raise SystemExit(0)
r=dest/'realms';r.mkdir(mode=0o755,exist_ok=True)
j=json.loads(src.read_text())
assert j['realm']=='opex'
j['registrationAllowed']=False
j['resetPasswordAllowed']=False
j['smtpServer']={}
j['identityProviders']=[]
j['identityProviderMappers']=[]
j['users']=[u for u in j.get('users',[]) if u.get('serviceAccountClientId')]
for u in j['users']:u.pop('credentials',None)
j.get('components',{}).pop('org.keycloak.keys.KeyProvider',None)
for c in j['clients']:
    if not c.get('publicClient',False) and c.get('secret'):c['secret']=secrets.token_hex(32)
    c['redirectUris']=['http://127.0.0.1:18080/*']
    c['webOrigins']=['http://127.0.0.1:18080']
    for k in ['rootUrl','baseUrl','adminUrl']:c.pop(k,None)
    a=c.get('attributes',{})
    for k in list(a):
        if 'url' in k.lower() or 'uri' in k.lower():a.pop(k)
f=r/'opex-realm.json';f.write_text(json.dumps(j));f.chmod(0o444)
vals={'DB_PASS':secrets.token_hex(32),'DB_READ_ONLY_PASS':secrets.token_hex(32),'KC_PANEL_PASSWORD':secrets.token_hex(32),'SANDBOX_REALMS_DIR':str(r)}
env.write_text(''.join(f'{k}={v}\n' for k,v in vals.items()));env.chmod(0o600)
print('Private realm prepared; external providers, registration and recovery disabled; client secrets rotated.')
