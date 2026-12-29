<picture><source media="(prefers-color-scheme: dark)" srcset="banner.svg"><img src="banner-light.svg" alt="Robotics Atlas 2026" width="100%"></picture>

[English](README.md) · [Français](README.fr.md)

# Robotics Atlas 2026

[Ouvrir l'atlas interactif](https://ismael-joffroy-chandoutis.github.io/robotics-atlas-2026/?lang=fr) : une seule page, lisible au téléphone, en français et en anglais.

Ce que les robots font vraiment fin 2026, ce qui avait été promis, et ce qui peut arriver d'ici 2027, 2030, 2035 et 2040. L'atlas couvre les usines, les entrepôts, les humanoïdes, les quadrupèdes, les mains, les drones, les véhicules, la chirurgie et le soin, l'agriculture, la maison, la défense, la robotique molle, la recherche et l'open source, puis les modèles, les données, les pièces, la sûreté, l'argent, l'emploi et les règles. Une courte partie concerne le cinéma et l'art. Chaque fait a une citation, une source et une date.

<img src="monde.jpg" alt="Une personne entre de hautes étagères d’archives, la nuit, éclairée par un vieil écran" width="100%">

## L'état des choses en dix lignes

- Les usines ont installé 603 307 robots industriels en 2025, dont environ 59 % en Chine. C'est la partie de la robotique qui travaille à grande échelle.
- Près de 25 000 humanoïdes ont été livrés au premier semestre 2026, selon IDC. L'IFR dit que la plupart de leurs usages restent spécialisés et demandent souvent une commande à distance par une personne.
- Les robotaxis sont la réussite la plus nette de l'autonomie. Waymo annonce plus de 925 000 courses en une semaine de décembre 2026, et une étude indépendante sur quatre villes trouve pour ses voitures un taux d'accidents à déclarer à la police inférieur de 68 % à celui des conducteurs humains. Aucune étude de ce type n'est recensée ici pour les autres exploitants.
- Sur des tâches ou dans des logements nouveaux pour le robot, les fabricants annoncent souvent 40 à 60 % de réussite. Les résultats indépendants dépendent du test : chez RoboChallenge, sur de vrais robots, la première entrée atteint 30,67 % sur Table30 V2, et un modèle de langage généraliste atteint 70 % sur ZERO, un test de tâches inconnues.
- Les mains restent un point faible. Agility a choisi des pinces interchangeables parce que, selon elle, les mains à cinq doigts ne sont pas assez solides pour l'industrie et cassent quand le robot tombe.
- Environ 906 000 opérations da Vinci ont eu lieu en un trimestre, toutes conduites par un chirurgien.
- La plupart des robots que les gens possèdent chez eux sont des aspirateurs et des tondeuses. Aucune livraison de l'humanoïde NEO n'était annoncée au 28 décembre 2026.
- La Chine a fabriqué 94 % des aimants permanents frittés en 2024 et exige des licences d'exportation pour certains robots à pattes depuis le 29 décembre 2026.
- Les coûts publiés pour une heure de travail d'humanoïde sont des modèles, pas des mesures. Ils vont de 14 à 140 dollars, selon les heures, la productivité, la supervision et le choix d'acheter ou de louer le robot.
- L'alerte récente sur les jeunes travailleurs concerne l'IA générative dans les bureaux, pas les robots. L'ampleur de cet effet est débattue.

## Six choses que l'on appelle un déploiement

<picture><source media="(prefers-color-scheme: dark)" srcset="schemas/ladder-fr-dark.svg"><img src="schemas/ladder-fr-light.svg" alt="Six étapes : annoncé, commandé, livré, installé, en service, sans surveillance" width="100%"></picture>

## De quoi un robot est fait

<picture><source media="(prefers-color-scheme: dark)" srcset="schemas/stack-fr-dark.svg"><img src="schemas/stack-fr-light.svg" alt="Couches d'un robot, des moteurs aux modèles, avec la limite actuelle de chacune" width="100%"></picture>

## 2027, 2030, 2035

Trois énoncés par date, sur 49. L'[atlas](https://ismael-joffroy-chandoutis.github.io/robotics-atlas-2026/?lang=fr#horizons) donne les autres, avec les signaux à suivre et les faits derrière chacun.

| Date | Probable (au moins 70 %) | Possible (25 à 70 %) | Peu probable (moins de 25 %) |
|---|---|---|---|
| 2027 | Des robotaxis sans personne à bord dans davantage de villes américaines et chinoises, avec des rappels et des interdictions locales | Un modèle de robot dépasse 50 % de réussite sur RoboChallenge Table30 V2, contre 31 % fin 2026 | Tesla fabrique 20 000 Optimus par semaine ou 1X 100 000 NEO par an |
| 2030 | Plus de 130 000 humanoïdes livrés dans l'année | Plus de 750 000 humanoïdes livrés dans l'année, comme IDC s'y attend | 6 millions d'humanoïdes livrés dans l'année |
| 2035 | Les taxis sans conducteur sont ordinaires dans beaucoup de grandes villes américaines et chinoises | Entre 1 et 6 millions d'humanoïdes livrés dans l'année | 10 millions d'humanoïdes livrés dans l'année, la projection de Bank of America |

Ce sont des jugements, pas des mesures. Ils peuvent être faux, et le fichier garde assez de détails pour les vérifier plus tard.

## Les promesses passées

Sur 18 promesses d'entreprises de la liste dues avant la fin de 2026, 13 ont été manquées, 3 tenues en partie et 2 tenues, dont une selon la seule entreprise. Trois des 18 s'achèvent le 31 décembre et sont jugées au 29 décembre. La liste a été choisie à la main et penche vers les promesses célèbres : ce n'est pas un taux pour tout le secteur. Les institutions se trompent aussi : la prévision de l'IFR pour 2025, faite en 2022, était trop haute d'environ 14 %.

## Ce qu'il y a dedans

- [families/](families/README.fr.md) : une fiche par domaine, en français et en anglais, avec un court texte, ce qui peut arriver, les robots et tous les faits.
- `data/` : les mêmes données en JSON et en CSV. [SCHEMA.md](data/SCHEMA.md) donne le format (en anglais).
  - `facts` : 575 faits. `robots` : 101 machines. `demos` : 42 films et événements, avec la commande, la vitesse et le montage selon la source.
  - `track_record` : 33 prévisions passées et leur résultat. `horizons` : 49 énoncés sur l'avenir. `humanoid_forecasts` : les prévisions de ventes publiées.
- `docs/` : la page interactive, un seul fichier, sans dépendance.
- `scripts/` : le générateur de la page, des fiches et des CSV, et celui des figures.

## Comment lire

- Chaque fait porte la nature de sa preuve : vérifié dans une source primaire ou indépendante, dit par l'entreprise concernée, estimation, ou prévision. Un chiffre d'entreprise reste un chiffre d'entreprise.
- Livré, vendu, produit, commandé et prévu sont des choses différentes. Le texte garde le mot de la source.
- Pour les films, « autonome » est écrit avec celui qui le dit. Non précisé veut dire que la source ne le dit pas.
- Les entretiens sont tenus à part des études, avec l'intérêt de la personne qui parle.

## Limites

- Les films ont été étiquetés d'après le texte de leur page. Ils n'ont pas été analysés image par image.
- Plusieurs rapports de banques et d'analystes ne sont pas publics. Leurs chiffres ont été lus dans des résumés publiés ou dans la presse.
- Dans les sources lues, aucun fabricant d'humanoïdes ne publie de temps moyen entre pannes, et Tesla ne donne pas de nombre d'Optimus.
- Quand une page ne s'ouvrait pas, une copie publique ou une autre publication du même texte a été lue.
- Les chiffres venant de pays en guerre, ou d'entreprises qui lèvent des fonds, appellent plus de doute que les autres.
- Les robots spatiaux, sous-marins et de chantier ne sont couverts que par quelques faits.

Les corrections sont bienvenues en issue, avec une source datée.

## Reconstruire

```
python3 scripts/build_figures.py
python3 scripts/build_site.py
```

## Licence

Données et textes : [CC BY-SA 4.0](LICENSE). Code de `scripts/` : [MIT](LICENSE-CODE). Les citations appartiennent à leurs auteurs.

---

État vérifié au 29 décembre 2026.

Ismaël Joffroy Chandoutis, 2026. Textes sous licence [CC BY-SA 4.0](LICENSE).

Par [Ismaël Joffroy Chandoutis](https://ismaeljoffroychandoutis.com).
