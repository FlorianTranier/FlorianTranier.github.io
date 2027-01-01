---
name: Florian Tranier
description: Une notice illustrée dépliée, à l'encre bleu nuit sur papier bleu pâle.
colors:
  sheet: "#dce8f2"
  sheet-lit: "#e6eff7"
  sheet-hover: "#f4f8fc"
  ink: "#1b2c5a"
  fold: "#7f8fae"
  move: "#e5492a"
typography:
  product-name:
    fontFamily: "Onest, sans-serif"
    fontSize: "clamp(2rem, 4.7vw, 4.25rem)"
    fontWeight: 700
    lineHeight: 1
    letterSpacing: "-0.035em"
  display:
    fontFamily: "Onest, sans-serif"
    fontSize: "clamp(2.25rem, 3.2vw, 2.875rem)"
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: "-0.03em"
  headline:
    fontFamily: "Onest, sans-serif"
    fontSize: "clamp(2rem, 3vw, 2.625rem)"
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: "-0.02em"
  title:
    fontFamily: "Onest, sans-serif"
    fontSize: "1.4375rem"
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: "-0.02em"
  lead:
    fontFamily: "Onest, sans-serif"
    fontSize: "1.25rem"
    fontWeight: 400
    lineHeight: 1.45
  body:
    fontFamily: "Onest, sans-serif"
    fontSize: "1.0625rem"
    fontWeight: 400
    lineHeight: 1.45
  label:
    fontFamily: "Onest, sans-serif"
    fontSize: "1.0625rem"
    fontWeight: 600
    lineHeight: 1.45
  brand:
    fontFamily: "Onest, sans-serif"
    fontSize: "1.625rem"
    fontWeight: 700
    letterSpacing: "-0.03em"
  code:
    fontFamily: "ui-monospace, Cascadia Mono, Menlo, Consolas, monospace"
    fontSize: "0.9375rem"
    fontWeight: 400
    lineHeight: 1.55
rounded:
  sm: "4px"
spacing:
  edge: "clamp(20px, 3.4vw, 48px)"
  sm: "12px"
  md: "24px"
  lg: "40px"
  section-narrow: "72px"
  section: "96px"
components:
  panel:
    backgroundColor: "{colors.sheet}"
    textColor: "{colors.ink}"
    padding: "20px 24px 16px 22px"
  panel-lit:
    backgroundColor: "{colors.sheet-lit}"
  panel-hover:
    backgroundColor: "{colors.sheet-hover}"
  link:
    textColor: "{colors.ink}"
    typography: "{typography.label}"
  nav-link:
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    padding: "6px 0"
  pause-checkbox:
    rounded: "{rounded.sm}"
    size: "20px"
  back:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.sheet}"
    padding: "72px clamp(20px, 3.4vw, 48px)"
---

# Design System: Florian Tranier

## Overview

**Creative North Star: "La notice dépliée"**

La page est une notice illustrée ouverte à plat : des volets inégaux séparés par des plis en pointillés, fermés en haut et en bas par un filet plein. Chaque volet explique une chose avec un seul petit dessin au trait, qui exécute ce que la chose fait. L'ensemble est calme, lisible, concret ; la couleur et le mouvement ne servent qu'à désigner la pièce qui agit.

Ce monde refuse la grille de portfolio faite de captures d'écran, d'étiquettes et de cartes à icônes. Il couvre tout le site : la page d'accueil, une page par produit et une page de compétences, en anglais à la racine et en français sous `fr/`, avec une seule feuille de style, `style.css`.

**Key Characteristics:**
- Papier bleu pâle, une seule encre bleu nuit, Onest.
- Volets soudés en une feuille, jamais des cartes flottantes.
- Dessins SVG en ligne, au trait d'épaisseur constante.
- Le corail est réservé à la pièce qui bouge.
- Une horloge commune de 18 s, avec une commande de pause.

## Colors

Une palette à deux voix, papier et encre, plus un signal de mouvement.

### Primary
- **Encre bleu nuit** (ink) : texte, traits des dessins, filets de feuille, anneau de focus, et fond du dos de la notice (contact).

### Secondary
- **Corail mobile** (move) : uniquement le trait ou le plein de la pièce animée d'un dessin.

