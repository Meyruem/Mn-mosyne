#!/usr/bin/env python3
"""
Test de la correction STID/SD
"""

import urllib.request
import urllib.parse
import json

def test_stid_fix():
    """Test de la correction STID/SD"""
    
    base_url = "http://localhost:5000"
    
    print("=== TEST CORRECTION STID/SD ===\n")
    
    # Test 1: Avec SD (ancienne valeur)
    print("1. Test avec SD (ancienne valeur):")
    try:
        url = f"{base_url}/consultation/api/sankey?year=2023/2024&department=SD"
        with urllib.request.urlopen(url) as response:
            data = json.loads(response.read().decode())
            print(f"   Status: {response.status}")
            print(f"   Total étudiants: {data.get('total', 0)}")
            print(f"   Indicateurs: {len(data.get('indicateurs', {}))}")
            print(f"   Flows Sankey: {len(data.get('sankey', []))}")
            
            if data.get('total', 0) > 0:
                print("   ✅ SD fonctionne (converti en STID)")
            else:
                print("   ❌ SD ne fonctionne pas")
                
    except Exception as e:
        print(f"   Erreur: {e}")
    
    print()
    
    # Test 2: Avec STID (nouvelle valeur)
    print("2. Test avec STID (nouvelle valeur):")
    try:
        url = f"{base_url}/consultation/api/sankey?year=2023/2024&department=STID"
        with urllib.request.urlopen(url) as response:
            data = json.loads(response.read().decode())
            print(f"   Status: {response.status}")
            print(f"   Total étudiants: {data.get('total', 0)}")
            print(f"   Indicateurs: {len(data.get('indicateurs', {}))}")
            print(f"   Flows Sankey: {len(data.get('sankey', []))}")
            
            if data.get('total', 0) > 0:
                print("   ✅ STID fonctionne directement")
            else:
                print("   ❌ STID ne fonctionne pas")
                
    except Exception as e:
        print(f"   Erreur: {e}")
    
    print()
    
    # Test 3: Comparaison
    print("3. Comparaison SD vs STID:")
    try:
        # Test SD
        url_sd = f"{base_url}/consultation/api/sankey?year=2023/2024&department=SD"
        with urllib.request.urlopen(url_sd) as response:
            data_sd = json.loads(response.read().decode())
            total_sd = data_sd.get('total', 0)
        
        # Test STID
        url_stid = f"{base_url}/consultation/api/sankey?year=2023/2024&department=STID"
        with urllib.request.urlopen(url_stid) as response:
            data_stid = json.loads(response.read().decode())
            total_stid = data_stid.get('total', 0)
        
        print(f"   SD → Total: {total_sd}")
        print(f"   STID → Total: {total_stid}")
        
        if total_sd == total_stid and total_sd > 0:
            print("   ✅ SD et STID retournent les mêmes données")
        else:
            print("   ❌ SD et STID retournent des données différentes")
            
    except Exception as e:
        print(f"   Erreur de comparaison: {e}")
    
    print()
    print("=== TEST FRONT-END ===")
    print("Vérifier que les select dans le front utilisent bien STID:")
    print("- index.html: <option value=\"STID\">")
    print("- admin.html: <option value=\"STID\">")
    print("- admin.js: departmentsAutorises = ['STID']")

if __name__ == "__main__":
    test_stid_fix()
