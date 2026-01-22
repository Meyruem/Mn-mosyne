#!/usr/bin/env python3
"""
Test de cohérence des flows Sankey
"""

def test_coherence():
    """Test la cohérence des données Sankey"""
    
    # Données de l'API corrigée
    data = {
        "total": 318,
        "indicateurs": {
            "ABL": 2,
            "ADJ": 7,
            "ADM": 210,
            "ADSUP": 20,
            "DEF": 5,
            "DEM": 5,
            "NAR": 41,
            "PASD": 18,
            "RED": 5
        },
        "sankey": [
            {"source": "Total", "target": "Admis", "value": 210},
            {"source": "Total", "target": "Abandon", "value": 41},
            {"source": "Total", "target": "Admission supérieure", "value": 20},
            {"source": "Total", "target": "Passage partiel", "value": 18},
            {"source": "Total", "target": "Admis jury", "value": 7},
            {"source": "Total", "target": "Redoublement", "value": 5},
            {"source": "Total", "target": "Démission", "value": 5},
            {"source": "Total", "target": "Défaillant", "value": 5},
            {"source": "Total", "target": "Abandon long", "value": 2}
        ]
    }
    
    print("=== TEST COHÉRENCE FLOWS SANKEY ===\n")
    
    # Calcul de la somme des flows
    sum_flows = sum(flow['value'] for flow in data['sankey'])
    
    print(f"Total étudiants: {data['total']}")
    print(f"Somme des flows: {sum_flows}")
    print(f"Différence: {sum_flows - data['total']}")
    print()
    
    # Vérification
    if sum_flows == data['total']:
        print("✅ COHÉRENCE PARFAITE: Somme des flows = total")
        print("✅ Le diagramme Sankey s'affichera correctement")
    elif sum_flows > data['total']:
        print("❌ ERREUR: Somme des flows > total")
        print("❌ Certains étudiants sont comptés plusieurs fois")
    else:
        print("⚠️  ATTENTION: Somme des flows < total")
        print("⚠️  Certains étudiants n'ont pas de décision")
    
    print()
    print("=== DÉTAIL DES FLOWS ===")
    for flow in data['sankey']:
        print(f"{flow['target']}: {flow['value']}")
    
    print()
    print("=== RÉSUMÉ ===")
    print(f"Types de décisions: {len(data['indicateurs'])}")
    print(f"Flows Sankey: {len(data['sankey'])}")
    print(f"Total: {data['total']}")
    print(f"Somme flows: {sum_flows}")
    
    print()
    print("=== JSON FINAL COHÉRENT ===")
    import json
    print(json.dumps(data, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    test_coherence()
