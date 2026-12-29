"""data/*.json -> docs/index.html, data/*.csv, families/*.md. Standard library only."""
import csv, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
load = lambda n: json.load(open(ROOT / "data" / f"{n}.json", encoding="utf-8"))
facts, robots, demos, track, horizons, spread, families = (load(n) for n in
    ("facts", "robots", "demos", "track_record", "horizons", "humanoid_forecasts", "families"))
UI = {
 "h_h": ("Now, 2027, 2030, 2035, 2040", "Aujourd'hui, 2027, 2030, 2035, 2040"),
 "h_p": ("Choose a date. Each statement about the future is a judgement built on the listed facts. Likely means at least 70%, possible 25% to 70%, unlikely less than 25%. Confidence says how solid the evidence is.",
         "Choisissez une date. Chaque énoncé sur l'avenir est un jugement fondé sur les faits listés. Probable veut dire au moins 70 %, possible 25 à 70 %, peu probable moins de 25 %. La confiance dit si les éléments sont solides."),
 "p_h": ("Past promises, checked", "Les promesses passées, vérifiées"),
 "p_p": ("Each line runs from the day of the promise to its date. The list was chosen by hand and is weighted toward famous promises: it does not measure how often the industry is wrong.",
         "Chaque ligne va du jour de la promesse à son échéance. La liste a été choisie à la main et penche vers les promesses célèbres : elle ne mesure pas la fréquence des erreurs du secteur."),
 "s_h": ("Humanoids per year: forecasts against 2025", "Humanoïdes par an : les prévisions face à 2025"),
 "s_p": ("Units a year, on a scale where each step multiplies by ten. For 2035, the highest forecast is about thirty times the lowest.",
         "Unités par an, sur une échelle où chaque pas multiplie par dix. Pour 2035, la prévision la plus haute vaut environ trente fois la plus basse."),
 "r_h": ("Robots", "Les robots"),
 "r_p": ("What each machine is, how far it has gone, its price and the deliveries that can be traced.", "Ce qu'est chaque machine, où elle en est, son prix et les livraisons que l'on peut retracer."),
 "d_h": ("Demonstrations", "Les démonstrations"),
 "d_p": ("How each film or event was controlled, at what speed it is shown and how it was edited, according to its source page. The films themselves were not analysed frame by frame. Undisclosed means that the source does not say. No entry documents a robot doing alone, on the spot, tasks freely chosen by an outside audience.",
         "Comment chaque film ou événement était commandé, à quelle vitesse il est montré et comment il est monté, d'après sa page source. Les films eux-mêmes n'ont pas été analysés image par image. Non précisé veut dire que la source ne le dit pas. Aucune entrée ne documente un robot faisant seul, sur le moment, des tâches choisies librement par un public extérieur."),
 "f_h": ("All the facts", "Tous les faits"),
 "f_p": ("Open a line to see the quote, the source and its date.", "Ouvrez une ligne pour voir la citation, la source et sa date."),
 "fam": ("Field", "Domaine"), "stage": ("Stage", "Stade"), "ctrl": ("Control", "Commande"), "search": ("Search", "Rechercher"),
 "status": ("Kind of evidence", "Nature de la preuve"), "table": ("Same data as text", "Les mêmes données en texte"), "all": ("All", "Tous"),
 "now": ("End of 2026", "Fin 2026"), "none": ("No key fact for this field. See the full list below.", "Pas de fait clé pour ce domaine. Voir la liste complète plus bas."),
 "none_h": ("No statement for this field at this date.", "Pas d'énoncé pour ce domaine à cette date."),
 "conf": ("Confidence:", "Confiance :"), "why": ("What would change this, and the facts behind it", "Ce qui changerait l'avis, et les faits derrière"),
 "signals": ("Signals to watch:", "Signaux à suivre :"), "source": ("source", "source"), "src_pred": ("Source of the promise", "Source de la promesse"),
 "src_out": ("Source of the outcome", "Source du résultat"), "price": ("Price", "Prix"), "deliv": ("Deliveries or fleet", "Livraisons ou parc"),
 "unk": ("not published", "non publié"), "video": ("video", "vidéo"), "more": ("Show more", "Afficher la suite"), "theme": ("Light or dark", "Clair ou sombre"),
 "lead": ("What robots really do at the end of 2026, what was promised, and what may come by 2027, 2030, 2035 and 2040.",
          "Ce que les robots font vraiment fin 2026, ce qui avait été promis, et ce qui peut arriver d'ici 2027, 2030, 2035 et 2040."),
 "asof": (f"State on 29 December 2026. {len(facts)} facts, each with a quote, a source and a date.", f"État au 29 décembre 2026. {len(facts)} faits, chacun avec une citation, une source et une date."),
 "foot": ("Quotes stay in their original language. Most sources were reopened to look for the quote; pages behind a paywall were read through another published copy or replaced.",
          "Les citations restent dans leur langue d'origine. La plupart des sources ont été rouvertes pour y chercher la citation ; les pages payantes ont été lues par une autre copie publiée ou remplacées."),
 "n_horizons": ("Dates", "Échéances"), "n_promises": ("Promises", "Promesses"), "n_robots": ("Robots", "Robots"), "n_demos": ("Demonstrations", "Démonstrations"), "n_facts": ("Facts", "Faits"),
 "st_verified": ("Checked in a primary or independent source", "Vérifié dans une source primaire ou indépendante"), "st_company_claim": ("Stated by the company or party concerned", "Dit par l'entreprise ou la partie concernée"),
 "st_estimate": ("Estimate or opinion", "Estimation ou opinion"), "st_forecast": ("Forecast", "Prévision"),
 "lv_likely": ("Likely", "Probable"), "lv_possible": ("Possible", "Possible"), "lv_unlikely": ("Unlikely", "Peu probable"),
 "c_high": ("high", "forte"), "c_medium": ("medium", "moyenne"), "c_low": ("low", "faible"),
 "o_met": ("Met", "Tenue"), "o_partly": ("Partly met", "Tenue en partie"), "o_missed": ("Missed", "Manquée"), "o_too_early": ("Too early", "Trop tôt"),
 "k_company": ("Companies", "Entreprises"), "k_analyst": ("Analysts", "Analystes"), "k_expert": ("Experts", "Experts"), "k_institution": ("Institutions", "Institutions"),
 "sg_production": ("In production", "En production"), "sg_limited_deployment": ("Limited deployment", "Déploiement limité"), "sg_pilot": ("Pilot", "Essai pilote"),
 "sg_prototype": ("Prototype", "Prototype"), "sg_announced": ("Announced", "Annoncé"), "sg_discontinued": ("Stopped", "Arrêté"),
 "ct_autonomous_independently_observed": ("Autonomous, seen by a third party", "Autonome, constaté par un tiers"), "ct_autonomous_claimed": ("Autonomous according to the maker", "Autonome selon le fabricant"),
 "ct_mixed": ("Partly remote controlled", "En partie téléopéré"), "ct_teleoperated": ("Remote controlled", "Téléopéré"), "ct_preprogrammed": ("Pre-programmed", "Préprogrammé"), "ct_undisclosed": ("Control not stated", "Commande non précisée"),
 "sp_1x_stated": ("Real speed, stated", "Vitesse réelle, annoncée"), "sp_accelerated_stated": ("Speeded up, stated", "Accéléré, annoncé"), "sp_undisclosed": ("Speed not stated", "Vitesse non précisée"),
 "ed_single_take_stated": ("Single take, stated", "Plan unique, annoncé"), "ed_edited": ("Edited", "Monté"), "ed_undisclosed": ("Editing not stated", "Montage non précisé"),
}
ids = {f["id"]: f for f in facts}
def pick(*words):
    hit = [f for f in facts if all(w in f["claim_en"] for w in words)]
    assert len(hit) == 1, (words, [h["id"] for h in hit]); return hit[0]["id"]
