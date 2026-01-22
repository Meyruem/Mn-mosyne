from app import app

print('=== TOUTES LES ROUTES FLASK ===')
for rule in app.url_map.iter_rules():
    methods = ','.join(rule.methods - {'HEAD', 'OPTIONS'})
    print(f'{rule.rule} [{methods}] -> {rule.endpoint}')
