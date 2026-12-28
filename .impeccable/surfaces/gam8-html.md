---
version: 1
slug: "gam8-html"
primary_target: "gam8.html"
related_targets: ["planeswalkerhub.html","jonction.html","yauviz.html","servelink.html","cre8call.html","planeswalkerhub-tracker.html"]
---

# Pages produit (sept produits, EN à la racine, FR sous /fr/)

- **Mode :** read. **Public :** la personne qui a cliqué sur un volet de l'accueil et veut en savoir plus.
- **Rôle :** l'usage, puis la fabrication. Un lien mène au produit en ligne ou à son code public.
- **Preuves :** faits lus dans le code et la documentation de chaque produit. Aucun chiffre d'usage. Pour Yauviz, aucun détail d'hébergement ni d'extraction audio.
- **Contraintes :** HTML/CSS statique ; même monde que l'accueil (DESIGN.md) ; aucun numéro ni classement.
- **URL :** `/planeswalkerhub.html` devient la page du site ; le bot passe à `/planeswalkerhub-tracker.html`.
- **Maquette choisie :** `.impeccable/mocks/decision/recto-verso.html`.

## Direction contract

- **THESIS:** One sheet folded once: the left half shows how to use the product, the right half shows how it is built, both in view from the first screen. It refuses the case-study scroll and the tag cloud.
- **OWN-WORLD:** Inherited from DESIGN.md: pale sky sheet, midnight-blue ink, Onest, dashed fold, coral only on the moving piece. The right half is on lit paper.
- **STORY:** The visitor recognises the drawing they clicked, learns the four gestures of use, crosses the fold to four facts of construction, then opens the product, its code, or another product.
- **FIRST VIEWPORT:** Name in display size at top left, one sentence and the link to the product, then the product drawing. Across the fold, "How it is built" with its own drawing at the same height. Primary action is the link after the sentence.
- **FORM:** Recto-verso sheet, structure 3 of the ordered list, dealt lead, chosen by the user. seed:3a3c06398a69aaa2
- **FINISH:** "unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance"
