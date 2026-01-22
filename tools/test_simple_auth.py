#!/usr/bin/env python3
"""
Test simple de l'authentification
"""

import urllib.request
import urllib.parse
import http.cookiejar

def test_simple_auth():
    """Test simple étape par étape"""
    
    base_url = "http://localhost:5000"
    
    print("=== TEST SIMPLE AUTH ===\n")
    
    # 1. Test admin/admin (doit fonctionner après migration)
    print("1. Test admin/admin")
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
            final_url = response.geturl()
            print(f"URL finale: {final_url}")
            
            if final_url.endswith('/admin/dashboard'):
                print("✅ admin/admin fonctionne")
            else:
                print("❌ admin/admin échoue")
                
    except Exception as e:
        print(f"❌ Erreur admin/admin: {e}")
    
    print()
    
    # 2. Créer utilisateur adem
    print("2. Créer utilisateur adem")
    try:
        # Se connecter en admin d'abord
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
                print("✅ Connexion admin réussie pour créer utilisateur")
                
                # Créer adem
                import json
                user_data = json.dumps({
                    "username": "adem",
                    "password": "adem123",
                    "role": "admin"
                }).encode('utf-8')
                
                req2 = urllib.request.Request(f"{base_url}/admin/users")
                req2.add_header('Content-Type', 'application/json')
                
                with urllib.request.urlopen(req2, data=user_data) as response2:
                    print(f"Status création: {response2.status}")
                    if response2.status == 201:
                        result = json.loads(response2.read().decode('utf-8'))
                        print(f"Résultat création: {result}")
                        if result.get('success'):
                            print("✅ Utilisateur adem créé")
                        else:
                            print(f"❌ Erreur création: {result.get('error')}")
                    else:
                        print(f"❌ Erreur HTTP création: {response2.status}")
            else:
                print("❌ Connexion admin échouée")
                
    except Exception as e:
        print(f"❌ Erreur création adem: {e}")
    
    print()
    
    # 3. Test connexion adem/adem123
    print("3. Test connexion adem/adem123")
    try:
        cookie_jar = http.cookiejar.CookieJar()
        opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cookie_jar))
        
        login_data = urllib.parse.urlencode({
            'username': 'adem',
            'password': 'adem123'
        }).encode('utf-8')
        
        req = urllib.request.Request(f"{base_url}/admin/login", data=login_data)
        req.add_header('Content-Type', 'application/x-www-form-urlencoded')
        
        with urllib.request.urlopen(req) as response:
            final_url = response.geturl()
            print(f"URL finale: {final_url}")
            
            if final_url.endswith('/admin/dashboard'):
                print("✅ adem/adem123 fonctionne")
            else:
                print("❌ adem/adem123 échoue")
                
    except Exception as e:
        print(f"❌ Erreur connexion adem: {e}")

if __name__ == "__main__":
    test_simple_auth()
