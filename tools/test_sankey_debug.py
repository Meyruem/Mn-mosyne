#!/usr/bin/env python3
"""
Test pour vérifier le debug du Sankey avec les logs console
"""

import urllib.request
import json

def test_sankey_debug():
    """Test du Sankey avec debug complet"""
    
    base_url = "http://localhost:5000"
    
    print("=== TEST SANKEY DEBUG ===\n")
    
    # Test de l'API
    test_url = f"{base_url}/consultation/api/sankey?year=2023/2024&department=INFO"
    
    print(f"URL API: {test_url}")
    print()
    
    try:
        req = urllib.request.Request(test_url)
        with urllib.request.urlopen(req) as response:
            status_code = response.status
            response_data = response.read().decode('utf-8')
            
            print(f"Status Code: {status_code}")
            
            if status_code == 200:
                json_data = json.loads(response_data)
                
                print("=== VÉRIFICATION DES DONNÉES ===")
                print(f"Total: {json_data.get('total', 0)}")
                print(f"Indicateurs: {len(json_data.get('indicateurs', {}))}")
                print(f"Flows: {len(json_data.get('sankey', []))}")
                print()
                
                # Vérification de la structure attendue par le JS
                print("=== VÉRIFICATION STRUCTURE JS ===")
                flows = json_data.get('sankey', [])
                
                for i, flow in enumerate(flows[:3]):  # 3 premiers flows
                    print(f"Flow {i+1}:")
                    print(f"  source: '{flow.get('source', 'N/A')}'")
                    print(f"  target: '{flow.get('target', 'N/A')}'")
                    print(f"  value: {flow.get('value', 0)}")
                    print()
                
                # Simulation de prepareSankeyData()
                print("=== SIMULATION prepareSankeyData() ===")
                nodes = []
                links = []
                nodeMap = {}
                
                # Nœud Total
                totalNode = {'name': 'Total', 'value': json_data.get('total', 0)}
                nodes.append(totalNode)
                nodeMap['Total'] = 0
                
                # Traitement des flows
                for flow in flows:
                    targetName = flow.get('target') or flow.get('to')
                    sourceName = flow.get('source') or 'Total'
                    
                    if not nodeMap.get(targetName):
                        targetNode = {'name': targetName, 'value': flow.get('value', 0)}
                        nodes.append(targetNode)
                        nodeMap[targetName] = len(nodes) - 1
                    
                    if not nodeMap.get(sourceName):
                        sourceNode = {'name': sourceName, 'value': 0}
                        nodes.append(sourceNode)
                        nodeMap[sourceName] = len(nodes) - 1
                    
                    links.append({
                        'source': nodeMap[sourceName],
                        'target': nodeMap[targetName],
                        'value': flow.get('value', 0),
                        'decision': get_decision_from_target(targetName)
                    })
                
                print(f"Nodes générés: {len(nodes)}")
                print(f"Links générés: {len(links)}")
                print()
                
                # Affichage des nodes et links pour debug
                print("=== NODES POUR DEBUG ===")
                for i, node in enumerate(nodes):
                    print(f"  {i}: {node}")
                print()
                
                print("=== LINKS POUR DEBUG ===")
                for i, link in enumerate(links):
                    print(f"  {i}: {link}")
                print()
                
                print("=== INSTRUCTIONS POUR NAVIGATEUR ===")
                print("1. Ouvrir http://localhost:5000/sankey")
                print("2. Ouvrir DevTools (F12)")
                print("3. Aller dans l'onglet Console")
                print("4. Chercher les logs:")
                print("   - '=== LOAD SANKEY DATA ==='")
                print("   - '=== RÉPONSE JSON REÇUE ==='")
                print("   - '=== CREATE SANKEY DIAGRAM ==='")
                print("   - '=== DONNÉES PRÉPARÉES ==='")
                print("5. Vérifier Network tab pour l'URL /consultation/api/sankey")
                print("6. Vérifier le DOM pour #sankey-svg-main")
                print("7. Chercher <path class=\"link\"> et <g class=\"node\">")
                
            else:
                print(f"❌ Erreur HTTP: {status_code}")
                print(f"Response: {response_data}")
            
    except Exception as e:
        print(f"❌ Erreur: {e}")

def get_decision_from_target(targetName):
    """Mapper les noms de cibles vers les codes de décision"""
    mapping = {
        'Admis': 'ADM',
        'Ajourné': 'AJ', 
        'Complémentaire': 'CMP',
        'Défaillant': 'DEF',
        'Redoublement': 'RED',
        'Non admis réorienté': 'NAR',
        'Passage partiel': 'PASD',
        'REDOUBLANT': 'RED',
        'REORIENTATION': 'NAR',
        'AJOURNE_SPECIAL': 'AJ',
        'Abandon': 'NAR',
        'Admission supérieure': 'ADSUP',
        'Admis jury': 'ADJ',
        'Démission': 'DEM',
        'Abandon long': 'ABL'
    }
    return mapping.get(targetName, 'UNKNOWN')

if __name__ == "__main__":
    test_sankey_debug()
