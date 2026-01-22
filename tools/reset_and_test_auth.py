#!/usr/bin/env python3
"""
Reset de la base et test complet de l'authentification
"""

import sqlite3
from service.AdminService import AdminService

def reset_and_test_auth():
    """Reset de la base et test complet"""
    
    print("=== RESET ET TEST AUTH ===\n")
    
    # 1. Nettoyer la base (garder seulement admin)
    try:
        conn = sqlite3.connect('mnemosyne.db')
        cursor = conn.cursor()
        
        # Supprimer tous sauf l'admin principal
        cursor.execute("DELETE FROM utilisateur WHERE id > 1")
        deleted = cursor.rowcount
        conn.commit()
        conn.close()
        
        print(f"🗑️  {deleted} utilisateur(s) supprimé(s)")
        
    except Exception as e:
        print(f"❌ Erreur nettoyage: {e}")
        return
    
    # 2. Test du DAO
    admin_service = AdminService()
    
    print("\n1. Test verifyUser admin/admin")
    try:
        user = admin_service.dao.verifyUser("admin", "admin")
        if user:
            print(f"✅ admin/admin vérifié: {user.username}, role: {user.role}")
        else:
            print("❌ admin/admin échoué")
    except Exception as e:
        print(f"❌ Erreur verifyUser admin: {e}")
    
    # 3. Créer utilisateur adem
    print("\n2. Créer utilisateur adem")
    try:
        result = admin_service.addUser("adem", "adem123", "admin")
        print(f"Résultat création adem: {result}")
    except Exception as e:
        print(f"❌ Erreur création adem: {e}")
    
    # 4. Test verifyUser adem/adem123
    print("\n3. Test verifyUser adem/adem123")
    try:
        user = admin_service.dao.verifyUser("adem", "adem123")
        if user:
            print(f"✅ adem/adem123 vérifié: {user.username}, role: {user.role}")
        else:
            print("❌ adem/adem123 échoué")
    except Exception as e:
        print(f"❌ Erreur verifyUser adem: {e}")
    
    # 5. Test verifyUser adem/mauvais
    print("\n4. Test verifyUser adem/mauvais")
    try:
        user = admin_service.dao.verifyUser("adem", "mauvais")
        if user:
            print(f"❌ adem/mauvais ne devrait pas fonctionner")
        else:
            print("✅ adem/mauvais correctement rejeté")
    except Exception as e:
        print(f"❌ Erreur verifyUser adem/mauvais: {e}")
    
    # 6. Créer utilisateur user1 rôle User
    print("\n5. Créer utilisateur user1 rôle User")
    try:
        result = admin_service.addUser("user1", "user123", "User")
        print(f"Résultat création user1: {result}")
    except Exception as e:
        print(f"❌ Erreur création user1: {e}")
    
    # 7. Test verifyUser user1/user123
    print("\n6. Test verifyUser user1/user123")
    try:
        user = admin_service.dao.verifyUser("user1", "user123")
        if user:
            print(f"✅ user1/user123 vérifié: {user.username}, role: {user.role}")
            is_admin = user.role.lower() in ['admin', 'administrateur']
            print(f"   est_admin: {is_admin}")
        else:
            print("❌ user1/user123 échoué")
    except Exception as e:
        print(f"❌ Erreur verifyUser user1: {e}")
    
    # 8. Lister tous les utilisateurs
    print("\n7. Lister tous les utilisateurs")
    try:
        users = admin_service.getAllUsers()
        print(f"Utilisateurs en base ({len(users)}):")
        for user in users:
            print(f"  - ID: {user['id']}, Username: {user['username']}, Role: {user['role']}")
    except Exception as e:
        print(f"❌ Erreur liste utilisateurs: {e}")

if __name__ == "__main__":
    reset_and_test_auth()
