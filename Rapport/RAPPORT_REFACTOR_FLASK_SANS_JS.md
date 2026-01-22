# RAPPORT_REFACTOR_FLASK_SANS_JS

## Objectif
Refactor de l’application pour fonctionner **sans JavaScript** (MVC Flask: controllers + services + models + templates), **sans changer le design** (classes CSS existantes conservées).

## Résultat
- Aucun template ne charge de fichiers JS.
- Aucun template ne contient de `<script>` ou `onclick`.
- Admin: ajout/suppression user, ajout/suppression scénario, synchronisation via formulaires HTML + POST + redirect + flash.
- Login: vérification BDD via `UtilisateurDAO.verifyUser()` (hash werkzeug) + session persistante.
- Sankey: rendu serveur (liste des décisions + indicateurs) + bloc « Résultats des scénarios » filtré par **année + formation**.
- Bug STID/SD: STID utilisé partout + compatibilité SD→STID côté serveur.

---

## Liste exacte des fichiers modifiés

### Templates
- `templates/layout.html`
  - Suppression de l’inclusion globale `static/js/main.js`.
- `templates/login.html`
  - Suppression de l’inclusion `static/js/auth.js`.
- `templates/signin.html`
  - Suppression de l’inclusion `static/js/auth.js`.
- `templates/index.html`
  - Bouton scroll: remplacement `onclick` par lien `href="#selection"`.
  - Formulaire cohorte: devient `method="GET" action="/sankey"`.
  - Suppression du script inline de redirection.
- `templates/cohorts.html`
  - Suppression du script inline `fetch(...)`.
  - Indicateurs affichés via `sankey_data` (rendu serveur).
- `templates/admin.html`
  - Remplacement complet des actions JS par:
    - `<form method="POST">` pour synchroniser/supprimer.
    - `<details><summary>` pour afficher les formulaires “Ajouter ...” sans JS.
  - Ajout affichage des messages `flash`.
  - Table scénarios adaptée à la **nouvelle définition** (formation+année+niveau_source+decision+destination).
- `templates/sankey.html`
  - Suppression totale des dépendances D3/JS.
  - Affichage serveur des indicateurs et des flux.
  - Ajout bloc « Résultats des scénarios ».
  - Bouton “Actualiser” devient un formulaire GET conservant `year` et `department`.

### Backend
- `app.py`
  - Route `/cohorts`: lit `year`/`department` via querystring et calcule `sankey_data`.
  - Route `/sankey`: calcule `sankey_data` et `scenario_results`.
  - Compatibilité SD→STID au niveau des routes (sécurité).
- `controllers/administration.py`
  - Refactor des routes admin en **POST + redirect + flash** (plus de JSON API):
    - `POST /admin/synchroniser`
    - `POST /admin/users/ajouter`
    - `POST /admin/users/<id>/supprimer`
    - `POST /admin/scenarios/ajouter`
    - `POST /admin/scenarios/<id>/supprimer`
- `controllers/consultation.py`
  - Ajout fonction `compute_sankey_data(year, department)` pour calcul côté serveur.
  - Ajout fonction `compute_scenario_ratio(year, department, niveau_source, decision)`.
  - Conservation de l’API `/consultation/api/sankey` (utile pour debug), incluant SD→STID.
- `service/AdminService.py`
  - Branchement sur `ScenarioDAO`.
  - Ajout `ajouter_scenario(...)` avec validation serveur complète.
  - Ajout `supprimer_scenario_persisted(...)`.
  - Normalisation année: si `2023` alors stocké comme `2023/2024`.

---

## Liste exacte des fichiers créés
- `model/Scenario.py`
- `model/ScenarioDAO.py`

---

## Routes ajoutées / modifiées

### Admin
- **Modifié** `POST /admin/synchroniser`: maintenant redirige vers dashboard et utilise flash.
- **Ajouté (mode formulaire)**:
  - `POST /admin/users/ajouter`
  - `POST /admin/users/<int:user_id>/supprimer`
  - `POST /admin/scenarios/ajouter`
  - `POST /admin/scenarios/<int:scenario_id>/supprimer`

