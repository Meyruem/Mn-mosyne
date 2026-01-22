#!/usr/bin/env python3
"""
Test script pour l'API Sankey (sans requests)
"""

import urllib.request
import urllib.parse
import json

def test_api_sankey():
    """Test de l'API Sankey avec différentes requêtes"""
    
    base_url = "http://localhost:5000"
    
    print("=== TEST API SANKEY ===\n")
    
    # Test 1: Requête valide
    print("1. Test avec paramètres valides:")
    try:
        url = f"{base_url}/api/sankey?year=2023&department=INFO"
        with urllib.request.urlopen(url) as response:
            data = json.loads(response.read().decode())
            print(f"   Status: {response.status}")
            print(f"   Total étudiants: {data.get('total', 0)}")
            print(f"   Types de décisions: {len(data.get('indicateurs', {}))}")
            print(f"   Flows Sankey: {len(data.get('sankey', []))}")
            
            if data.get('indicateurs'):
                print("   Détail des décisions:")
                for code, count in data['indicateurs'].items():
                    print(f"     {code}: {count}")
    except Exception as e:
        print(f"   Erreur de connexion: {e}")
        print("   Assurez-vous que l'application Flask est lancée: python app.py")
    
    print()
    
    # Test 2: Requête avec paramètres manquants
    print("2. Test avec paramètres manquants:")
    try:
        url = f"{base_url}/api/sankey?year=2023"
        with urllib.request.urlopen(url) as response:
            data = json.loads(response.read().decode())
            print(f"   Status: {response.status}")
            print(f"   Total: {data.get('total', 0)}")
            print(f"   Indicateurs: {len(data.get('indicateurs', {}))}")
            print(f"   Sankey: {len(data.get('sankey', []))}")
    except Exception as e:
        print(f"   Erreur de connexion: {e}")
    
    print()
    
    # Test 3: Requête avec année différente
    print("3. Test avec année différente:")
    try:
        url = f"{base_url}/api/sankey?year=2022&department=INFO"
        with urllib.request.urlopen(url) as response:
            data = json.loads(response.read().decode())
            print(f"   Status: {response.status}")
            print(f"   Total étudiants: {data.get('total', 0)}")
            print(f"   Types de décisions: {len(data.get('indicateurs', {}))}")
    except Exception as e:
        print(f"   Erreur de connexion: {e}")
    
    print()
    
    # Test 4: Requête avec département différent
    print("4. Test avec département différent:")
    try:
        url = f"{base_url}/api/sankey?year=2023&department=GEA"
        with urllib.request.urlopen(url) as response:
            data = json.loads(response.read().decode())
            print(f"   Status: {response.status}")
            print(f"   Total étudiants: {data.get('total', 0)}")
            print(f"   Types de décisions: {len(data.get('indicateurs', {}))}")
    except Exception as e:
        print(f"   Erreur de connexion: {e}")

if __name__ == "__main__":
    print("Lancement du test API Sankey...")
    print("Assurez-vous que l'application Flask est lancée: python app.py\n")
    test_api_sankey()