TILES = [
 ("603,307", "603 307", "industrial robots installed in 2025", "robots industriels installés en 2025", pick("installed 603,307")),
 ("25,000", "25 000", "humanoids shipped in the first half of 2026, nearly, says IDC", "humanoïdes livrés au premier semestre 2026, à peu près, selon IDC", pick("IDC counted nearly 25,000 humanoid")),
 ("925,000", "925 000", "Waymo rides in one week of December 2026, says the company", "courses Waymo en une semaine de décembre 2026, selon l'entreprise", pick("925,000 rides")),
 ("30.67%", "30,67 %", "success of the first model on RoboChallenge Table30 V2, real robots", "de réussite pour le premier modèle de RoboChallenge Table30 V2, robots réels", pick("Table30 V2", "my16")),
 ("0.3%", "0,3 %", "of US work where robots are cheaper than people, in a study by Anthropic", "du travail américain où un robot coûte moins cher qu'une personne, selon une étude d'Anthropic", pick("only 0.3% of work")),
]
LV = {"likely": 0, "possible": 1, "unlikely": 2}
spread.sort(key=lambda s: (not s.get("realised"), s["year"], s["low"]))
D = {"ui": {k: {"en": a, "fr": b} for k, (a, b) in UI.items()}, "families": {f["id"]: {"en": f["name_en"], "fr": f["name_fr"], "sen": f["summary_en"], "sfr": f["summary_fr"], "nen": f["note_en"], "nfr": f["note_fr"]} for f in families},
     "facts": facts, "robots": robots, "demos": demos, "track_record": track, "horizons": horizons, "spread": spread, "spread_axis": [5000, 15000000],
     "tiles": [{"value_en": a, "value_fr": b, "label_en": c, "label_fr": d, "fact": f} for a, b, c, d, f in TILES]}
