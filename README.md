# Deck — widgets de la communauté

Catalogue en ligne des widgets `.deckwidget` pour Deck PC (onglet Boîte à outils › Communauté › En ligne).

- `widgets/` : un fichier `.deckwidget` par widget (nom en minuscules, chiffres et tirets).
- `catalog.json` : la liste lue par le deck, avec l'empreinte sha256 de chaque fichier.

## Ajouter ou modifier un widget

1. Mettre le fichier dans `widgets/`.
2. Lancer `python make_catalog.py` pour mettre à jour `catalog.json`.
3. Publier les deux ensemble (commit + push).

Le deck refuse un fichier dont l'empreinte ne correspond pas au catalogue. Chaque widget tourne
isolé et le deck affiche ses permissions avant l'installation.
