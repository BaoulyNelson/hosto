# 🏥 Baouly's Hospital – Système de Gestion Hospitalière

Projet Django complet pour la gestion d'un hôpital. Développé avec Django 4.2, MySQL (XAMPP) et Bootstrap 5.3.

---

## ⚙️ Technologies

| Composant       | Version        |
|----------------|----------------|
| Python          | 3.13           |
| Django          | 4.2.16         |
| Base de données | MySQL (XAMPP)  |
| Connecteur DB   | PyMySQL 1.1.1  |
| Config          | python-decouple|
| Frontend        | Bootstrap 5.3.3|

---

## 🚀 Installation rapide (Windows)

### Prérequis
- Python 3.13 installé et dans le PATH
- XAMPP installé avec MySQL démarré

### Étape 1 – Placer le projet
```
C:\Users\Baouly Nelson\Desktop\hopital_baouly\
```

### Étape 2 – Créer la base de données
1. Ouvrez XAMPP → Démarrez **Apache** et **MySQL**
2. Ouvrez **phpMyAdmin** → `http://localhost/phpmyadmin`
3. Cliquez sur **"SQL"** et collez :
```sql
CREATE DATABASE hopital_baouly CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```
4. Cliquez **Exécuter**

### Étape 3 – Lancer l'installation automatique
Double-cliquez sur **`INSTALLATION.bat`**

Ce script va :
- ✅ Créer l'environnement virtuel `env/`
- ✅ Installer toutes les dépendances
- ✅ Appliquer les migrations Django
- ✅ Créer le superutilisateur admin
- ✅ Charger les données exemples

### Étape 4 – Démarrer le serveur
Double-cliquez sur **`DEMARRER.bat`**

Puis ouvrez : **http://127.0.0.1:8000/**

---

## 🔐 Identifiants par défaut

| Champ       | Valeur                  |
|-------------|-------------------------|
| Utilisateur | `admin`                 |
| Mot de passe| `Admin@Baouly2024`      |
| Admin Django| http://127.0.0.1:8000/admin/ |

> ⚠️ **Changez ce mot de passe en production !**

---

## 📁 Structure du projet

```
hopital_baouly/
├── hopital_baouly/          ← Configuration Django
│   ├── __init__.py          ← PyMySQL installer
│   ├── settings.py          ← Paramètres (lit .env)
│   ├── urls.py              ← URLs principales
│   └── wsgi.py
│
├── patients/                ← App patients
├── medecins/                ← App médecins
├── dossiers/                ← App dossiers médicaux
├── consultations/           ← App consultations
├── prescriptions/           ← App prescriptions
│
├── templates/               ← Templates HTML
│   ├── base.html            ← Template de base (sidebar, topbar)
│   ├── tableau_de_bord.html ← Page d'accueil
│   ├── registration/        ← Connexion
│   ├── partials/            ← Pagination réutilisable
│   ├── patients/
│   ├── medecins/
│   ├── dossiers/
│   ├── consultations/
│   └── prescriptions/
│
├── fixtures/
│   └── donnees_initiales.json ← Données exemples
│
├── static/                  ← Fichiers statiques
├── .env                     ← Variables de configuration
├── requirements.txt
├── creer_base_donnees.sql
├── creer_superuser.py
├── INSTALLATION.bat         ← Installation automatique
└── DEMARRER.bat             ← Démarrage du serveur
```

---

## 📋 Commandes manuelles (PowerShell / CMD)

```powershell
# Se placer dans le dossier du projet
cd "C:\Users\Baouly Nelson\Desktop\hopital_baouly"

# Créer l'environnement virtuel
python -m venv env

# Activer l'environnement virtuel
env\Scripts\activate

# Installer les dépendances
pip install -r requirements.txt

# Migrations
python manage.py makemigrations patients medecins dossiers consultations prescriptions
python manage.py migrate

# Créer le superutilisateur
python creer_superuser.py

# Charger les données exemples
python manage.py loaddata fixtures/donnees_initiales.json

# Démarrer le serveur
python manage.py runserver
```

---

## 🌐 URLs disponibles

| URL                          | Description                  |
|------------------------------|------------------------------|
| `/`                          | Tableau de bord              |
| `/connexion/`                | Page de connexion            |
| `/patients/`                 | Liste des patients           |
| `/patients/nouveau/`         | Créer un patient             |
| `/medecins/`                 | Liste des médecins           |
| `/medecins/nouveau/`         | Créer un médecin             |
| `/dossiers/`                 | Liste des dossiers           |
| `/dossiers/recherche/`       | Rechercher un dossier        |
| `/consultations/`            | Liste des consultations      |
| `/consultations/nouvelle/`   | Nouvelle consultation        |
| `/prescriptions/`            | Liste des prescriptions      |
| `/admin/`                    | Interface d'administration   |

---

## 🏗️ Modèle de données

```
Patient ──────┐
              ├──→ Dossier ──→ Consultation ──→ Prescription
Médecin ──────┘
```

---

## 💡 Fonctionnalités

- ✅ CRUD complet : Patients, Médecins, Dossiers, Consultations, Prescriptions
- ✅ Tableau de bord avec statistiques en temps réel
- ✅ Recherche et filtrage (par nom, spécialité, code dossier)
- ✅ Pagination configurable (variable `NOMBRE_ELEMENTS_PAR_PAGE`)
- ✅ Calcul automatique de l'IMC avec interprétation
- ✅ AJAX : filtrage des dossiers selon le patient sélectionné
- ✅ Interface Admin Django complète
- ✅ Gestion des sessions sécurisée (8h)
- ✅ Messages flash (succès, erreur, avertissement)
- ✅ Validation des formulaires côté serveur
- ✅ Sidebar responsive avec Bootstrap Icons
- ✅ Données exemples chargées automatiquement

---

## 🔧 Configuration `.env`

```ini
SECRET_KEY=votre-cle-secrete
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DB_NAME=hopital_baouly
DB_USER=root
DB_PASSWORD=              ← Vide par défaut avec XAMPP
DB_HOST=127.0.0.1
DB_PORT=3306
LANGUAGE_CODE=fr-fr
TIME_ZONE=America/Port-au-Prince
```

---

*Développé pour Baouly's Hospital © 2024*
