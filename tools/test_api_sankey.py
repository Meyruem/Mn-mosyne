#!/usr/bin/env python3
"""
Test script pour l'API Sankey
"""

import requests
import json

def test_api_sankey():
    """Test de l'API Sankey avec différentes requêtes"""
    
    base_url = "http://localhost:5000"
    
    print("=== TEST API SANKEY ===\n")
    
    # Test 1: Requête valide
    print("1. Test avec paramètres valides:")
    try:
        response = requests.get(f"{base_url}/api/sankey?year=2023&department=INFO")
        if response.status_code == 200:
            data = response.json()
            print(f"   Status: {response.status_code}")
            print(f"   Total étudiants: {data.get('total', 0)}")
            print(f"   Types de décisions: {len(data.get('indicateurs', {}))}")
            print(f"   Flows Sankey: {len(data.get('sankey', []))}")
            
            if data.get('indicateurs'):
                print("   Détail des décisions:")
                for code, count in data['indicateurs'].items():
                    print(f"     {code}: {count}")
        else:
            print(f"   Erreur: {response.status_code}")
            print(f"   Response: {response.text}")
    except Exception as e:
        print(f"   Erreur de connexion: {e}")
    
    print()
    
    # Test 2: Requête avec paramètres manquants
    print("2. Test avec paramètres manquants:")
    try:
        response = requests.get(f"{base_url}/api/sankey?year=2023")
        if response.status_code == 200:
            data = response.json()
            print(f"   Status: {response.status_code}")
            print(f"   Total: {data.get('total', 0)}")
            print(f"   Indicateurs: {len(data.get('indicateurs', {}))}")
            print(f"   Sankey: {len(data.get('sankey', []))}")
        else:
            print(f"   Erreur: {response.status_code}")
    except Exception as e:
        print(f"   Erreur de connexion: {e}")
    
    print()
    
    # Test 3: Requête avec année différente
    print("3. Test avec année différente:")
    try:
        response = requests.get(f"{base_url}/api/sankey?year=2022&department=INFO")
        if response.status_code == 200:
            data = response.json()
            print(f"   Status: {response.status_code}")
            print(f"   Total étudiants: {data.get('total', 0)}")
            print(f"   Types de décisions: {len(data.get('indicateurs', {}))}")
        else:
            print(f"   Erreur: {response.status_code}")
    except Exception as e:
        print(f"   Erreur de connexion: {e}")
    
    print()
    
    # Test 4: Requête avec département différent
    print("4. Test avec département différent:")
    try:
        response = requests.get(f"{base_url}/api/sankey?year=2023&department=GEA")
        if response.status_code == 200:
            data = response.json()
            print(f"   Status: {response.status_code}")
            print(f"   Total étudiants: {data.get('total', 0)}")
            print(f"   Types de décisions: {len(data.get('indicateurs', {}))}")
        else:
            print(f"   Erreur: {response.status_code}")
    except Exception as e:
        print(f"   Erreur de connexion: {e}")

if __name__ == "__main__":
    print("Lancement du test API Sankey...")
    print("Assurez-vous que l'application Flask est lancée: python app.py\n")
    test_api_sankey()