### Neutral
- **Papier ciel** (sheet) : fond de page et volet par défaut ; devient la couleur du texte et du trait sur le dos encré.
- **Papier éclairé** (sheet-lit) : certains volets, pour distinguer des voisins. Confondu avec le papier ciel sous 680px.
- **Papier survolé** (sheet-hover) : survol d'un volet produit.
- **Gris de pli** (fold) : les pointillés entre volets, et rien d'autre.

### Named Rules

**The Moving Piece Rule.** Le corail appartient uniquement à la pièce qui bouge. Il n'atteint que 3,17:1 sur le papier : il sert aux graphismes, jamais au texte.

**The Paper Fill Rule.** Les formes d'un dessin se remplissent avec la couleur de leur volet (`--paper`), pour masquer ce qui est derrière et suivre le survol.

## Typography

**Display / Body / Label Font:** Onest (repli `sans-serif`), auto-hébergée dans `assets/fonts/onest-latin.woff2`, graisses 400 à 700.

Une seule famille, géométrique et ouverte : la hiérarchie vient de la taille et de la graisse.

### Hierarchy
- **Product name** (700, clamp(2rem, 4.7vw, 4.25rem), 1, -0.035em ; 10.4vw sous 1080px) : le titre d'une page produit ou de la page de compétences, et rien d'autre.
- **Display** (700, clamp(2.25rem, 3.2vw, 2.875rem), 1.1, -0.03em) : le nom, les titres « Work » et « Contact ».
- **Headline** (700, clamp(2rem, 3vw, 2.625rem), 1.1, -0.02em) : titres des grands volets.
- **Title** (700, 1.4375rem, 1.1, -0.02em) : titres des autres volets.
- **Lead** (400, 1.25rem, 1.45, 27em maximum) : texte des grands volets produit ; le grand volet métier descend à 1.1875rem.
- **Body** (400, 1.0625rem, 1.45) : texte courant ; les descriptions de poste sont limitées à 36em.
- **Label** (600, taille du corps) : navigation, rôles, appels de lien. Les dates utilisent des chiffres tabulaires.

Le nom de marque dans l'en-tête des pages produit est en 700, 1.625rem. La police à chasse fixe du système est réservée aux commandes et au code (0.9375rem ; commandes en 600). La mention légale sous une feuille est en 1rem.

L'adresse de contact a sa propre taille (600, clamp(1.375rem, 3vw, 2.125rem)). Les titres sont équilibrés (`text-wrap: balance`). Le texte à l'intérieur d'un dessin est en 600, 17px.

## Layout

Chaque feuille est une grille de 24 colonnes, en retrait de la marge latérale `edge`, sans gouttière : les volets se chevauchent de 2px et le pli est tracé par-dessus. La feuille produits a trois rangées d'au moins 232px. Les volets sont volontairement inégaux et imbriqués ; PlaneswalkerHub et Gam8 ont les deux grands parce qu'ils sont les plus aboutis. Le dessin prend la hauteur restante sous le texte.

L'expérience suit sur une seconde feuille de même construction, à égalité avec les produits. Les grandes séparations sont de 96px (72px sous 680px). Le dos est une grille `1fr minmax(0, 420px)` à fond perdu.

Une **page produit** est une seule feuille pliée une fois : l'usage à gauche, la fabrication à droite sur papier éclairé. Les deux moitiés partagent trois rangées (titre, dessin, faits) par `subgrid`, pour que les dessins restent à la même hauteur. Une bande sous le pli, sur toute la largeur, dit pourquoi Florian l'a fait, à la première personne et en deux courts paragraphes ; les commandes ou le code ont la leur, dessous. Suivent la liste des autres produits, sans ordre, puis le dos.

La **page de compétences** réutilise la feuille à volets pour six domaines dessinés, puis une feuille de bandes `1fr 3fr` : une famille d'outils par bande, chaque outil suivi de l'endroit où il a servi. Aucun niveau, pourcentage ni logo.

- **1424px et moins** : sur l'accueil, le menu passe sous le nom.
- **1080px et moins** : les volets se réorganisent sur une, deux ou trois colonnes ; les deux moitiés d'une page produit s'empilent.
- **680px et moins** : les feuilles deviennent une colonne de volets, avec des dessins à hauteur fixe ; le dos passe sur une colonne.

