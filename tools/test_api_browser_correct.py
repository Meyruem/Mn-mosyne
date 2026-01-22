#!/usr/bin/env python3
"""
Test de l'API Sankey depuis le navigateur (URL correcte)
"""

import urllib.request
import urllib.parse
import json

def test_api_browser_correct():
    """Test de l'API Sankey avec l'URL correcte du blueprint"""
    
    base_url = "http://localhost:5000"
    
    print("=== TEST API SANKEY DEPUIS NAVIGATEUR (URL CORRECTE) ===\n")
    
    # Test avec l'URL correcte du blueprint consultation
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
            print(f"Response Headers: {dict(response.headers)}")
            print()
            
            try:
                json_data = json.loads(response_data)
                print("=== RÉPONSE JSON ===")
                print(json.dumps(json_data, indent=2, ensure_ascii=False))
                print()
                
                # Analyse de la réponse
                print("=== ANALYSE DE LA RÉPONSE ===")
                print(f"Total: {json_data.get('total', 0)}")
                print(f"Nombre d'indicateurs: {len(json_data.get('indicateurs', {}))}")
                print(f"Nombre de flows sankey: {len(json_data.get('sankey', []))}")
                
                if json_data.get('total', 0) > 0:
                    print("✅ Total > 0")
                else:
                    print("❌ Total = 0")
                
                if json_data.get('sankey'):
                    print("✅ Sankey non vide")
                else:
                    print("❌ Sankey vide")
                
                # Afficher les indicateurs
                if json_data.get('indicateurs'):
                    print("Indicateurs:")
                    for code, count in json_data['indicateurs'].items():
                        print(f"  {code}: {count}")
                
            except json.JSONDecodeError as e:
                print(f"❌ Erreur JSON: {e}")
                print(f"Response brute: {response_data}")
            
    except urllib.error.HTTPError as e:
        print(f"❌ Erreur HTTP: {e.code} - {e.reason}")
        try:
            error_data = e.read().decode('utf-8')
            print(f"Response d'erreur: {error_data}")
        except:
            pass
    except urllib.error.URLError as e:
        print(f"❌ Erreur URL: {e.reason}")
        print("Assurez-vous que l'application Flask est lancée: python app.py")
    except Exception as e:
        print(f"❌ Erreur inattendue: {e}")

if __name__ == "__main__":
    test_api_browser_correct()
