"""Récupère les chiffres de Mon Master sur l'API ouverte du ministère et met à jour donnees/evolution_informatique.csv."""

import csv
import json
import urllib.parse
import urllib.request

API = "https://data.enseignementsup-recherche.gouv.fr/api/explore/v2.1/catalog/datasets/fr-esr-mon_master/records"
# nom de notre colonne : colonne du ministère
COLONNES = {
    "places": "col",
    "candidatures": "n_can_pp",
    "cand_meme_univ": "n_can_etab_pp",
    "cand_femmes": "n_can_femme_pp",
    "classes": "n_clas_total",
    "classes_meme_univ": "n_clas_etab",
    "admis": "n_accept_total",
    "admises": "n_accept_femme_total",
}


def adresse(region=None, secteur="Informatique"):
    """URL qui additionne les formations par année, et sépare alternance et formation initiale."""
    filtre = f"secteur_disci_lib='{secteur}'"
    if region:
        filtre += f" and lieu_reg_acad_lib='{region}'"
    sommes = ",".join(f"sum({source}) as {nom}" for nom, source in COLONNES.items())
    parametres = {
        "select": f"count(*) as formations,{sommes}",
        "where": filtre,
        "group_by": "session,alternance",
        "limit": 50,
    }
    return API + "?" + urllib.parse.urlencode(parametres)


def lignes(reponse, zone):
    """Passe de la réponse JSON de l'API à des lignes de tableau."""
    return [
        {
            "zone": zone,
            "session": r["session"],
            "modalite": "alternance" if r["alternance"] == "1" else "initiale",
            "formations": r["formations"],
            **{nom: r[nom] for nom in COLONNES},
        }
        for r in reponse["results"]
    ]


if __name__ == "__main__":
    toutes = []
    for zone, region in [("France", None), ("Île-de-France", "Île-de-France")]:
        with urllib.request.urlopen(adresse(region), timeout=60) as r:
            toutes += lignes(json.load(r), zone)
    with open("donnees/evolution_informatique.csv", "w", newline="", encoding="utf-8") as f:
        ecrivain = csv.DictWriter(f, fieldnames=list(toutes[0]))
        ecrivain.writeheader()
        ecrivain.writerows(toutes)
    print(len(toutes), "lignes enregistrées")
