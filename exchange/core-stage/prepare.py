"""Generate an isolated Compose stage from the pinned upstream Compose definition."""
import json, pathlib, re, secrets, sys, yaml
src=pathlib.Path(sys.argv[1]).resolve(); rt=pathlib.Path(sys.argv[2]).resolve()
base=yaml.safe_load((src/'docker-compose.yml').read_text())
no_vault=yaml.safe_load((src/'docker-compose.no-vault.yml').read_text())['services']
identity=dict(x.split('=',1) for x in (rt/'.env').read_text().splitlines() if x)
realm=json.loads((rt/'realms/opex-realm.json').read_text())
clients={c['clientId']:c.get('secret','') for c in realm['clients']}
target=['kafka-1','kafka-2','kafka-3','redis','redis-cache','consul','postgres-accountant','postgres-eventlog','postgres-matching-gateway','postgres-market','postgres-api','postgres-wallet','postgres-bc-gateway','accountant','eventlog','matching-engine','matching-gateway','market','wallet','api','auth-gateway','bc-gateway']
services={}
for name in target:
    s=base['services'][name]
    s.pop('container_name',None); s.pop('ports',None); s.pop('build',None)
    s['networks']=['default']
    env=s.get('environment',{})
    if isinstance(env,list):env=dict(v.split('=',1) for v in env if '=' in v)
    if name in no_vault:
        env.update(dict(v.split('=',1) for v in no_vault[name]['environment']))
    if name in ['accountant','eventlog','matching-gateway','market','wallet','api','bc-gateway']:
        env.update({'SPRING_CLOUD_VAULT_ENABLED':'false','SPRING_CLOUD_BOOTSTRAP_ENABLED':'false','SPRING_CLOUD_CONSUL_CONFIG_ENABLED':'false','dbusername':'opex','dbpassword':'${DB_PASS}','VAULT_HOST':'disabled','CUSTOM_MESSAGE_URL':'http://disabled.invalid','CUSTOM_MESSAGE_ENABLED':'false','CUSTOM_USER_LANGUAGE_ENABLED':'false'})
    if 'JAVA_OPTS' in env:env['JAVA_OPTS']=re.sub(r' -agentlib:jdwp=\S+','',env['JAVA_OPTS'])
    if name.startswith('kafka-'):env['KAFKA_HEAP_OPTS']='-Xms256m -Xmx512m'
    if name in ['matching-engine','matching-gateway','wallet']:env['SYMBOLS']='BTC_USDT,ETH_USDT'
    if name=='consul':s['image']='hashicorp/consul:latest';s['command']=['agent','-dev','-client=0.0.0.0']
    s['environment']=env
    s['mem_limit']='1200m' if name.startswith('kafka-') or name in ['api','wallet','market','accountant'] else '768m' if name in ['eventlog','matching-gateway','matching-engine','auth-gateway','bc-gateway'] else '512m'
    # Existing Keycloak is supplied by the separate identity Compose file.
    services[name]=s
volumes={v.split(':',1)[0] for s in services.values() for v in s.get('volumes',[]) if isinstance(v,str) and not v.startswith(('.','/'))}
config={'services':services,'volumes':{v:base.get('volumes',{}).get(v) or {} for v in sorted(volumes)}}
out=rt/'core-stage.yml';out.write_text(yaml.safe_dump(config,sort_keys=False));out.chmod(0o600)
envpath=rt/'core-stage.env'
if envpath.exists(): print('Retained existing private core environment');raise SystemExit(0)
env=identity|{'DB_USER':'opex','KAFKA_CLUSTER_ID':secrets.token_urlsafe(16),'KC_ISSUER_URL':'http://keycloak:8080/realms/opex','KEYCLOAK_FRONTEND_URL':'http://keycloak:8080','APP_NAME':'MetaBank Exchange sandbox','APP_BASE_URL':'http://api:8080','API_KEY_CLIENT_SECRET':clients['opex-api-key'],'KC_ADMIN_CLIENT_SECRET':clients['opex-admin'],'KC_PRE_AUTH_CLIENT_SECRET':clients['pre-auth-client'],'api_crypto_key':secrets.token_hex(16),'BACKEND_USER':'sandbox','VAULT_HOST':'disabled','SPRING_CLOUD_VAULT_ENABLED':'false','TRADE_VOLUME_CALCULATION_CURRENCY':'USDT','WITHDRAW_VOLUME_CALCULATION_CURRENCY':'USDT','TOTAL_ASSET_CALCULATION_CURRENCY':'USDT','WALLET_BACKUP_ENABLED_STORAGE':'false','WALLET_BACKUP_ENABLED_GOOGLE_DRIVE':'false','WITHDRAW_LIMIT_ENABLED':'true','WITHDRAW_OTP_REQUIRED_COUNT':'1','WITHDRAW_BANK_ACCOUNT_VALIDATION':'true','CAPTCHA_ENABLED':'false','CUSTOM_MESSAGE_URL':'http://disabled.invalid','CUSTOM_MESSAGE_ENABLED':'false','CUSTOM_USER_LANGUAGE_ENABLED':'false','SWAGGER_API_DOCS_ENABLED':'true','SWAGGER_UI_ENABLED':'false','SWAGGER_AUTH_ENABLED':'true','SWAGGER_AUTH_AUTHORITY':'ROLE_admin','ALLOWED_ORIGINS':'http://127.0.0.1:18080','OPEN_API_SERVER_URL_API':'http://api:8080','OPEN_API_SERVER_URL_AUTH':'http://auth-gateway:8080','SUPPORT_ATTACHMENTS_BUCKET':'sandbox-disabled','DRIVE_FOLDER_ID':'-','STORAGE_FOLDER_ID':'-','GOOGLE_CLIENT_ID':'disabled'}
for v in re.findall(r'\$\{([A-Za-z_][A-Za-z0-9_]*)\}',out.read_text())+re.findall(r'\$([A-Z][A-Z_0-9]+)',out.read_text()):
    env.setdefault(v,'')
envpath.write_text(''.join(f'{k}={v}\n' for k,v in env.items()));envpath.chmod(0o600)
print('Generated core stage from upstream, private environment saved.')
