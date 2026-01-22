#!/usr/bin/env python3
"""
Test détaillé pour voir les messages d'erreur exacts
"""

import urllib.request
import json
import http.cookiejar

def test_add_user_detailed():
    """Test détaillé avec affichage des erreurs"""
    
    base_url = "http://localhost:5000"
    
    print("=== TEST DÉTAILLÉ AJOUT UTILISATEUR ===\n")
    
    # Créer un cookie jar pour maintenir la session
    cookie_jar = http.cookiejar.CookieJar()
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cookie_jar))
    urllib.request.install_opener(opener)
    
    # 1. Connexion admin
    print("1. Connexion admin...")
    try:
        login_data = urllib.parse.urlencode({
            'username': 'admin',
            'password': 'admin'
        }).encode('utf-8')
        
        req = urllib.request.Request(f"{base_url}/admin/login", data=login_data)
        req.add_header('Content-Type', 'application/x-www-form-urlencoded')
        
        with urllib.request.urlopen(req) as response:
            if response.geturl().endswith('/admin/dashboard'):
                print("✅ Connexion admin réussie")
            else:
                print("❌ Connexion admin échouée")
                return
    except Exception as e:
        print(f"❌ Erreur connexion: {e}")
        return
    
    print()
    
    # 2. Test POST user valide
    print("2. Test POST /admin/users (utilisateur valide)")
    test_user = {
        "username": f"testuser_{int(time.time())}",
        "password": "testpass123",
        "role": "admin"
    }
    
    try:
        req = urllib.request.Request(f"{base_url}/admin/users")
        req.add_header('Content-Type', 'application/json')
        data = json.dumps(test_user).encode('utf-8')
        
        with urllib.request.urlopen(req, data=data) as response:
            status_code = response.status
            response_data = response.read().decode('utf-8')
            
            print(f"Status Code: {status_code}")
            print(f"Response: {response_data}")
            
            if status_code == 201:
                result = json.loads(response_data)
                if result.get('success'):
                    print(f"✅ Utilisateur {test_user['username']} créé avec succès")
                    print(f"   Message: {result.get('message')}")
                else:
                    print(f"❌ Erreur création: {result.get('error')}")
            else:
                print(f"❌ Erreur HTTP: {status_code}")
    except urllib.error.HTTPError as e:
        print(f"❌ HTTP Error {e.code}: {e.reason}")
        try:
            error_data = e.read().decode('utf-8')
            print(f"Error Response: {error_data}")
        except:
            pass
    except Exception as e:
        print(f"❌ Erreur POST user: {e}")
    
    print()
    
    # 3. Test POST username existant
    print("3. Test POST /admin/users (username existant)")
    duplicate_user = {
        "username": "admin",
        "password": "testpass123",
        "role": "admin"
    }
    
    try:
        req = urllib.request.Request(f"{base_url}/admin/users")
        req.add_header('Content-Type', 'application/json')
        data = json.dumps(duplicate_user).encode('utf-8')
        
        with urllib.request.urlopen(req, data=data) as response:
            status_code = response.status
            response_data = response.read().decode('utf-8')
            
            print(f"Status Code: {status_code}")
            print(f"Response: {response_data}")
            
            if status_code == 400:
                result = json.loads(response_data)
                if not result.get('success'):
                    print("✅ Erreur correctement gérée pour username existant")
                    print(f"   Message: {result.get('error')}")
                else:
                    print(f"❌ Erreur inattendue: {result}")
            else:
                print(f"❌ Devrait retourner 400, a reçu {status_code}")
    except urllib.error.HTTPError as e:
        print(f"❌ HTTP Error {e.code}: {e.reason}")
        try:
            error_data = e.read().decode('utf-8')
            print(f"Error Response: {error_data}")
            if 'existe déjà' in error_data:
                print("✅ Erreur username existant correctement détectée")
        except:
            pass
    except Exception as e:
        print(f"❌ Erreur POST duplicate: {e}")
    
    print()
    
    # 4. Test POST champs manquants
    print("4. Test POST /admin/users (champs manquants)")
    invalid_user = {
        "username": "",
        "password": "test",
        "role": "admin"
    }
    
    try:
        req = urllib.request.Request(f"{base_url}/admin/users")
        req.add_header('Content-Type', 'application/json')
        data = json.dumps(invalid_user).encode('utf-8')
        
        with urllib.request.urlopen(req, data=data) as response:
            status_code = response.status
            response_data = response.read().decode('utf-8')
            
            print(f"Status Code: {status_code}")
            print(f"Response: {response_data}")
            
            if status_code == 400:
                result = json.loads(response_data)
                if not result.get('success'):
                    print("✅ Erreur correctement gérée pour champs manquants")
                    print(f"   Message: {result.get('error')}")
                else:
                    print(f"❌ Devrait échouer: {result}")
            else:
                print(f"❌ Devrait retourner 400, a reçu {status_code}")
    except urllib.error.HTTPError as e:
        print(f"❌ HTTP Error {e.code}: {e.reason}")
        try:
            error_data = e.read().decode('utf-8')
            print(f"Error Response: {error_data}")
            if 'obligatoire' in error_data:
                print("✅ Erreur champs manquants correctement détectée")
        except:
            pass
    except Exception as e:
        print(f"❌ Erreur POST invalid: {e}")

if __name__ == "__main__":
    import time
    import urllib.parse
    test_add_user_detailed()
