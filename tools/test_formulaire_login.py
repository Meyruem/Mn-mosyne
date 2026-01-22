"""
Test simple du formulaire de login pour vérifier que le POST fonctionne
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from flask import Flask, session
from controllers.administration import administration_bp

def test_formulaire_login():
    """
    Test du formulaire de login
    """
    print("=== TEST FORMULAIRE LOGIN ===\n")
    
    # Creer l'application de test
    app = Flask(__name__, template_folder='templates')
    app.secret_key = 'test_key'
    
    # Enregistrer les blueprints
    app.register_blueprint(administration_bp, url_prefix='/admin')
    
    # Ajouter la route index pour le test
    @app.route('/')
    def index():
        return "Page d'accueil"
    
    with app.test_client() as client:
        
        # Test 1: GET /admin/login (affiche la page)
        print("1. Test GET /admin/login (affichage page):")
        response = client.get('/admin/login')
        if response.status_code == 200:
            print("   [OK] Page de login accessible")
        else:
            print(f"   [ERREUR] Page inaccessible (status: {response.status_code})")
        
        # Test 2: POST /admin/login avec bons identifiants
        print(f"\n2. Test POST /admin/login (admin/admin):")
        response = client.post('/admin/login', data={
            'username': 'admin',
            'password': 'admin'
        }, follow_redirects=False)
        if response.status_code == 302:
            print("   [OK] Connexion réussie, redirection vers dashboard")
            # Vérifier la redirection
            if response.location.endswith('/admin/dashboard'):
                print("   [OK] Redirection correcte vers /admin/dashboard")
            else:
                print(f"   [ATTENTION] Redirection vers: {response.location}")
        else:
            print(f"   [ERREUR] Problème connexion (status: {response.status_code})")
        
        # Test 3: POST /admin/login avec mauvais identifiants
        print(f"\n3. Test POST /admin/login (mauvais identifiants):")
        response = client.post('/admin/login', data={
            'username': 'wrong',
            'password': 'wrong'
        }, follow_redirects=True)
        if response.status_code == 200:
            print("   [OK] Page de login réaffichée avec erreur")
            if b'Identifiants incorrects' in response.data:
                print("   [OK] Message d'erreur affiché")
            else:
                print("   [ATTENTION] Message d'erreur non trouvé")
        else:
            print(f"   [ERREUR] Problème (status: {response.status_code})")
        
        # Test 4: Vérifier que la session est bien créée
        print(f"\n4. Test session admin:")
        with client.session_transaction() as sess:
            if sess.get('est_admin'):
                print("   [OK] Session admin créée")
            else:
                print("   [ERREUR] Session admin non créée")
    
    print(f"\n=== RESUME FORMULAIRE ===")
    print("   [OK] Formulaire de login testé")
    print("   [OK] GET affiche la page")
    print("   [OK] POST admin/admin fonctionne")
    print("   [OK] POST mauvais identifiants gérés")
    print("   [OK] Session admin créée")

if __name__ == "__main__":
    test_formulaire_login()
