#!/usr/bin/env python3
"""Draws the banners and the two diagrams (light, dark, EN, FR). No dependency."""
import pathlib
from html import escape as E
R = pathlib.Path(__file__).resolve().parent.parent
F = 'font-family="Helvetica Neue, Helvetica, Arial, sans-serif"'
def banner(name, bg, fg, sub, ln):
    (R/name).write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 400" width="1280" height="400" role="img" aria-label="Robotics Atlas 2026">
  <rect width="1280" height="400" fill="{bg}"/>
  <g fill="none" stroke="{ln}" stroke-width="1.25" stroke-linecap="round" stroke-linejoin="round">
    <path d="M860 332 H1220"/><path d="M905 332 V312 H985 V332"/><path d="M925 312 L932 272 H958 L965 312"/>
    <circle cx="945" cy="256" r="18"/><circle cx="945" cy="256" r="7"/>
    <path d="M932 243 L992 128 M960 268 L1020 144"/>
    <circle cx="1006" cy="134" r="16"/>
    <path d="M1018 122 L1126 142 M1014 149 L1120 164"/>
    <circle cx="1126" cy="153" r="11"/>
    <path d="M1119 163 V196 M1133 163 V196 M1108 196 H1144"/><path d="M1108 196 V214 L1114 226 M1144 196 V214 L1138 226"/>
    <rect x="1108" y="296" width="36" height="36"/><path d="M1126 234 V288" stroke-dasharray="3 5"/>
    <path d="M1160 153 A 220 220 0 0 1 1172 290" stroke-dasharray="3 5"/>
  </g>
  <circle cx="1006" cy="134" r="4" fill="#FF4400"/>
  <text x="96" y="196" {F} font-weight="300" font-size="60" letter-spacing="0.5" fill="{fg}">Robotics Atlas 2026</text>
  <text x="98" y="240" {F} font-weight="300" font-size="21" letter-spacing="0.3" fill="{sub}">What runs, what was promised, what may come by 2040</text>
</svg>
''')
banner("banner.svg", "#0B0B0C", "#EDEAE3", "#8F8B84", "#5A5A5E")
banner("banner-light.svg", "#F2EFE9", "#141414", "#6E6A62", "#A79F90")

LADDER = {"en": ("Six different things that get called a deployment",
  [("Announced","a date or a target in a press release"),("Ordered","a contract or a letter of intent, often conditional"),("Shipped","a unit left the factory, including to affiliates and labs"),("Installed","on a site, often as a paid pilot"),("In operation","does a task every day, with a person nearby or not"),("Without supervision","no operator, no remote help, and a published failure rate")],
  "The atlas keeps the word used by each source."),
 "fr": ("Six choses différentes que l'on appelle un déploiement",
  [("Annoncé","une date ou un objectif dans un communiqué"),("Commandé","un contrat ou une lettre d'intention, souvent sous conditions"),("Livré","une unité sortie d'usine, y compris vers des filiales et des labos"),("Installé","sur un site, souvent en pilote payé"),("En service","fait une tâche chaque jour, avec ou sans personne à côté"),("Sans supervision","ni opérateur ni aide à distance, et un taux d'échec publié")],
  "L'atlas garde le mot employé par chaque source.")}
STACK = {"en": ("The parts of a robot, and what limits each one",
  [("Task","Useful work at a known cost and failure rate","reliability over long runs"),("Model","Vision, language and action policy, world model","new objects and places"),("Data","Teleoperation, human video, simulation","hours of real contact data"),("Computing","On-board module, network as a complement","power and delay"),("Sensing","Cameras, lidar, force, touch","touch: wear and calibration"),("Actuation","Motors, reducers, screws, hands","hands: life and price"),("Energy","Battery and charging","running time between charges"),("Safety","Standards, stop functions, speed and force limits","robots that must balance to stay up")],
  ("Layer","What it contains","Main limit at the end of 2026")),
 "fr": ("Les couches d'un robot, et ce qui limite chacune",
  [("Tâche","Un travail utile, à coût et taux d'échec connus","fiabilité sur la durée"),("Modèle","Politique vision, langage et action, modèle du monde","objets et lieux nouveaux"),("Données","Téléopération, vidéo humaine, simulation","heures de contact réel"),("Calcul","Module embarqué, réseau en complément","puissance et délai"),("Perception","Caméras, lidar, force, toucher","toucher : usure et étalonnage"),("Action","Moteurs, réducteurs, vis, mains","mains : durée de vie et prix"),("Énergie","Batterie et recharge","autonomie entre deux charges"),("Sûreté","Normes, arrêts, limites de vitesse et de force","robots qui doivent tenir en équilibre")],
  ("Couche","Ce qu'elle contient","Limite principale fin 2026"))}
TH = {"light": ("#F2EFE9","#141414","#5F5B54","#C9C4BA","#c2410c"), "dark": ("#0B0B0C","#EDEAE3","#A7A299","#3A3A3C","#ff8a4c")}
def t(x,y,s,c,z=16,w=400,a="start"): return f'<text x="{x}" y="{y}" {F} font-size="{z}" font-weight="{w}" fill="{c}" text-anchor="{a}">{E(s)}</text>'
for lang in ("en","fr"):
    for th,(bg,fg,mu,ln,ac) in TH.items():
        ti,rows,foot = LADDER[lang]; o=[t(40,52,ti,fg,24,300)]
        for i,(a,b) in enumerate(rows):
            x=40+i*28; y=88+i*56; last=i==len(rows)-1
            o.append(f'<rect x="{x}" y="{y}" width="{960-2*x+x}" height="46" fill="none" stroke="{ac if last else ln}" stroke-width="{2 if last else 1.25}"/>')
            o.append(t(x+16,y+29,a,fg,17,500)); o.append(t(x+216,y+29,b,mu,15))
        o.append(t(40,452,foot,mu,15))
        (R/f"schemas/ladder-{lang}-{th}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 480" role="img" aria-label="{E(ti)}"><rect width="1000" height="480" fill="{bg}"/>{"".join(o)}</svg>\n')
        ti,rows,hd = STACK[lang]; o=[t(40,52,ti,fg,24,300)]+[t(x,88,h,mu,14) for x,h in zip((40,190,640),hd)]
        for i,(a,b,c) in enumerate(rows):
            y=104+i*44
            o.append(f'<line x1="40" x2="960" y1="{y}" y2="{y}" stroke="{ln}"/>'); o.append(t(40,y+28,a,fg,17,500)); o.append(t(190,y+28,b,mu,15))
            o.append(f'<circle cx="630" cy="{y+23}" r="3.5" fill="{ac}"/>'); o.append(t(642,y+28,c,fg,15))
        (R/f"schemas/stack-{lang}-{th}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 480" role="img" aria-label="{E(ti)}"><rect width="1000" height="480" fill="{bg}"/>{"".join(o)}</svg>\n')