### Public
- **Modifié** `/cohorts`: supporte `?year=...&department=...` et rend sans JS.
- **Modifié** `/sankey`: rend sans JS + affiche résultats des scénarios.

---

## Modifications BDD

### Nouvelle table
Créée automatiquement au démarrage (via `ScenarioDAO.ensure_table()`):

```sql
CREATE TABLE IF NOT EXISTS scenario (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    formation TEXT NOT NULL,
    annee TEXT NOT NULL,
    niveau_source TEXT NOT NULL,
    destination TEXT NOT NULL,
    decision TEXT NOT NULL,
    is_active INTEGER NOT NULL DEFAULT 1,
    created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
```

Aucune autre table n’a été modifiée.

---

## Validation serveur (scénarios)
Contrôlée dans `AdminService.ajouter_scenario()`:
- `formation ∈ [CJ, GEA, GEII, INFO, RT, STID]`
- `niveau_source ∈ [BUT1, BUT2, BUT3]`
- `destination ∈ [BUT2, BUT3, DIPLOME, ABANDON]`
- `decision ∈ [ADM, AJ, PASD, RED, NAR, ADJ, ADSUP, DEM, DEF, ABL, ABAN]`
- `annee`: accepte `YYYY/YYYY+1` ou `YYYY` (converti en `YYYY/YYYY+1`).

Erreurs affichées via `flash(..., 'error')`.

---

## Calcul « Résultats des scénarios »

### Principe
Pour la page Sankey `?year=2023/2024&department=INFO`, on prend tous les scénarios actifs où:
- `scenario.formation == department`
- `scenario.annee == year`

Puis pour chaque scénario:
- Dénominateur `y`: nombre d’étudiants distincts dans l’année + département + semestre correspondant au niveau source.
  - `BUT1` → `numero_semestre = 1`
  - `BUT2` → `numero_semestre = 3`
  - `BUT3` → `numero_semestre = 5`
- Numérateur `x`: même filtre + `decision_annee == scenario.decision`
- Pourcentage: `x/y*100`

Implémenté dans `controllers/consultation.py::compute_scenario_ratio`.

Affiché dans `templates/sankey.html` sous forme:
`BUT1 → BUT2 (ADM) : 68.0% (210/308)`

---

## Bug STID vs SD
- Front: tous les selects utilisent `STID`.
- Serveur: compatibilité SD→STID dans:
  - `controllers/consultation.api_sankey`
  - `controllers/consultation.compute_sankey_data`
  - `controllers/consultation.compute_scenario_ratio`
  - routes `app.py` (`/cohorts`, `/sankey`)

---

## Comment tester

### 1) Lancer l’app
```bash
python app.py
```

### 2) Login admin (BDD)
- Aller sur `/admin/login`
- Se connecter avec un utilisateur existant en table `utilisateur`.

### 3) Vérifier session
- Navbar: si connecté → Administration + Déconnexion.

### 4) Admin: ajouter un admin
- Aller sur `/admin/dashboard`
- Section “Ajouter un utilisateur”
- Créer `testadmin` / `testpass`
- Se déconnecter, se reconnecter avec `testadmin`.

### 5) Admin: ajouter un scénario (exemple demandé)
- Formation: `INFO`
- Année: `2023/2024`
- Niveau source: `BUT1`
- Destination: `BUT2`
- Décision: `ADM`
- Valider → flash “Scénario ajouté ✅”

### 6) Sankey: afficher résultats
- Aller sur `/sankey?year=2023/2024&department=INFO`
- Vérifier:
  - Total > 0 (si la DB contient les données)
  - Bloc « Résultats des scénarios » contient la ligne du scénario avec % et ratio.

### 7) STID
- Aller sur `/sankey?year=2023/2024&department=STID`
- Vérifier total > 0 si la DB contient STID.
- Tester compatibilité:
  - `/sankey?year=2023/2024&department=SD` doit afficher STID.

---

## État final
- ✅ Site fonctionnel sans JS.
- ✅ Admin CRUD users/scénarios + sync sans JS.
- ✅ Sankey rendu serveur + résultats de scénarios filtrés année/formation.
- ✅ Validation serveur stricte.
- ✅ STID cohérent + fallback SD→STID.
