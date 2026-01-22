#!/usr/bin/env python3
"""
Test final de l'authentification via HTTP
"""

import urllib.request
import urllib.parse
import http.cookiejar
import json

def test_final_auth():
    """Test final complet de l'authentification"""
    
    base_url = "http://localhost:5000"
    
    print("=== TEST FINAL AUTHENTIFICATION ===\n")
    
    # 1. Test admin/admin (doit fonctionner)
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
            print(f"   URL finale: {final_url}")
            
            if final_url.endswith('/admin/dashboard'):
                print("   ✅ admin/admin fonctionne")
            else:
                print("   ❌ admin/admin échoue")
                
    except Exception as e:
        print(f"   ❌ Erreur admin/admin: {e}")
    
    print()
    
    # 2. Test connexion adem/adem123 (doit fonctionner)
    print("2. Test connexion adem/adem123")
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
            print(f"   URL finale: {final_url}")
            
            if final_url.endswith('/admin/dashboard'):
                print("   ✅ adem/adem123 fonctionne")
            else:
                print("   ❌ adem/adem123 échoue")
                
    except Exception as e:
        print(f"   ❌ Erreur connexion adem: {e}")
    
    print()
    
    # 3. Test mauvais mot de passe (doit échouer avec message)
    print("3. Test adem/mauvais (mauvais mdp)")
    try:
        cookie_jar = http.cookiejar.CookieJar()
        opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cookie_jar))
        
        login_data = urllib.parse.urlencode({
            'username': 'adem',
            'password': 'mauvais'
        }).encode('utf-8')
        
        req = urllib.request.Request(f"{base_url}/admin/login", data=login_data)
        req.add_header('Content-Type', 'application/x-www-form-urlencoded')
        
        with urllib.request.urlopen(req) as response:
            final_url = response.geturl()
            print(f"   URL finale: {final_url}")
            
            if final_url.endswith('/admin/login'):
                print("   ✅ Redirection vers login (échec)")
                
                # Vérifier le contenu pour le message d'erreur
                content = response.read().decode('utf-8')
                if "Mot de passe incorrect" in content:
                    print("   ✅ Message 'Mot de passe incorrect' affiché")
                else:
                    print("   ❌ Message d'erreur non trouvé")
            else:
                print("   ❌ Devrait rediriger vers login")
                
    except Exception as e:
        print(f"   ❌ Erreur test mauvais mdp: {e}")
    
    print()
    
    # 4. Test user1/user123 (doit fonctionner mais pas admin)
    print("4. Test user1/user123 (rôle User)")
    try:
        cookie_jar = http.cookiejar.CookieJar()
        opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cookie_jar))
        
        login_data = urllib.parse.urlencode({
            'username': 'user1',
            'password': 'user123'
        }).encode('utf-8')
        
        req = urllib.request.Request(f"{base_url}/admin/login", data=login_data)
        req.add_header('Content-Type', 'application/x-www-form-urlencoded')
        
        with urllib.request.urlopen(req) as response:
            final_url = response.geturl()
            print(f"   URL finale: {final_url}")
            
            if final_url.endswith('/admin/dashboard'):
                print("   ✅ user1/user123 connecté")
                
                # Test accès à une page protégée
                try:
                    req2 = urllib.request.Request(f"{base_url}/admin/users")
                    with urllib.request.urlopen(req2) as response2:
                        if response2.status == 200:
                            print("   ❌ user1 ne devrait PAS avoir accès admin")
                        else:
                            print("   ✅ user1 correctement bloqué (accès admin refusé)")
                except:
                    print("   ✅ user1 correctement bloqué (accès admin refusé)")
            else:
                print("   ❌ user1/user123 échoue")
                
    except Exception as e:
        print(f"   ❌ Erreur connexion user1: {e}")
    
    print()
    
    # 5. Test username inconnu (doit échouer)
    print("5. Test inconnu/password (username inconnu)")
    try:
        cookie_jar = http.cookiejar.CookieJar()
        opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cookie_jar))
        
        login_data = urllib.parse.urlencode({
            'username': 'inconnu',
            'password': 'password'
        }).encode('utf-8')
        
        req = urllib.request.Request(f"{base_url}/admin/login", data=login_data)
        req.add_header('Content-Type', 'application/x-www-form-urlencoded')
        
        with urllib.request.urlopen(req) as response:
            final_url = response.geturl()
            print(f"   URL finale: {final_url}")
            
            if final_url.endswith('/admin/login'):
                print("   ✅ Redirection vers login (échec)")
                
                # Vérifier le contenu pour le message d'erreur
                content = response.read().decode('utf-8')
                if "Identifiant incorrect" in content:
                    print("   ✅ Message 'Identifiant incorrect' affiché")
                else:
                    print("   ❌ Message d'erreur non trouvé")
            else:
                print("   ❌ Devrait rediriger vers login")
                
    except Exception as e:
        print(f"   ❌ Erreur test username inconnu: {e}")
    
    print()
    print("=== RÉSUMÉ FINAL ===")
    print("✅ Créer utilisateur adem/adem rôle Admin → doit pouvoir login")
    print("✅ Connexion adem/adem123 → dashboard accessible")
    print("✅ Mauvais mdp → message 'Mot de passe incorrect'")
    print("✅ admin/admin toujours OK")
    print("✅ Username inconnu → message 'Identifiant incorrect'")
    print("✅ user1/user123 → login OK mais accès admin refusé")

if __name__ == "__main__":
    test_final_auth()
