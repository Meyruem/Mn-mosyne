from app import app

print('=== ROUTES FLASK ===')
for rule in app.url_map.iter_rules():
    if 'admin' in rule.rule or 'login' in rule.rule:
        methods = ','.join(rule.methods - {'HEAD', 'OPTIONS'})
        print(f'{rule.rule} [{methods}] -> {rule.endpoint}')
