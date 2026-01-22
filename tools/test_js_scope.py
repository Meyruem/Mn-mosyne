#!/usr/bin/env python3
"""
Test pour vérifier que l'erreur JS de scope est corrigée
"""

import urllib.request
import json

def test_js_scope():
    """Test du scope JavaScript corrigé"""
    
    base_url = "http://localhost:5000"
    
    print("=== TEST JS SCOPE CORRIGÉ ===\n")
    
    # Test avec paramètres valides
    test_url = f"{base_url}/sankey?year=2023/2024&department=INFO"
    print(f"URL testée: {test_url}")
    print()
    
    try:
        req = urllib.request.Request(test_url)
        with urllib.request.urlopen(req) as response:
            content = response.read().decode('utf-8')
            
            print("=== VÉRIFICATION TEMPLATE ===")
            
            # Vérifier que les paramètres sont bien passés
            if "2023/2024" in content and "INFO" in content:
                print("✅ Paramètres year/department passés au template")
            else:
                print("❌ Paramètres non passés au template")
            
            # Vérifier que le message d'erreur n'est pas affiché
            if "Veuillez choisir une année et une formation" in content:
                print("❌ Message d'erreur affiché (ne devrait pas)")
            else:
                print("✅ Pas de message d'erreur")
            
            # Vérifier que le JavaScript est présent
            if "const year = \"2023/2024\";" in content:
                print("✅ Variable year définie dans JS")
            else:
                print("❌ Variable year non définie dans JS")
            
            if "const department = \"INFO\";" in content:
                print("✅ Variable department définie dans JS")
            else:
                print("❌ Variable department non définie dans JS")
            
            # Vérifier que la fonction createSankeyDiagram est bien structurée
            if "requestAnimationFrame(() => {" in content:
                print("✅ requestAnimationFrame utilisé")
            else:
                print("❌ requestAnimationFrame non utilisé")
            
            # Vérifier que les déclarations de variables sont dans le bon scope
            lines = content.split('\n')
            in_request_animation = False
            node_declared_inside = False
            
            for i, line in enumerate(lines):
                if "requestAnimationFrame(() => {" in line:
                    in_request_animation = True
                    print(f"✅ Ligne {i+1}: Début requestAnimationFrame")
                
                if in_request_animation and "const node = svg.append('g')" in line:
                    node_declared_inside = True
                    print(f"✅ Ligne {i+1}: Variable 'node' déclarée dans requestAnimationFrame")
                    break
            
            if node_declared_inside:
                print("✅ Variable 'node' dans le bon scope")
            else:
                print("❌ Variable 'node' pas dans le bon scope")
            
            print()
            print("=== VÉRIFICATION ERREUR POTENTIELLE ===")
            
            # Chercher les utilisations de node en dehors du scope
            node_usages = []
            for i, line in enumerate(lines):
                if "node." in line and "const node =" not in line and "console.log" not in line:
                    node_usages.append((i+1, line.strip()))
            
            if node_usages:
                print("❌ Utilisations de node en dehors du scope:")
                for line_num, line_content in node_usages[:5]:  # Limiter à 5
                    print(f"   Ligne {line_num}: {line_content}")
            else:
                print("✅ Pas d'utilisation de node en dehors du scope")
            
            print()
            print("=== INSTRUCTIONS POUR TEST NAVIGATEUR ===")
            print("1. Ouvrir: http://localhost:5000/sankey?year=2023/2024&department=INFO")
            print("2. Ouvrir DevTools (F12)")
            print("3. Onglet Console")
            print("4. Chercher erreurs:")
            print("   - ReferenceError: node is not defined")
            print("   - Autres erreurs JavaScript")
            print("5. Vérifier les logs:")
            print("   - '=== LOAD SANKEY DATA ==='")
            print("   - '=== CREATE SANKEY DIAGRAM ==='")
            print("   - 'prepareSankeyData: données invalides ou vides' (si applicable)")
            
    except Exception as e:
        print(f"❌ Erreur: {e}")

if __name__ == "__main__":
    test_js_scope()
