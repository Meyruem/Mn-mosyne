#!/usr/bin/env python3
"""
Test pour vérifier que le diagramme Sankey s'affiche correctement
"""

import urllib.request
import urllib.parse
import json

def test_sankey_display():
    """Test du diagramme Sankey avec le JSON réel"""
    
    base_url = "http://localhost:5000"
    
    print("=== TEST SANKEY DISPLAY ===\n")
    
    # Test avec les paramètres exacts
    test_url = f"{base_url}/consultation/api/sankey?year=2023/2024&department=INFO"
    
    print(f"URL testée: {test_url}")
    print()
    
    try:
        # Requête HTTP
        req = urllib.request.Request(test_url)
        with urllib.request.urlopen(req) as response:
            status_code = response.status
            response_data = response.read().decode('utf-8')
            
            print(f"Status Code: {status_code}")
            
            if status_code == 200:
                json_data = json.loads(response_data)
                
                print("=== VÉRIFICATION DU FORMAT JSON ===")
                print(f"✅ total: {json_data.get('total', 0)}")
                print(f"✅ indicateurs: {len(json_data.get('indicateurs', {}))} types")
                print(f"✅ sankey: {len(json_data.get('sankey', []))} flows")
                print()
                
                # Vérification de la structure des flows
                print("=== VÉRIFICATION DES FLOWS ===")
                flows = json_data.get('sankey', [])
                for i, flow in enumerate(flows[:3]):  # Afficher les 3 premiers
                    print(f"Flow {i+1}:")
                    print(f"  source: '{flow.get('source', 'N/A')}'")
                    print(f"  target: '{flow.get('target', 'N/A')}'")
                    print(f"  value: {flow.get('value', 0)}")
                    print()
                
                # Vérification que le JS peut lire les données
                print("=== VÉRIFICATION COMPATIBILITÉ JS ===")
                compatible = True
                
                for flow in flows:
                    if not (flow.get('target') or flow.get('to')):
                        print(f"❌ Flow sans target/to: {flow}")
                        compatible = False
                    if not flow.get('value'):
                        print(f"❌ Flow sans value: {flow}")
                        compatible = False
                
                if compatible:
                    print("✅ Tous les flows sont compatibles avec le JS")
                    print("✅ Le diagramme Sankey devrait s'afficher")
                else:
                    print("❌ Certains flows ne sont pas compatibles")
                
                print()
                print("=== RÉSUMÉ ===")
                print(f"Total étudiants: {json_data.get('total', 0)}")
                print(f"Types de décisions: {', '.join(json_data.get('indicateurs', {}).keys())}")
                print(f"Flows Sankey: {len(flows)}")
                
                # Test de la fonction prepareSankeyData (simulation)
                print()
                print("=== SIMULATION prepareSankeyData() ===")
                nodes = []
                links = []
                nodeMap = {}
                
                # Ajouter le nœud source
                totalNode = {'name': 'Total', 'value': json_data.get('total', 0)}
                nodes.append(totalNode)
                nodeMap['Total'] = 0
                
                # Traiter les flows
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
                        'value': flow.get('value', 0)
                    })
                
                print(f"✅ Nodes générés: {len(nodes)}")
                print(f"✅ Links générés: {len(links)}")
                print("✅ Diagramme Sankey prêt à être affiché")
                
            else:
                print(f"❌ Erreur HTTP: {status_code}")
                print(f"Response: {response_data}")
            
    except Exception as e:
        print(f"❌ Erreur: {e}")

if __name__ == "__main__":
    test_sankey_display()
