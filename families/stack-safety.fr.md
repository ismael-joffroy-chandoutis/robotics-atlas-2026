[English](stack-safety.md) · [Français](stack-safety.fr.md) · [Sommaire](README.fr.md)

# Sûreté et sécurité informatique

Les robots fixes ont des normes mûres. Les machines à pattes, qui tombent si l'on coupe le courant, n'en ont pas : ISO 25785-1 est encore en cours d'écriture. Des chercheurs ont publié des failles qui donnaient le contrôle complet de plusieurs robots Unitree ; l'entreprise a dit en septembre 2025 que la plupart des corrections étaient faites.

## Ce qui peut arriver

- **2027, possible** (confiance : moyenne). La norme ISO 25785-1, pour les robots industriels qui doivent s'équilibrer pour rester debout, est publiée. Signaux à suivre : le projet qui passe au stade enquête (40) avant l'été.
- **2035, possible** (confiance : moyenne). Des robots à jambes travaillent près de personnes sans barrière, selon des normes publiées. Signaux à suivre : des données publiques d'accidents par type de robot.

## Faits

- Les normes ISO 10218-1:2025 (robots industriels) et 10218-2:2025 (applications et cellules robotisées) ont été publiées en février 2025. (vérifié dans une source primaire ou indépendante, [ISO 10218-2:2025 catalogue page](https://www.iso.org/standard/73934.html), 2025-02)
- L'ISO 25785-1, norme de sécurité des robots mobiles industriels qui ont besoin d'un contrôle actif pour tenir debout (à pattes ou à équilibrage), n'est encore qu'un projet de comité (stade 30.60), pas une norme publiée. (vérifié dans une source primaire ou indépendante, [ISO/CD 25785-1 catalogue page](https://www.iso.org/standard/91469.html), 2026-07-08)
- La deuxième édition de l'ISO 13482 (sécurité des robots de service) est entrée au stade de publication (60.00) le 11 novembre 2026 ; la copie du catalogue consultée le 29 décembre 2026 la donnait encore en cours de publication, et non publiée. (vérifié dans une source primaire ou indépendante, [Genorma, ISO 13482 catalogue entry](https://genorma.com/en/standards/iso-13482/amp), 2026-11-11)
- L'OSHA n'a aucune norme propre à la robotique. (vérifié dans une source primaire ou indépendante, [OSHA, Robotics overview](https://www.osha.gov/robotics), 2026)
- Dans les récits d'accidents 2024 de l'industrie manufacturière américaine transmis à l'OSHA, 550 incidents impliquaient des robots, dont 2 % avec hospitalisation. (vérifié dans une source primaire ou indépendante, [OSHA, 2024 Annual Report of Injuries and Illnesses](https://www.osha.gov/sites/default/files/OSHA_2024_Work-Related_Injury_and_Illness_Summary.pdf), 2026-02-26)
- Une étude évaluée par les pairs a recensé 41 morts au travail liées à des robots aux États-Unis de 1992 à 2017, dont 83 % avec des robots fixes. (vérifié dans une source primaire ou indépendante, [Layne, Robot-related fatalities at work in the United States, American Journal of Industrial Medicine](https://onlinelibrary.wiley.com/doi/10.1002/ajim.23470), 2023-02-27)
- En septembre 2025, des chercheurs ont révélé une faille Bluetooth qui donnait le contrôle complet de plusieurs robots Unitree (Go2, B2, G1, H1) et qui, selon eux, pouvait se propager d'un robot à l'autre. Le 29 septembre 2025, Unitree a dit avoir terminé la plupart des corrections et vouloir les diffuser. (vérifié dans une source primaire ou indépendante, [Exploit Allows for Takeover of Fleets of Unitree Robots](https://spectrum.ieee.org/unitree-robot-exploit), 2025-09-25)
- En août 2026, une fiche publique de vulnérabilité (CVE-2026-76639) a décrit une faille qui permet à un attaquant présent sur un réseau voisin d'exécuter toute commande sur un humanoïde Unitree G1 EDU, dont le micrologiciel va jusqu'à la version 1.5.2, sans s'identifier. (vérifié dans une source primaire ou indépendante, [CVE-2026-76639 (INCIBE-CERT)](https://www.incibe.es/en/incibe-cert/early-warning/vulnerabilities/cve-2026-76639), 2026-08-27)
- La société de sécurité Alias Robotics a rapporté dans une prépublication de 2025 que l'humanoïde Unitree G1 envoyait des données de capteurs et d'état à deux serveurs distants toutes les 300 secondes sans en avertir l'opérateur. (vérifié dans une source primaire ou indépendante, [Cybersecurity AI: Humanoid Robots as Attack Vectors](https://arxiv.org/html/2509.14139v2), 2025-09)
