# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Les personnes à qui Florian Tranier partage son site, ou qui cherchent qui il est. Elles veulent comprendre rapidement ce qu'il fait et ce qu'il a construit. Aucun public n'est prioritaire (recruteurs, clients ou pairs).

## Product Purpose

Vitrine personnelle de Florian Tranier, ingénieur Backend & DevOps à Toulouse : une page de référence à partager quand on la lui demande. Le site n'a pas d'objectif de conversion. Il est réussi si le visiteur repart en sachant qui est Florian et quels produits il a menés.

## Positioning

Florian mène ses propres produits de bout en bout : il les conçoit, les déploie et les fait vivre. C'est ce que le site doit faire retenir, avant la liste des technologies.

## Operating Context

- Site public servi sur `florian.tranier.dev` (fichier `CNAME`), depuis le dépôt `FlorianTranier.github.io`.
- Une page d'accueil (présentation, expérience, projets personnels) et une fiche par projet.
- Liens sortants : GitHub, LinkedIn, email `florian@tranier.dev`, planeswalkerhub.com. Le blog `blog.tranier.dev` n'est cité que dans les données structurées.

## Capabilities and Constraints

- **Ferme :** HTML/CSS statique, sans framework ni étape de build.
- **Langues :** le site doit exister en anglais et en français. Seul l'anglais existe aujourd'hui.
- **URL :** les adresses des pages peuvent changer, fusionner ou disparaître librement. En cas de changement, mettre à jour `sitemap.xml`, les URL canoniques et les liens internes.
- **À ajouter au site :** PlaneswalkerHub (le site lui-même), Jonction et Yauviz, absents aujourd'hui.
- **Statut des projets :** Florian les maintient tous en parallèle. Ils n'ont pas d'ordre et ne doivent pas être numérotés ; PlaneswalkerHub et Gam8 sont les plus aboutis.
- **Expérience et projets :** à égalité sur le site.
- **Décisions ouvertes :**
  - L'organisation des deux langues (URL, langue par défaut, sélecteur) n'est pas décidée.

## Brand Commitments

- Nom : Florian Tranier. Intitulé affiché : Backend & DevOps Engineer.
- Noms des projets à conserver tels quels : PlaneswalkerHub, Jonction, Yauviz, Gam8, ServeLink, Cre8Call, PlaneswalkerHub Tracker.

## Evidence on Hand

- **Expérience** (`index.html`) : Nanolike (depuis nov. 2023), Revolution Entertainment Services · Setkeeper (2022-2023), Appstud (2018-2022, plus de 20 projets), Matrixcel (2018).
- **Projets, avec code source public sur GitHub :**
  - Gam8 (`gam8.html`) : bot Discord pour trouver des partenaires de jeu, avec lien d'installation.
  - ServeLink (`servelink.html`) : serveur de fichiers HTTP en Go, image Docker `blanymon/servelink`.
  - Cre8Call (`cre8call.html`) : bot Discord de salons vocaux temporaires.
  - PlaneswalkerHub Tracker (`planeswalkerhub.html`) : bot Discord de suivi de parties Commander, lié à planeswalkerhub.com.
- **Produits en ligne, sans fiche sur le site :**
  - PlaneswalkerHub (`https://planeswalkerhub.com`) : recherche de cartes Magic, decks, collection et suivi de parties.
  - Jonction (`https://jonction.app`) : trouve le point de rendez-vous le plus juste, dans dix villes françaises.
  - Yauviz (`https://yauviz.tech.tranier.dev`) : l'audio d'une vidéo YouTube, sans la vidéo, avec un visualiseur en temps réel.
- **Images :** `favicon.svg` et l'avatar GitHub, chargé à distance.
- **Absents, à ne pas inventer :** captures d'écran des produits, chiffres d'usage, témoignages, clients, presse.

## Product Principles

1. Montrer des produits menés jusqu'au bout, pas une liste de compétences.
2. Informer sans vendre : pas de pression à la prise de contact.
3. N'affirmer que ce qui est vérifiable : code, produit en ligne ou expérience réelle.
4. Traiter l'anglais et le français à égalité de contenu.
5. Rester simple à maintenir : des fichiers statiques modifiables à la main.
