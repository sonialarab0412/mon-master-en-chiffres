# Mon Master en chiffres

Combien de candidats pour une place en master d'informatique ? Est-ce plus facile si on vient déjà de la même université ? Ce projet répond avec les données ouvertes de Mon Master, publiées par le ministère de l'Enseignement supérieur.

## Les candidatures explosent, pas les places

![Évolution des candidatures et des places](images/evolution.png)

Entre 2024 et 2026, les candidatures passent de 121 053 à 204 913, et les places de 6 150 à 6 368. On est passé de 20 à 32 candidatures par place.

## Venir de la même université aide beaucoup

![Part des candidatures retenues selon l'origine](images/origine.png)

En 2026, une candidature sur deux est retenue quand l'étudiant est déjà dans l'université, contre une sur cinq sinon. L'écart se réduit un peu depuis 2024.

## La part des femmes monte, mais reste sous 30 %

![Part des femmes](images/femmes.png)

Les femmes déposent 29 % des candidatures en 2026, contre 26 % en 2024. Elles représentent 26 % des admis.

## En alternance, c'est le contrat qui bloque

| 2026 | Candidatures par place | Candidatures retenues | Places pourvues |
| --- | ---: | ---: | ---: |
| Formation initiale | 29 | 25 % | 94 % |
| Alternance | 44 | 22 % | 64 % |

Une place sur trois reste vide en alternance, alors que les candidats sont plus nombreux : pour confirmer, il faut avoir signé avec une entreprise.

## Lancer le projet

```bash
pip install -r requirements.txt
python telecharger.py     # reprend les derniers chiffres sur l'API du ministère
python analyser.py        # calcule et refait les graphiques
python -m pytest          # 5 tests
```

## Comment lire ces chiffres

- Le périmètre est le secteur « Informatique » du ministère. Les masters MIAGE ou d'électronique sont classés ailleurs.
- On compte des candidatures, pas des personnes : un étudiant en dépose plusieurs. Une partie de la hausse vient peut-être de là.
- « Retenue » veut dire classée par la formation, donc susceptible de recevoir une proposition. Ce n'est pas encore une admission.
- L'écart selon l'origine ne prouve pas un favoritisme : les étudiants de la maison choisissent sans doute mieux les parcours adaptés à leurs cours.

Données : [Mon Master 2024, 2025 et 2026](https://data.enseignementsup-recherche.gouv.fr/explore/dataset/fr-esr-mon_master/), Licence Ouverte 2.0, mises à jour le 24 novembre 2026.
