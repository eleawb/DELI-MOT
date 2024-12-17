# projetProgGroupe19

## Collaborateurs

WEBER Eléa

&nbsp;
BAEZA Kelian

&nbsp;
AL YOUSSFI Yasir

&nbsp;
ETTAHIRI Manal

## Lancement du serveur

* **Client graphique :** le serveur se lance avec la commande ```python app.py```, puis le terminal nous donne l'adresse à laquelle aller pour lancer le client graphique sur le navigateur ( il suffit de connecter 2 personnes pour la démo ). 

* **Client texte (pour Mot le plus long) :** il suffit, après avoir lancé le serveur, de lancer le client texte avec la commande ```python client-texte.py``` dans un autre terminal (toujours dans le même dossier).

## Améliorations en cours

* Ajout d'une interface de configuration pour le 1er joueur qui peut choisir le nombre de lettres, le temps au timer, la langue (algo déjà implanté) et le type de tirage, c'est-à-dire soit aléatoire (donc le type actuel), soit le choix des consonnes et voyelles par les joueurs.
Ensuite, le 1er joueur valide la configuration et on attend le 2e joueur se connecte : la partie commence.
Actuellement, le problème rencontré est sur le fetch du nombre de lettres qui ne le récupère pas correctement. Comme cette partie n'est pas fonctionnelle, nous avons préféré la laisser de côté et la retravailler plus tard.

* Bouton "Rejouer"

* Système de manche et de score pour désigner le premier joueur arrivant à 50 points.


* Les algos pour le système de points de la phase 3 sont crées et fonctionnels, mais nous n'avons pas encore eu le temps de les implémenter pour le mode de jeu Scrabble.

* Cartes Action à faire

* Concernant Opti'mot, l'interface graphique a été implémentée ainsi que le système tour par tour, le système de pioche, l'ajout de ligne, l'intercalage de lettre.