## Elevation & Depth

Aucune ombre portée et aucune élévation : tout est imprimé sur le même plan. La profondeur vient des plis, des filets, de deux tons de papier et du changement de fond au survol. Le seul `box-shadow` est un retrait intérieur (`inset 0 0 0 3px`) qui dessine l'état coché de la case de pause.

### Named Rules

**The One Sheet Rule.** Un volet ne se soulève, ne s'ombre et ne se détache jamais de la feuille.

## Shapes

La mise en page est à angles droits : volets, feuilles et dos n'ont aucun arrondi. Seuls la case de pause et les blocs de code sont arrondis (4px). Les limites sont des lignes : filet plein de 3px en haut et en bas d'une feuille, pointillé de 2px entre les volets.

Les dessins ont leur propre grammaire : trait de 2.5px à bouts et jointures ronds, 1.25px pour le détail, épaisseur indépendante de l'échelle, objets aux coins légèrement arrondis, trajets en points espacés.

## Components

### Volets (composant signature)
Une case de notice : titre, une phrase, un appel de lien, puis le dessin.
- **Style :** fond `--paper`, sans arrondi, plis pointillés à droite et en bas.
- **Volet produit :** tout le volet est le lien, par un `::after` étiré depuis le titre.
- **Survol :** le fond passe au papier survolé (0.25s ease-out), dessin compris.
- **Focus :** contour encre de 3px à l'intérieur du volet (retrait de -7px).
- **Volet métier :** non cliquable, avec rôle en 600 et dates sous le titre.

### Recto verso (page produit)
- **Moitié :** titre, phrase d'introduction, liens, dessin de 270px, puis quatre faits sur deux colonnes.
- **Dessins :** à gauche celui de l'accueil, pour reconnaître le produit ; à droite un dessin propre à la fabrication. Celui de gauche joue en premier (`--n:0`), celui de droite prend le relais (`--n:4.6`).
- **Bande :** titre à gauche, commandes ou bloc de code à droite.

### Liens
- **Appel de volet :** 600, souligné 2px à 0.2em, sans retour à la ligne.
- **Navigation :** 600, sans soulignement au repos, souligné au survol ; marge interne 6px 0.
- **Focus :** contour 3px à 4px de distance, encre sur papier, papier sur le dos.

### Case de pause
Case native restylée (20px, bordure encre de 2px, rayon 4px), pleine quand cochée, avec son libellé. Elle met toutes les animations en pause sans JavaScript (`body:has(#still:checked)`). Masquée en mouvement réduit.

### Dos de la notice
Le pied de page inverse la feuille : fond encre, texte et trait en papier ciel, titre, adresse en grand, liens, et un dessin de notice repliée dont le dernier volet est corail.

### Dessins animés (composant signature)
SVG en ligne, `aria-hidden`, au trait `currentColor`. La pièce mobile porte `.hot`. Ils sont recopiés dans chaque page qui les montre : **un dessin de produit se modifie dans `index.html`, dans la page du produit, et dans les deux mêmes pages sous `fr/`.** Relancer ensuite `python3 assets/share/render.py`, qui refait les images de partage à partir de l'accueil.

## Do's and Don'ts

### Do:
- **Do** expliquer une chose par un dessin au trait qui exécute ce qu'elle fait.
- **Do** faire commencer et finir chaque pièce animée dans sa pose de repos, sur l'horloge commune de 18s, décalée par `--n`.
- **Do** garder la commande de pause, et montrer les poses de repos en mouvement réduit.
- **Do** reporter chaque modification de dessin dans toutes les pages qui le montrent, dans les deux langues.
- **Do** garder le site en HTML et CSS statiques, sans étape de build.

### Don't:
- **Don't** utiliser le corail (`--move`) pour du texte, un lien, un fond ou un décor immobile.
- **Don't** numéroter ni classer les produits.
- **Don't** transformer les volets en cartes avec ombres, badges ou étiquettes.
- **Don't** remplacer les dessins par des captures d'écran ou des icônes de catalogue.
- **Don't** utiliser la police à chasse fixe ailleurs que pour des commandes ou du code.
