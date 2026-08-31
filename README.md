# ⛪ Dhavant Croissance — Church App

**Dhavant Croissance** est un système intelligent de gestion d'églises locales. Il permet de suivre les membres, les cultes, les présences et de générer automatiquement les **rapports MDEVISP** (document officiel de suivi des cultes au Congo), le tout accompagné d'un suivi pastoral (alertes d'absence) et de cartes de membre à code QR.

---

## 🚀 Fonctionnalités principales

- **Gestion des membres** — Enregistrement des fidèles par genre (Homme / Femme / Enfant), statut Visiteur → Actif, et rattachement à une église locale.
- **Sessions de culte** — Création de cultes (dominical, étude biblique, réveil…), pointage individuel **et** présence globale (H/F/E).
- **Promotion automatique** — Un visiteur devient membre actif dès qu'il atteint le quota de présences dans la période configurée (règlable dans l'admin).
- **Rapports MDEVISP** — Rapports mensuels et annuels avec calculs officiels, exportables en **Excel** et **Word (DOCX)**.
- **Alertes d'absence** — Déclenchement automatique pour les membres actifs absents depuis 30 jours, avec suivi pastoral et résolution.
- **Cartes de membre** — Cartes d'identification avec numéro unique et code QR.
- **Statistiques & rapports** — Tableaux de bord, exports Excel/PDF/DOCX, centre de rapports.
- **Multi-églises** — Dashboard global pour le Pasteur Principal (gestion des églises, utilisateurs, exports).
- **Rôles** — Pasteur Principal, Administrateur d'Église, Agent de Saisie.

---

## 📦 Installation (développement)

Prérequis : **Python 3.10+**

```bash
cd churchApp/core

# Créer un environnement virtuel
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/macOS
source venv/bin/activate

# Installer les dépendances
pip install -r requirements.txt

# Migrations et démarrage
python manage.py migrate
python manage.py runserver
```

L'application est accessible à : `http://127.0.0.1:8000`

---

## 🚀 Lancement (production / bureau)

L'application est empaquetée en **exécutable Windows** (`.exe`) sans dépendance Python :

```bash
# Depuis le dossier core/
python launcher.py          # Lanceur avec interface graphique
lancer.bat                  # Script batch de lancement
cd dist && ChurchApp.exe    # Exécutable autonome
```

L'exécutable démarre le serveur interne, ouvre automatiquement le navigateur et affiche la page de connexion.

---

## 🔗 URLs principales

| Page | URL |
|------|-----|
| Connexion | `/login/` |
| Membres | `/members/` |
| Pointage | `/attendance/` |
| Sessions de culte | `/culte-sessions/` |
| Rapport MDEVISP | `/mdevisp/` |
| Rapport annuel MDEVISP | `/mdevisp/annual/` |
| Alertes d'absence | `/alerts/` |
| Statistiques | `/statistics/` |
| Dashboard global | `/dashboard/global/` |

---

## 🗂️ Structure du projet

```
churchApp/
├── core/                      # Application Django principale
│   ├── core/                  # Paramètres & routes racine
│   ├── church/                # Modèles, vues, templates de l'app
│   │   ├── models.py          # Modèles de données (membres, cultes…)
│   │   ├── views.py           # Vues + génération des rapports/exports
│   │   ├── urls.py            # Routes
│   │   └── templates/         # Templates HTML
│   ├── db.sqlite3             # Base de données SQLite
│   ├── launcher.py            # Lanceur graphique desktop
│   ├── desktop.py             # Variante launcher native
│   ├── build_windows.*        # Scripts de build PyInstaller
│   └── requirements.txt       # Dépendances Python
└── backend/                   # Backend NestJS (projet distinct)
```

---

## 🧠 Logique métier clé

- **Promotion Visiteur → Actif** : `Member.update_growth_status()` compte les présences sur la période configurée (`GrowthConfig`) et promeut automatiquement le visiteur (`models.py:130`).
- **Calcul combiné des présences** : `CulteSession.get_attendance_stats()` (`models.py:190`) utilise la présence globale si elle est renseignée, sinon les pointages individuels — sans doublons.
- **Rapports MDEVISP** : calculs officiels (effectif, taux de participation, croissances) disponibles en mensuel et annuel, avec export Excel et Word (`church/views.py:2571`).

---

## 🧪 Tests & vérifications

```bash
cd churchApp/core
python manage.py test church
python verify_urls.py        # Vérifie toutes les URLs (21/21)
```

---

## ⚙️ Configuration avancée

Les seuils (présences requises, période de promotion, seuil d'alerte) se règlent dans l'interface d'administration, section **"⚙️ Paramètres de Croissance"** — sans toucher au code.

---

## 📄 Licence

Ce projet est un logiciel interne de **Dhavant Croissance**. Toute utilisation externe nécessite une autorisation écrite préalable.
