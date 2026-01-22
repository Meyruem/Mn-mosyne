#!/usr/bin/env python3
"""
Test des données envoyées au template admin.html
"""

import urllib.request
import http.cookiejar

def test_template_data():
    """Test des données envoyées au template"""
    
    base_url = "http://localhost:5000"
    
    print("=== TEST DONNÉES TEMPLATE ===\n")
    
    # 1. Connexion admin
    print("1. Connexion admin...")
    try:
        cookie_jar = http.cookiejar.CookieJar()
        opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cookie_jar))
        
        login_data = urllib.parse.urlencode({
            'username': 'admin',
            'password': 'admin'
        }).encode('utf-8')
        
        req = urllib.request.Request(f"{base_url}/admin/login", data=login_data)
        req.add_header('Content-Type', 'application/x-www-form-urlencoded')
        
        with urllib.request.urlopen(req) as response:
            if response.geturl().endswith('/admin/dashboard'):
                print("✅ Connexion admin réussie")
                
                # 2. Accéder au dashboard et vérifier le contenu
                print("\n2. Test contenu dashboard...")
                req2 = urllib.request.Request(f"{base_url}/admin/dashboard")
                
                with urllib.request.urlopen(req2) as response2:
                    content = response2.read().decode('utf-8')
                    
                    # Vérifier les éléments du template
                    if 'usersList' in content:
                        print("✅ usersList trouvé dans le template")
                    else:
                        print("❌ usersList NON trouvé dans le template")
                    
                    if 'scenariosList' in content:
                        print("✅ scenariosList trouvé dans le template")
                    else:
                        print("❌ scenariosList NON trouvé dans le template")
                    
                    # Vérifier les erreurs Jinja2
                    if 'jinja2.exceptions' in content:
                        print("❌ Erreur Jinja2 détectée")
                        # Extraire la ligne d'erreur
                        import re
                        error_match = re.search(r'line (\d+)', content)
                        if error_match:
                            print(f"   Ligne d'erreur: {error_match.group(1)}")
                    else:
                        print("✅ Pas d'erreur Jinja2 détectée")
                    
                    # Vérifier si les utilisateurs sont affichés
                    if 'admin' in content and 'username' in content:
                        print("✅ Données utilisateurs présentes")
                    else:
                        print("❌ Données utilisateurs absentes")
                    
                    # Vérifier le message "Aucun utilisateur enregistré"
                    if 'Aucun utilisateur enregistré' in content:
                        print("ℹ️  Message 'Aucun utilisateur enregistré' affiché")
                    else:
                        print("ℹ️  Liste des utilisateurs affichée")
                    
                    print(f"\n   Taille du contenu: {len(content)} caractères")
                    
            else:
                print("❌ Connexion admin échouée")
                
    except Exception as e:
        print(f"❌ Erreur test: {e}")

if __name__ == "__main__":
    import urllib.parse
    test_template_data()
