#!/usr/bin/env python3
"""
Test final du Sankey avec les paramètres corrects
"""

import urllib.request
import json

def test_sankey_final():
    """Test final du Sankey avec paramètres"""
    
    base_url = "http://localhost:5000"
    
    print("=== TEST SANKEY FINAL ===\n")
    
    # Test 1: Page Sankey sans paramètres (doit afficher le message d'erreur)
    print("1. Test page Sankey sans paramètres:")
    try:
        req = urllib.request.Request(f"{base_url}/sankey")
        with urllib.request.urlopen(req) as response:
            content = response.read().decode('utf-8')
            if "Veuillez choisir une année et une formation" in content:
                print("✅ Message de paramètres manquants affiché")
            else:
                print("❌ Message de paramètres manquants non trouvé")
    except Exception as e:
        print(f"❌ Erreur: {e}")
    
    print()
    
    # Test 2: Page Sankey avec paramètres (doit fonctionner)
    print("2. Test page Sankey avec paramètres:")
    test_url = f"{base_url}/sankey?year=2023/2024&department=INFO"
    print(f"URL: {test_url}")
    
    try:
        req = urllib.request.Request(test_url)
        with urllib.request.urlopen(req) as response:
            content = response.read().decode('utf-8')
            if "Diagramme Sankey" in content and "2023/2024" in content and "INFO" in content:
                print("✅ Page Sankey avec paramètres fonctionne")
            else:
                print("❌ Page Sankey avec paramètres ne fonctionne pas")
    except Exception as e:
        print(f"❌ Erreur: {e}")
    
    print()
    
    # Test 3: API avec paramètres (doit renvoyer des données)
    print("3. Test API avec paramètres:")
    api_url = f"{base_url}/consultation/api/sankey?year=2023/2024&department=INFO"
    print(f"URL: {api_url}")
    
    try:
        req = urllib.request.Request(api_url)
        with urllib.request.urlopen(req) as response:
            status_code = response.status
            response_data = response.read().decode('utf-8')
            
            if status_code == 200:
                json_data = json.loads(response_data)
                total = json_data.get('total', 0)
                flows = len(json_data.get('sankey', []))
                
                print(f"✅ API fonctionne - Total: {total}, Flows: {flows}")
                
                if total > 0 and flows > 0:
                    print("✅ Données cohérentes pour le diagramme")
                else:
                    print("❌ Données incohérentes")
            else:
                print(f"❌ Erreur HTTP: {status_code}")
    except Exception as e:
        print(f"❌ Erreur: {e}")
    
    print()
    
    # Test 4: Vérification de la page cohorts
    print("4. Test page cohorts:")
    try:
        req = urllib.request.Request(f"{base_url}/cohorts?year=2023/2024&department=INFO")
        with urllib.request.urlopen(req) as response:
            content = response.read().decode('utf-8')
            if "/sankey?year=2023/2024&department=INFO" in content:
                print("✅ Lien vers Sankey avec paramètres trouvé")
            else:
                print("❌ Lien vers Sankey avec paramètres non trouvé")
    except Exception as e:
        print(f"❌ Erreur: {e}")
    
    print()
    print("=== EXEMPLES D'URLS QUI MARCHENT ===")
    print("1. Page de sélection:")
    print("   http://localhost:5000/cohorts")
    print()
    print("2. Page Sankey avec paramètres:")
    print("   http://localhost:5000/sankey?year=2023/2024&department=INFO")
    print("   http://localhost:5000/sankey?year=2022/2023&department=GEA")
    print()
    print("3. API directe:")
    print("   http://localhost:5000/consultation/api/sankey?year=2023/2024&department=INFO")

if __name__ == "__main__":
    test_sankey_final()
