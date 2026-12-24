"""Trois questions sur les masters d'informatique, à partir des chiffres de Mon Master."""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import MaxNLocator

BLEU, NOIR, GRIS = "#0B57D0", "#111111", "#5C5C5C"
SOURCE = "Mon Master, sessions 2024 à 2026, masters d'informatique, toute la France. Source : ministère de l'Enseignement supérieur."
plt.rcParams.update({
    "font.size": 11, "text.color": NOIR, "axes.labelcolor": GRIS, "axes.edgecolor": "#DDDDDD",
    "xtick.color": GRIS, "ytick.color": GRIS, "axes.spines.top": False, "axes.spines.right": False,
    "axes.titlesize": 13, "axes.titleweight": "bold", "axes.titlelocation": "left", "axes.titlepad": 14,
})


def charger(chemin="donnees/evolution_informatique.csv"):
    return pd.read_csv(chemin)


def indicateurs(d, zone="France", modalite=None):
    """Une ligne par année : places, candidatures et parts calculées."""
    d = d[d.zone == zone]
    if modalite:
        d = d[d.modalite == modalite]
    e = d.drop(columns=["zone", "modalite"]).groupby("session").sum()
    e["candidatures_par_place"] = e.candidatures / e.places
    e["retenus_meme_univ"] = e.classes_meme_univ / e.cand_meme_univ
    e["retenus_autre_univ"] = (e.classes - e.classes_meme_univ) / (e.candidatures - e.cand_meme_univ)
    e["femmes_candidatures"] = e.cand_femmes / e.candidatures
    e["femmes_admis"] = e.admises / e.admis
    return e


def courbes(e, series, fichier, titre, ylabel, ylim, etiquette):
    """Deux courbes, chacune nommée à son extrémité."""
    fig, axe = plt.subplots(figsize=(7.6, 4))
    for valeurs, nom, couleur in series:
        axe.plot(e.index, valeurs, color=couleur, lw=2, marker="o", ms=8, mec="white", mew=2, clip_on=False)
        axe.annotate(f"{nom}\n{etiquette(valeurs)}", (e.index[-1], valeurs.iloc[-1]), xytext=(12, 0),
                     textcoords="offset points", va="center")
    axe.set(xticks=e.index, ylim=ylim, ylabel=ylabel)
    axe.set_title(titre)
    axe.grid(axis="y", color="#EEEEEE", lw=1)
    axe.set_axisbelow(True)
    axe.yaxis.set_major_locator(MaxNLocator(nbins=9, integer=True, steps=[1, 2, 5, 10]))
    fig.text(0.01, 0.015, SOURCE, fontsize=7.5, color=GRIS)
    fig.subplots_adjust(left=0.1, right=0.78, top=0.88, bottom=0.17)
    fig.savefig(fichier, dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    d = charger()
    e = indicateurs(d)

    base = e.iloc[0]
    hausse = lambda v: f"+ {v.iloc[-1] - 100:.0f} %"
    courbes(e, [(100 * e.candidatures / base.candidatures, "Candidatures", BLEU), (100 * e.places / base.places, "Places", NOIR)],
            "images/evolution.png", "Les candidatures explosent, pas les places", "2024 = 100", (90, 180), hausse)

    part = lambda v: f"{v.iloc[-1]:.0f} % en {v.index[-1]}"
    courbes(e, [(100 * e.retenus_meme_univ, "Même université", BLEU), (100 * e.retenus_autre_univ, "Autre université", NOIR)],
            "images/origine.png", "Venir de la même université aide beaucoup", "Candidatures retenues (%)", (0, 70), part)
    courbes(e, [(100 * e.femmes_candidatures, "Des candidatures", BLEU), (100 * e.femmes_admis, "Des admis", NOIR)],
            "images/femmes.png", "La part des femmes monte, mais reste sous 30 %", "Part des femmes (%)", (15, 35), part)

    print(e[["formations", "places", "candidatures", "candidatures_par_place"]].round(1).to_string(), "\n")
    print((100 * e[["retenus_meme_univ", "retenus_autre_univ", "femmes_candidatures", "femmes_admis"]]).round(1).to_string(), "\n")
    for modalite in ["alternance", "initiale"]:
        m = indicateurs(d, modalite=modalite).iloc[-1]
        print(f"2026, {modalite} : {m.candidatures_par_place:.0f} candidatures par place, "
              f"{m.classes / m.candidatures:.0%} retenues, {m.admis / m.places:.0%} des places pourvues")
