import sys
from pathlib import Path

RACINE = Path(__file__).parents[1]
sys.path.insert(0, str(RACINE))
from analyser import charger, indicateurs
from telecharger import COLONNES, adresse, lignes

DONNEES = charger(RACINE / "donnees" / "evolution_informatique.csv")


def test_douze_lignes_deux_zones_trois_annees():
    assert len(DONNEES) == 12 and set(DONNEES.zone) == {"France", "Île-de-France"} and set(DONNEES.session) == {2024, 2025, 2026}


def test_les_parties_ne_depassent_pas_le_total():
    d = DONNEES
    for partie, total in [("cand_meme_univ", "candidatures"), ("cand_femmes", "candidatures"), ("classes_meme_univ", "classes"),
                          ("classes", "candidatures"), ("admises", "admis"), ("admis", "classes")]:
        assert (d[partie] <= d[total]).all()


def test_l_ile_de_france_est_dans_la_france():
    f, i = indicateurs(DONNEES), indicateurs(DONNEES, "Île-de-France")
    assert (i.candidatures < f.candidatures).all()


def test_taux_calcules_a_la_main():
    e = indicateurs(DONNEES).loc[2026]
    assert e.candidatures == 140075 + 64838
    assert abs(e.retenus_meme_univ - (8123 + 1960) / (15425 + 4250)) < 1e-9


def test_lecture_de_la_reponse_de_l_api():
    ligne = {"session": "2026", "alternance": "1", "formations": 2, **{nom: 1 for nom in COLONNES}}
    assert lignes({"results": [ligne]}, "France")[0]["modalite"] == "alternance"
    assert "group_by=session%2Calternance" in adresse()
