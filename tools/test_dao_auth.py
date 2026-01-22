#!/usr/bin/env python3
"""
Test direct du DAO pour l'authentification
"""

from service.AdminService import AdminService

def test_dao_auth():
    """Test direct du DAO"""
    
    print("=== TEST DAO AUTH ===\n")
    
    admin_service = AdminService()
    
    # 1. Test verifyUser admin/admin
    print("1. Test verifyUser admin/admin")
    try:
        user = admin_service.dao.verifyUser("admin", "admin")
        if user:
            print(f"✅ admin/admin vérifié: {user.username}, role: {user.role}")
        else:
            print("❌ admin/admin échoué")
    except Exception as e:
        print(f"❌ Erreur verifyUser admin: {e}")
    
    print()
    
    # 2. Créer utilisateur adem
    print("2. Créer utilisateur adem")
    try:
        result = admin_service.addUser("adem", "adem123", "admin")
        print(f"Résultat création adem: {result}")
    except Exception as e:
        print(f"❌ Erreur création adem: {e}")
    
    print()
    
    # 3. Test verifyUser adem/adem123
    print("3. Test verifyUser adem/adem123")
    try:
        user = admin_service.dao.verifyUser("adem", "adem123")
        if user:
            print(f"✅ adem/adem123 vérifié: {user.username}, role: {user.role}")
        else:
            print("❌ adem/adem123 échoué")
    except Exception as e:
        print(f"❌ Erreur verifyUser adem: {e}")
    
    print()
    
    # 4. Test verifyUser adem/mauvais
    print("4. Test verifyUser adem/mauvais")
    try:
        user = admin_service.dao.verifyUser("adem", "mauvais")
        if user:
            print(f"❌ adem/mauvais ne devrait pas fonctionner: {user.username}")
        else:
            print("✅ adem/mauvais correctement rejeté")
    except Exception as e:
        print(f"❌ Erreur verifyUser adem/mauvais: {e}")
    
    print()
    
    # 5. Lister tous les utilisateurs
    print("5. Lister tous les utilisateurs")
    try:
        users = admin_service.getAllUsers()
        print(f"Utilisateurs en base ({len(users)}):")
        for user in users:
            print(f"  - ID: {user['id']}, Username: {user['username']}, Role: {user['role']}")
    except Exception as e:
        print(f"❌ Erreur liste utilisateurs: {e}")

if __name__ == "__main__":
    test_dao_auth()
