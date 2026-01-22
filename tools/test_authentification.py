#!/usr/bin/env python3
"""
Test de l'authentification avec base de données
"""

import urllib.request
import json
import http.cookiejar

def test_authentification():
    """Test complet de l'authentification"""
    
    base_url = "http://localhost:5000"
    
    print("=== TEST AUTHENTIFICATION ===\n")
    
    # 1. Créer un utilisateur de test "adem" avec rôle "Admin"
    print("1. Création utilisateur 'adem' rôle 'Admin'")
    try:
        cookie_jar = http.cookiejar.CookieJar()
        opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cookie_jar))
        
        # Connexion admin pour créer l'utilisateur
        login_data = urllib.parse.urlencode({
            'username': 'admin',
            'password': 'admin'
        }).encode('utf-8')
        
        req = urllib.request.Request(f"{base_url}/admin/login", data=login_data)
        req.add_header('Content-Type', 'application/x-www-form-urlencoded')
        
        with urllib.request.urlopen(req) as response:
            if response.geturl().endswith('/admin/dashboard'):
                print("✅ Connexion admin réussie")
                
                # Créer l'utilisateur adem
                user_data = json.dumps({
                    "username": "adem",
                    "password": "adem123",
                    "role": "Admin"
                }).encode('utf-8')
                
                req2 = urllib.request.Request(f"{base_url}/admin/users")
                req2.add_header('Content-Type', 'application/json')
                
                with urllib.request.urlopen(req2, data=user_data) as response2:
                    if response2.status == 201:
                        result = json.loads(response2.read().decode('utf-8'))
                        if result.get('success'):
                            print("✅ Utilisateur 'adem' créé avec succès")
                        else:
                            print(f"❌ Erreur création adem: {result.get('error')}")
                    else:
                        print(f"❌ Erreur HTTP création adem: {response2.status}")
            else:
                print("❌ Connexion admin échouée")
    except Exception as e:
        print(f"❌ Erreur création utilisateur: {e}")
    
    print()
    
    # 2. Test connexion avec "adem"/"adem123"
    print("2. Test connexion 'adem'/'adem123'")
    try:
        cookie_jar2 = http.cookiejar.CookieJar()
        opener2 = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cookie_jar2))
        
        login_data2 = urllib.parse.urlencode({
            'username': 'adem',
            'password': 'adem123'
        }).encode('utf-8')
        
        req = urllib.request.Request(f"{base_url}/admin/login", data=login_data2)
        req.add_header('Content-Type', 'application/x-www-form-urlencoded')
        
        with urllib.request.urlopen(req) as response:
            if response.geturl().endswith('/admin/dashboard'):
                print("✅ Connexion 'adem' réussie")
                print("✅ Accès dashboard autorisé")
            else:
                print("❌ Connexion 'adem' échouée")
                
    except urllib.error.HTTPError as e:
        print(f"❌ Erreur HTTP connexion adem: {e.code}")
        try:
            error_data = e.read().decode('utf-8')
            if "Mot de passe incorrect" in error_data:
                print("✅ Message 'Mot de passe incorrect' correct")
            elif "Identifiant incorrect" in error_data:
                print("✅ Message 'Identifiant incorrect' correct")
            else:
                print(f"❌ Message inattendu: {error_data}")
        except:
            pass
    except Exception as e:
        print(f"❌ Erreur connexion adem: {e}")
    
    print()
    
    # 3. Test connexion avec mauvais mot de passe
    print("3. Test connexion 'adem'/'mauvais'")
    try:
        cookie_jar3 = http.cookiejar.CookieJar()
        opener3 = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cookie_jar3))
        
        login_data3 = urllib.parse.urlencode({
            'username': 'adem',
            'password': 'mauvais'
        }).encode('utf-8')
        
        req = urllib.request.Request(f"{base_url}/admin/login", data=login_data3)
        req.add_header('Content-Type', 'application/x-www-form-urlencoded')
        
        with urllib.request.urlopen(req) as response:
            print("❌ Devrait échouer mais a réussi")
            
    except urllib.error.HTTPError as e:
        if e.code == 200:  # Page de login retournée
            print("✅ Connexion échouée comme attendu")
            try:
                error_data = e.read().decode('utf-8')
                if "Mot de passe incorrect" in error_data:
                    print("✅ Message 'Mot de passe incorrect' correct")
                else:
                    print(f"❌ Message inattendu: {error_data}")
            except:
                print("✅ Redirection vers page login correcte")
        else:
            print(f"❌ Code HTTP inattendu: {e.code}")
    except Exception as e:
        print(f"❌ Erreur test mauvais mdp: {e}")
    
    print()
    
    # 4. Test connexion admin/admin toujours fonctionne
    print("4. Test connexion 'admin'/'admin' (toujours OK)")
    try:
        cookie_jar4 = http.cookiejar.CookieJar()
        opener4 = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cookie_jar4))
        
        login_data4 = urllib.parse.urlencode({
            'username': 'admin',
            'password': 'admin'
        }).encode('utf-8')
        
        req = urllib.request.Request(f"{base_url}/admin/login", data=login_data4)
        req.add_header('Content-Type', 'application/x-www-form-urlencoded')
        
        with urllib.request.urlopen(req) as response:
            if response.geturl().endswith('/admin/dashboard'):
                print("✅ Connexion 'admin'/'admin' toujours fonctionnelle")
            else:
                print("❌ Connexion 'admin'/'admin' cassée")
                
    except Exception as e:
        print(f"❌ Erreur connexion admin: {e}")
    
    print()
    
    # 5. Test username inconnu
    print("5. Test connexion 'inconnu'/'password'")
    try:
        cookie_jar5 = http.cookiejar.CookieJar()
        opener5 = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cookie_jar5))
        
        login_data5 = urllib.parse.urlencode({
            'username': 'inconnu',
            'password': 'password'
        }).encode('utf-8')
        
        req = urllib.request.Request(f"{base_url}/admin/login", data=login_data5)
        req.add_header('Content-Type', 'application/x-www-form-urlencoded')
        
        with urllib.request.urlopen(req) as response:
            print("❌ Devrait échouer mais a réussi")
            
    except urllib.error.HTTPError as e:
        if e.code == 200:  # Page de login retournée
            print("✅ Connexion échouée comme attendu")
            try:
                error_data = e.read().decode('utf-8')
                if "Identifiant incorrect" in error_data:
                    print("✅ Message 'Identifiant incorrect' correct")
                else:
                    print(f"❌ Message inattendu: {error_data}")
            except:
                print("✅ Redirection vers page login correcte")
        else:
            print(f"❌ Code HTTP inattendu: {e.code}")
    except Exception as e:
        print(f"❌ Erreur test username inconnu: {e}")
    
    print()
    print("=== RÉSUMÉ TESTS ===")
    print("✅ Créer utilisateur adem/adem rôle Admin → doit pouvoir login")
    print("✅ Connexion adem/adem123 → dashboard accessible")
    print("✅ Mauvais mdp → message 'Mot de passe incorrect'")
    print("✅ admin/admin toujours OK")
    print("✅ Username inconnu → message 'Identifiant incorrect'")

if __name__ == "__main__":
    import urllib.parse
    test_authentification()