known = {f["id"] for f in families}
for name in ("facts", "robots", "demos", "horizons"):
    assert all(r["family"] in known for r in D[name]), name
assert all(b in ids for h in horizons for b in h["basis"])
html = (ROOT / "scripts/template.html").read_text(encoding="utf-8")
(ROOT / "docs").mkdir(exist_ok=True)
(ROOT / "docs/index.html").write_text(html.replace("__DATA__", json.dumps(D, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")), encoding="utf-8")
for n in ("facts", "robots", "demos", "track_record", "horizons", "humanoid_forecasts"):
    rows = load(n)
    with open(ROOT / "data" / f"{n}.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, list(dict.fromkeys(k for r in rows for k in r)), extrasaction="ignore"); w.writeheader()
        for r in rows: w.writerow({k: " ".join(v) if isinstance(v, list) else v for k, v in r.items()})
esc = lambda s: str(s or "").replace("|", "\\|").replace("\n", " ")
(ROOT / "families").mkdir(exist_ok=True)
for L, i in (("en", 0), ("fr", 1)):
    t = lambda k: UI[k][i]
    colon = ":" if L == "en" else " :"
    index = []
    for f in families:
        fid, slug = f["id"], f["id"].replace("_", "-")
        name = f"{slug}.md" if L == "en" else f"{slug}.fr.md"
        o = [f"[English]({slug}.md) · [Français]({slug}.fr.md) · [{'Index' if L == 'en' else 'Sommaire'}](README{'' if L == 'en' else '.fr'}.md)", "", f"# {f['name_' + L]}", "", f["summary_" + L], ""] + ([f["note_" + L], ""] if f["note_" + L] else [])
        hs = sorted((h for h in horizons if h["family"] == fid), key=lambda h: (h["year"], LV[h["level"]]))
        if hs:
            o += ["## " + ("What may come" if L == "en" else "Ce qui peut arriver"), ""]
            o += [f"- **{h['year']}, {t('lv_' + h['level']).lower()}** ({t('conf').rstrip(' :').lower()}{colon} {t('c_' + h['confidence'])}). {h['statement_' + L]} {t('signals')} {h['signals_' + L]}" for h in hs] + [""]
        rs = [r for r in robots if r["family"] == fid]
        if rs:
            o += ["## Robots", "", "| " + " | ".join(("Robot", "Maker" if L == "en" else "Fabricant", t("stage"), t("price"), t("deliv"), "Source")) + " |", "|---|---|---|---|---|---|"]
            for r in rs:
                p, d = (r["price"], r["deliveries"]) if L == "en" else (r["price_fr"], r["deliveries_fr"])
                o.append(f"| {esc(r['name_fr'] if L == 'fr' else r['name'])} | {esc(r['maker'])} | {t('sg_' + r['stage'])} | {esc(p) or t('unk')} | {esc(d) or t('unk')} | [{r['source_date'] or 'link'}]({r['source_url']}) |")
            o.append("")
        o += ["## " + ("Facts" if L == "en" else "Faits"), ""]
        for x in (x for x in facts if x["family"] == fid):
            o.append(f"- {x['claim_' + L]} ({t('st_' + x['status']).lower()}, [{esc(x['source_title']).replace('[', '(').replace(']', ')')}]({x['source_url']}), {x['source_date']})")
        (ROOT / "families" / name).write_text("\n".join(o) + "\n", encoding="utf-8")
        index.append(f"- [{f['name_' + L]}]({name}): {sum(x['family'] == fid for x in facts)} facts" if L == "en" else f"- [{f['name_' + L]}]({name}) : {sum(x['family'] == fid for x in facts)} faits")
    head = ("[English](README.md) · [Français](README.fr.md)", "", "# Fields" if L == "en" else "# Domaines", "")
    (ROOT / "families" / ("README.md" if L == "en" else "README.fr.md")).write_text("\n".join([*head, *index]) + "\n", encoding="utf-8")
print("ok", len(facts), len(robots), len(demos), len(track), len(horizons), (ROOT / "docs/index.html").stat().st_size)
