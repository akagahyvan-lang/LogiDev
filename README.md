# SECURIT — outils pour le verre et l’aluminium

SECURIT regroupe les applications web présentes dans le dépôt **LogiDev** pour la préparation de devis et la configuration de certains ouvrages en verre. Le dépôt conserve les applications autonomes existantes ; il ne s’agit pas encore d’une plateforme centralisée avec une base de produits commune.

## Applications disponibles

| Application | Fichier | Fonctions présentes |
| --- | --- | --- |
| Espace de travail SECURIT | [`index.html`](index.html) | Page d’accueil avec liens vers les outils et documents du dépôt. |
| Devis & facturation | [`index-devis-standalone.html`](index-devis-standalone.html) | Devis et factures, clients, vitrages, matériel, paiements, calcul des totaux, exports JSON/Excel et impression. Synchronisation Firebase configurable. |
| Configuration des parois de douche | [`Paramétrage des parois de douche 2.html`](<Paramétrage des parois de douche 2.html>) | Paramètres de parois, vues cotées, perspective 3D, nomenclature, devis et fonctions d’export prévues par l’application. |
| Paroi de douche à 90° | [`Paroi de douche 90° – 2 fixes + 2 coulissants.html`](<Paroi de douche 90° – 2 fixes + 2 coulissants.html>) | Calcul géométrique de panneaux, relevés, plans de perçage, alertes de limites saisies et impression PDF via le navigateur. |
| Copie de la page 90° | [`paroi_90b (9).html`](<paroi_90b (9).html>) | Copie présente dans le dépôt ; à conserver seulement si un lien existant en dépend. |
| Documents PDF scannés | [`CamScanner 08-12-2026 14.12.pdf`](<CamScanner 08-12-2026 14.12.pdf>), [`CamScanner 08-12-2026 14.18.pdf`](<CamScanner 08-12-2026 14.18.pdf>) | Documents de référence à examiner et à identifier. Leur contenu n’est pas encore indexé dans une bibliothèque de produits. |

## Démarrage

### Utilisation simple

Ouvrir [`index.html`](index.html) dans un navigateur récent, puis choisir une application. Aucun outil de compilation ni serveur applicatif n’est requis pour les pages statiques.

Pour héberger le site, publier le contenu du dépôt sur un hébergement statique (par exemple GitHub Pages) en gardant les noms de fichiers et leur casse. La page d’accueil est `index.html`.

### Données et services externes

- Les applications sont autonomes : leurs projets, réglages et données ne constituent pas une base partagée entre les outils.
- Plusieurs fonctions utilisent le stockage du navigateur (`localStorage`). Éviter le mode de navigation privée pour les données à conserver, exporter régulièrement les sauvegardes disponibles et ne pas effacer les données du site sans sauvegarde.
- L’application de devis contient une option de configuration Firebase pour la connexion et la synchronisation. Cette configuration nécessite un projet Firebase correctement préparé ; elle n’est pas fournie dans le dépôt. Les règles proposées limitent les accès Firestore à l’UID du compte Firebase de l’entreprise : remplacez le marqueur par cet UID avant de publier les règles.
- Les comptes PIN de l’application de devis contrôlent l’interface côté navigateur uniquement et ne constituent pas une sécurité serveur. La synchronisation utilise le compte Firebase de l’entreprise autorisé par Firestore. Les rôles distincts et les données sensibles nécessitent une authentification et des règles côté serveur avant tout déploiement multi-utilisateur.
- Certaines bibliothèques d’export et polices sont chargées depuis des CDN. Une connexion Internet peut être nécessaire.
- Les exports PDF/DXF du configurateur de parois nécessitent les bibliothèques PDF chargées depuis un CDN. Les téléchargements utilisent le navigateur, ou l’environnement hôte lorsqu’il fournit une API dédiée. Le PDF de l’outil 90° peut être obtenu par **Imprimer → Enregistrer au format PDF**.
- Les deux fichiers PDF scannés sont volumineux ; leur ouverture ou leur téléchargement peut prendre du temps.

## Limites fonctionnelles connues

- Aucune application Shopfront / vitrine identifiable n’est incluse dans l’état actuel du dépôt.
- Aucun catalogue centralisé KHADRA / ALUSTA ni modèle de données partagé n’est encore implémenté.
- Les références techniques et dimensions des produits ne doivent être ajoutées qu’à partir de documents fabricant lisibles et vérifiables. Une valeur inconnue doit rester non renseignée plutôt que d’être supposée.
- Les calculs présents sont des aides de configuration ou de géométrie propres aux applications. Les alertes affichées ne constituent pas une validation complète de la sécurité, de la conformité ou de la résistance d’un ouvrage.
- Aucun calcul structurel complet des garde-corps (charges réglementaires, résistance du verre et des profilés, ancrages et support) n’est fourni.
- Les PDF présents sont des scans non encore classés ; le dépôt n’indique pas de licence logicielle ni de politique de sauvegarde centralisée.

## Périmètre et feuille de route

L’évolution doit préserver les applications actuelles et progresser par étapes :

1. Inventorier et documenter les fonctions et formules existantes, puis tester les cas usuels et limites.
2. Identifier et saisir les références de catalogue accompagnées de leur source, unité et caractéristiques documentées.
3. Définir un modèle de projet commun et une bibliothèque de produits réutilisable.
4. Relier progressivement calculs, vues, nomenclatures, chiffrage et documents de fabrication.
5. Ajouter des contrôles techniques uniquement lorsque les données et hypothèses de calcul sont documentées et validées.

Les sorties destinées à la commande ou à la fabrication doivent être vérifiées par un professionnel et confrontées aux plans, mesures de chantier et fiches des fabricants.

## Vérifications automatiques

À la racine du dépôt, exécuter `python3 tests/check_static_site.py`. Le contrôle vérifie la syntaxe des scripts JavaScript intégrés avec Node.js et la présence des liens et ressources locaux. Il est également exécuté par GitHub Actions lors des push et des pull requests. Les calculs de dimensionnement et les fichiers exportés doivent toujours être vérifiés avec des cas métier représentatifs avant utilisation en fabrication.

## Structure actuelle

Le projet est principalement composé de pages HTML autonomes avec CSS et JavaScript intégrés. Il n’a pas de chaîne de compilation ni de gestionnaire de paquets. Les vérifications automatisées actuelles couvrent les scripts embarqués et les références locales; elles ne remplacent pas les tests métier.

```text
.
├── .github/
│   └── workflows/
│       └── validate-static-site.yml
├── index.html
├── favicon.svg
├── index-devis-standalone.html
├── Paramétrage des parois de douche 2.html
├── Paroi de douche 90° – 2 fixes + 2 coulissants.html
├── paroi_90b (9).html
├── CamScanner 08-12-2026 14.12.pdf
├── CamScanner 08-12-2026 14.18.pdf
├── tests/
│   └── check_static_site.py
└── README.md
```

## Langue

Interface et documentation principalement en français.
