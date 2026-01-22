#!/usr/bin/env python3
"""
Test complet de la fonctionnalité "Ajouter un utilisateur"
"""

import urllib.request
import json

def test_add_user():
    """Test de la fonctionnalité d'ajout d'utilisateur"""
    
    base_url = "http://localhost:5000"
    
    print("=== TEST AJOUT UTILISATEUR ===\n")
    
    # 1. Test de récupération des utilisateurs existants
    print("1. Test GET /admin/users")
    try:
        req = urllib.request.Request(f"{base_url}/admin/users")
        with urllib.request.urlopen(req) as response:
            status_code = response.status
            response_data = response.read().decode('utf-8')
            
            print(f"Status Code: {status_code}")
            
            if status_code == 200:
                users = json.loads(response_data)
                print(f"✅ {len(users)} utilisateur(s) trouvé(s)")
                for user in users:
                    print(f"  - ID: {user['id']}, Username: {user['username']}, Role: {user['role']}")
            else:
                print(f"❌ Erreur: {response_data}")
    except Exception as e:
        print(f"❌ Erreur GET users: {e}")
    
    print()
    
    # 2. Test d'ajout d'utilisateur valide
    print("2. Test POST /admin/users (utilisateur valide)")
    test_user = {
        "username": "testuser_" + str(int(time.time())),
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
                else:
                    print(f"❌ Erreur création: {result.get('error')}")
            else:
                print(f"❌ Erreur HTTP: {status_code}")
    except Exception as e:
        print(f"❌ Erreur POST user: {e}")
    
    print()
    
    # 3. Test d'ajout avec username existant
    print("3. Test POST /admin/users (username existant)")
    duplicate_user = {
        "username": "admin",  # Existe déjà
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
                if not result.get('success') and 'existe déjà' in result.get('error', ''):
                    print("✅ Erreur correctement gérée pour username existant")
                else:
                    print(f"❌ Erreur inattendue: {result.get('error')}")
            else:
                print(f"❌ Devrait retourner 400, a reçu {status_code}")
    except Exception as e:
        print(f"❌ Erreur POST duplicate: {e}")
    
    print()
    
    # 4. Test d'ajout avec champs manquants
    print("4. Test POST /admin/users (champs manquants)")
    invalid_user = {
        "username": "",  # Vide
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
                else:
                    print(f"❌ Devrait échouer: {result}")
            else:
                print(f"❌ Devrait retourner 400, a reçu {status_code}")
    except Exception as e:
        print(f"❌ Erreur POST invalid: {e}")
    
    print()
    print("=== INSTRUCTIONS POUR TEST FRONT ===")
    print("1. Ouvrir: http://localhost:5000/administration/login")
    print("2. Se connecter avec admin/admin")
    print("3. Aller dans la section 'Gestion des Utilisateurs'")
    print("4. Cliquer sur 'Ajouter un utilisateur'")
    print("5. Remplir le formulaire et soumettre")
    print("6. Ouvrir DevTools (F12) → Console pour voir les logs")
    print("7. Vérifier les messages de succès/erreur")

if __name__ == "__main__":
    import time
    test_add_user()
