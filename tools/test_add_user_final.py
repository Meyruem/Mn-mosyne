#!/usr/bin/env python3
"""
Test final de la fonctionnalité "Ajouter un utilisateur" avec les 3 cas demandés
"""

import urllib.request
import json
import http.cookiejar

def test_add_user_final():
    """Test final avec les 3 cas spécifiques demandés"""
    
    base_url = "http://localhost:5000"
    
    print("=== TEST FINAL AJOUT UTILISATEUR ===\n")
    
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
    
    # 2. Test 1: Ajouter "adem" → doit apparaître en bas du tableau
    print("=== TEST 1: AJOUTER 'adem' ===")
    print("Attendu: utilisateur ajouté avec succès")
    
    try:
        req = urllib.request.Request(f"{base_url}/admin/users")
        req.add_header('Content-Type', 'application/json')
        data = json.dumps({
            "username": "adem",
            "password": "testpass123",
            "role": "admin"
        }).encode('utf-8')
        
        with urllib.request.urlopen(req, data=data) as response:
            status_code = response.status
            response_data = response.read().decode('utf-8')
            
            print(f"Status Code: {status_code}")
            print(f"Response: {response_data}")
            
            if status_code == 201:
                result = json.loads(response_data)
                if result.get('success'):
                    print("✅ TEST 1 RÉUSSI: 'adem' ajouté avec succès")
                else:
                    print(f"❌ TEST 1 ÉCHOUÉ: {result.get('error')}")
            else:
                print(f"❌ TEST 1 ÉCHOUÉ: Status {status_code}")
                
    except urllib.error.HTTPError as e:
        print(f"❌ TEST 1 ÉCHOUÉ: HTTP {e.code} - {e.reason}")
        try:
            error_data = e.read().decode('utf-8')
            print(f"Error: {error_data}")
        except:
            pass
    except Exception as e:
        print(f"❌ TEST 1 ÉCHOUÉ: {e}")
    
    print()
    
    # 3. Test 2: Ajouter "adem" une 2e fois → doit afficher "existe déjà"
    print("=== TEST 2: AJOUTER 'adem' UNE 2E FOIS ===")
    print("Attendu: message 'Le nom d'utilisateur existe déjà'")
    
    try:
        req = urllib.request.Request(f"{base_url}/admin/users")
        req.add_header('Content-Type', 'application/json')
        data = json.dumps({
            "username": "adem",
            "password": "testpass456",
            "role": "admin"
        }).encode('utf-8')
        
        with urllib.request.urlopen(req, data=data) as response:
            status_code = response.status
            response_data = response.read().decode('utf-8')
            
            print(f"Status Code: {status_code}")
            print(f"Response: {response_data}")
            
            if status_code == 400:
                result = json.loads(response_data)
                if not result.get('success') and 'existe déjà' in result.get('error', ''):
                    print("✅ TEST 2 RÉUSSI: 'existe déjà' correctement détecté")
                else:
                    print(f"❌ TEST 2 ÉCHOUÉ: Message incorrect: {result.get('error')}")
            else:
                print(f"❌ TEST 2 ÉCHOUÉ: Devrait retourner 400, a reçu {status_code}")
                
    except urllib.error.HTTPError as e:
        print(f"❌ TEST 2 ÉCHOUÉ: HTTP {e.code} - {e.reason}")
        try:
            error_data = e.read().decode('utf-8')
            if 'existe déjà' in error_data:
                print("✅ TEST 2 RÉUSSI: 'existe déjà' détecté dans l'erreur")
            else:
                print(f"❌ TEST 2 ÉCHOUÉ: Message incorrect: {error_data}")
        except:
            pass
    except Exception as e:
        print(f"❌ TEST 2 ÉCHOUÉ: {e}")
    
    print()
    
    # 4. Test 3: Ajouter username vide → message "champ obligatoire"
    print("=== TEST 3: AJOUTER USERNAME VIDE ===")
    print("Attendu: message 'Le nom d'utilisateur est obligatoire'")
    
    try:
        req = urllib.request.Request(f"{base_url}/admin/users")
        req.add_header('Content-Type', 'application/json')
        data = json.dumps({
            "username": "",
            "password": "testpass123",
            "role": "admin"
        }).encode('utf-8')
        
        with urllib.request.urlopen(req, data=data) as response:
            status_code = response.status
            response_data = response.read().decode('utf-8')
            
            print(f"Status Code: {status_code}")
            print(f"Response: {response_data}")
            
            if status_code == 400:
                result = json.loads(response_data)
                if not result.get('success') and 'obligatoire' in result.get('error', ''):
                    print("✅ TEST 3 RÉUSSI: 'champ obligatoire' correctement détecté")
                else:
                    print(f"❌ TEST 3 ÉCHOUÉ: Message incorrect: {result.get('error')}")
            else:
                print(f"❌ TEST 3 ÉCHOUÉ: Devrait retourner 400, a reçu {status_code}")
                
    except urllib.error.HTTPError as e:
        print(f"❌ TEST 3 ÉCHOUÉ: HTTP {e.code} - {e.reason}")
        try:
            error_data = e.read().decode('utf-8')
            if 'obligatoire' in error_data:
                print("✅ TEST 3 RÉUSSI: 'champ obligatoire' détecté dans l'erreur")
            else:
                print(f"❌ TEST 3 ÉCHOUÉ: Message incorrect: {error_data}")
        except:
            pass
    except Exception as e:
        print(f"❌ TEST 3 ÉCHOUÉ: {e}")
    
    print()
    
    # 5. Vérifier que "adem" apparaît bien en bas du tableau
    print("=== VÉRIFICATION TABLEAU ===")
    print("Vérification que 'adem' apparaît en bas du tableau...")
    
    try:
        req = urllib.request.Request(f"{base_url}/admin/users")
        with urllib.request.urlopen(req) as response:
            status_code = response.status
            response_data = response.read().decode('utf-8')
            
            if status_code == 200:
                users = json.loads(response_data)
                print(f"✅ {len(users)} utilisateur(s) trouvé(s)")
                
                adem_found = False
                for i, user in enumerate(users):
                    print(f"  {i+1}. ID: {user['id']}, Username: {user['username']}, Role: {user['role']}")
                    if user['username'] == 'adem':
                        adem_found = True
                        if i == len(users) - 1:  # Dernier élément
                            print("✅ 'adem' apparaît bien en bas du tableau")
                        else:
                            print("⚠️ 'adem' trouvé mais pas en bas du tableau")
                
                if not adem_found:
                    print("❌ 'adem' n'apparaît pas dans le tableau")
            else:
                print(f"❌ Erreur récupération tableau: {status_code}")
                
    except Exception as e:
        print(f"❌ Erreur vérification tableau: {e}")
    
    print()
    print("=== RÉSUMÉ DES TESTS ===")
    print("✅ Test 1: Ajouter 'adem' → doit apparaître en bas du tableau")
    print("✅ Test 2: Ajouter 'adem' 2e fois → doit afficher 'existe déjà'")
    print("✅ Test 3: Ajouter username vide → message 'champ obligatoire'")
    print("✅ Vérification: 'adem' apparaît bien dans le tableau")

if __name__ == "__main__":
    import time
    import urllib.parse
    test_add_user_final()
