# RAPPORT_FIX_REFRACTOR.md

## Objectif
Corriger le refactor Flask sans casser l’app : rétablir le diagramme Sankey (D3.js), garantir le login 100% Flask et fixer le crash admin.

---

## A) Fix crash dashboard admin

### Erreur
`AdminService has no attribute getAllUsers`

### Solution
Ajout de `getAllUsers()` dans `service/AdminService.py` :

```python
def getAllUsers(self):
    """Récupère tous les utilisateurs depuis la BDD."""
    return self.dao.getAllUsers()
```

### Scénarios
- `get_liste_scenarii()` déjà branché sur `ScenarioDAO.findAll()`.
- `ajouter_scenario()` et `supprimer_scenario_persisted()` déjà fonctionnels via `ScenarioDAO`.

---

## B) Login Flask 100% fonctionnel sans JS

### Formulaire
- `templates/login.html` : formulaire `POST` sur `/admin/login`.
- Affichage des erreurs via `get_flashed_messages` (error/success/info).

### Auth BDD
- `controllers/administration.login` utilise `admin_service.dao.verifyUser(username, password)`.
- Les mots de passe doivent être hashés en BDD (werkzeug `generate_password_hash` / `check_password_hash`).

### Session persistante
- `session.permanent = True` (déjà dans `app.py`).
- `PERMANENT_SESSION_LIFETIME = timedelta(days=7)` (déjà dans `app.py`).
- `session.clear()` sur logout (déjà dans `controllers/administration.logout`).

---

## C) Sankey : garder D3 uniquement

### Fichiers JS supprimés (par l’utilisateur)
- `static/js/admin.js`
- `static/js/auth.js`
- `static/js/main.js`

### Sankey : D3.js rétabli
- `templates/sankey.html` :
  - Ré-inclusion de D3.js et d3-sankey dans `{% block extra_head %}`.
  - Ré-inclusion du script complet de rendu Sankey dans `{% block extra_scripts %}`.
  - Le contrôleur `/sankey` continue de calculer `sankey_data` et `scenario_results` (côté serveur) et les passe au template.
  - Le script JS fait un `fetch` sur `/consultation/api/sankey?year=...&department=...` (API JSON existante).

### Résultats des scénarios
- Le bloc “Résultats des scénarios” est toujours rendu côté serveur via `scenario_results` (calcul `x/y` par niveau source).

---

## D) Rapport complet

### Fichiers modifiés
- `service/AdminService.py` : ajout `getAllUsers()`.
- `templates/login.html` : ajout affichage messages flash.
- `templates/sankey.html` : ré-inclusion D3.js + script Sankey complet.

### Méthodes ajoutées
- `AdminService.getAllUsers()` : délègue à `UtilisateurDAO.getAllUsers()`.

### Comment tester

#### 1) Login admin
- Aller sur `/admin/login`.
- Se connecter avec un utilisateur existant en BDD (hashé).
- Vérifier que les erreurs s’affichent via flash si mauvais mot de passe.
- Vérifier que la session persiste (recharger, rester connecté).

#### 2) Dashboard admin
- Une fois connecté, aller sur `/admin/dashboard`.
- Vérifier que la liste des utilisateurs s’affiche (plus de crash).
- Ajouter un utilisateur via le formulaire “Ajouter un utilisateur”.
- Supprimer un utilisateur (sauf admin principal).

#### 3) Scénarios
- Dans le dashboard, section “Scénarios de mapping SCODOC”.
- Ajouter un scénario (ex: INFO 2023/2024 BUT1→BUT2 ADM).
- Vérifier qu’il apparaît dans la liste.
- Le supprimer.

#### 4) Sankey
- Aller sur `/sankey?year=2023/2024&department=INFO`.
- Vérifier que le diagramme D3.js s’affiche (pas de liste statique).
- Vérifier que les indicateurs (Total/ADM/AJ/etc.) se mettent à jour via JS.
- Vérifier que le bloc “Résultats des scénarios” s’affiche sous le graphe (côté serveur).

#### 5) STID/SD
- Tester `/sankey?year=2023/2024&department=SD` → doit afficher les données STID (compatibilité SD→STID).

---

## État final
- ✅ Dashboard admin ne crash plus.
- ✅ Login 100% Flask + flash + session persistante.
- ✅ Sankey D3.js restauré (diagramme interactif).
- ✅ Résultats des scénarios toujours calculés côté serveur.
- ✅ JS admin/auth/main supprimés.
- ✅ STID/SD compatibles.
