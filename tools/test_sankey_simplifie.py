#!/usr/bin/env python3
"""
Test du Sankey simplifié pour BUT 2
"""

import urllib.request
import json

def test_sankey_simplifie():
    """Test du Sankey simplifié"""
    
    base_url = "http://localhost:5000"
    
    print("=== TEST SANKEY SIMPLIFIÉ (BUT 2) ===\n")
    
    # Test avec paramètres valides
    test_url = f"{base_url}/sankey?year=2023/2024&department=INFO"
    print(f"URL testée: {test_url}")
    print()
    
    try:
        req = urllib.request.Request(test_url)
        with urllib.request.urlopen(req) as response:
            content = response.read().decode('utf-8')
            
            print("=== VÉRIFICATION SIMPLIFICATION ===")
            
            # Vérifier que le template contient les bonnes classes
            if "Configuration du diagramme simplifié" in content:
                print("✅ Configuration simplifiée présente")
            else:
                print("❌ Configuration simplifiée non trouvée")
            
            # Vérifier que les nœuds sont simples
            if "nodeWidth(30)" in content:
                print("✅ Largeur des nœuds simplifiée")
            else:
                print("❌ Largeur des nœuds non simplifiée")
            
            if "nodePadding(25)" in content:
                print("✅ Espacement des nœuds simplifié")
            else:
                print("❌ Espacement des nœuds non simplifié")
            
            # Vérifier le texte simple
            if "nom + valeur" in content:
                print("✅ Texte simple (nom + valeur)")
            else:
                print("❌ Texte simple non trouvé")
            
            # Vérifier les rectangles pour les nœuds
            if "append('rect')" in content:
                print("✅ Rectangles pour les nœuds")
            else:
                print("❌ Rectangles non trouvés")
            
            # Vérifier le flux unique
            if "Total → Décisions" in content or "Total → Décision" in content:
                print("✅ Flux unique Total → Décisions")
            else:
                print("⚠️  Flux unique non explicité dans les commentaires")
            
            # Vérifier la légende simple
            if "Décisions" in content and "text-center" in content:
                print("✅ Légende simple")
            else:
                print("❌ Légende simple non trouvée")
            
            print()
            print("=== VÉRIFICATION API ===")
            
            # Tester l'API
            api_url = f"{base_url}/consultation/api/sankey?year=2023/2024&department=INFO"
            req_api = urllib.request.Request(api_url)
            with urllib.request.urlopen(req_api) as api_response:
                api_data = json.loads(api_response.read().decode('utf-8'))
                
                print(f"Total étudiants: {api_data.get('total', 0)}")
                print(f"Nombre de décisions: {len(api_data.get('sankey', []))}")
                
                # Vérifier que tous les flux partent de Total
                flows = api_data.get('sankey', [])
                total_flows = 0
                other_flows = 0
                
                for flow in flows:
                    if flow.get('source') == 'Total' or not flow.get('source'):
                        total_flows += 1
                    else:
                        other_flows += 1
                
                print(f"Flux depuis Total: {total_flows}")
                print(f"Autres flux: {other_flows}")
                
                if other_flows == 0:
                    print("✅ Tous les flux partent de Total")
                else:
                    print("❌ Certains flux ne partent pas de Total")
            
            print()
            print("=== STRUCTURE ATTENDUE ===")
            print("1. Nœud gauche: Total (couleur foncée)")
            print("2. Nœuds droite: Décisions (couleurs variées)")
            print("3. Liens: Total → Chaque décision")
            print("4. Texte: 'Nom: Valeur' pour chaque nœud")
            print("5. Légende: Liste des décisions avec couleurs")
            print()
            print("=== PÉDAGOGIE BUT 2 ===")
            print("- Facile à expliquer: 'Total étudiants → Leurs décisions'")
            print("- Visuel clair: 1 source → N cibles")
            print("- Couleurs: 1 couleur = 1 décision")
            print("- Pas de complexité: pas de BUT1/BUT2/BUT3")
            print()
            print("=== URL DE TEST ===")
            print("http://localhost:5000/sankey?year=2023/2024&department=INFO")
            
    except Exception as e:
        print(f"❌ Erreur: {e}")

if __name__ == "__main__":
    test_sankey_simplifie()
