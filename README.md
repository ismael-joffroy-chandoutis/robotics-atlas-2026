<picture><source media="(prefers-color-scheme: dark)" srcset="banner.svg"><img src="banner-light.svg" alt="Robotics Atlas 2026" width="100%"></picture>

[English](README.md) · [Français](README.fr.md)

# Robotics Atlas 2026

[Open the interactive atlas](https://ismael-joffroy-chandoutis.github.io/robotics-atlas-2026/): one page, readable on a phone, in English and French.

What robots really do at the end of 2026, what had been promised, and what may come by 2027, 2030, 2035 and 2040. It covers factories, warehouses, humanoids, quadrupeds, hands, drones, vehicles, surgery and care, farming, the home, defence, soft robotics, research and open source, then the models, data, parts, safety, money, jobs and rules behind them. A short part concerns cinema and art. Every fact has a quote, a source and a date.

<img src="monde.jpg" alt="A person among high shelves of archives, at night, lit by an old screen" width="100%">

## The state of things in ten lines

- Factories installed 603,307 industrial robots in 2025, about 59% of them in China. This is the part of robotics that works at scale.
- Nearly 25,000 humanoids were shipped in the first half of 2026, according to IDC. The IFR says most of their current applications remain specialized and often need remote operation by a person.
- Robotaxis are the clearest success of autonomy. Waymo says it gave more than 925,000 rides in one week of December 2026, and an independent study of four cities finds that its cars have a police-reportable crash rate 68% lower than human drivers. No such study is listed here for the other operators.
- On tasks or homes new to the robot, makers often report 40% to 60% success. Independent results depend on the test: on RoboChallenge, with real robots, the first entry reaches 30.67% on Table30 V2, and a general language model reaches 70% on ZERO, a test of unseen tasks.
- Hands remain a weak part. Agility chose swappable grippers because, it says, five-finger hands are not durable enough for industrial work and break when the robot falls.
- About 906,000 da Vinci operations took place in one quarter, all with a surgeon in control.
- Most robots that people own at home are vacuum cleaners and mowers. No delivery of the NEO humanoid had been announced by 28 December 2026.
- China made 94% of sintered permanent magnets in 2024 and has required export licences for some legged robots since 29 December 2026.
- Published costs for an hour of humanoid work are models, not measurements. They range from 14 to 140 dollars, depending on hours, productivity, supervision, and whether the robot is bought or rented.
- The recent alarm about young workers concerns generative AI in offices, not robots. The size of that effect is debated.

## Six things that get called a deployment

<picture><source media="(prefers-color-scheme: dark)" srcset="schemas/ladder-en-dark.svg"><img src="schemas/ladder-en-light.svg" alt="Six steps: announced, ordered, shipped, installed, in operation, without supervision" width="100%"></picture>

## What a robot is made of

<picture><source media="(prefers-color-scheme: dark)" srcset="schemas/stack-en-dark.svg"><img src="schemas/stack-en-light.svg" alt="Layers of a robot, from motors to models, with the present limit of each layer" width="100%"></picture>

## 2027, 2030, 2035

Three statements per date, out of 49. The [atlas](https://ismael-joffroy-chandoutis.github.io/robotics-atlas-2026/#horizons) gives the others, with the signals to watch and the facts behind each one.

| Date | Likely (at least 70%) | Possible (25% to 70%) | Unlikely (less than 25%) |
|---|---|---|---|
| 2027 | Robotaxis with nobody on board in more US and Chinese cities, with recalls and local bans | A robot model passes 50% success on RoboChallenge Table30 V2, against 31% at the end of 2026 | Tesla makes 20,000 Optimus a week or 1X 100,000 NEO a year |
| 2030 | More than 130,000 humanoids shipped in the year | More than 750,000 humanoids shipped in the year, as IDC expects | 6 million humanoids shipped in the year |
| 2035 | Driverless taxis are ordinary in many large US and Chinese cities | Between 1 and 6 million humanoids shipped in the year | 10 million humanoids shipped in the year, the Bank of America projection |

These are judgements, not measurements. They can be wrong, and the file keeps enough detail to check them later.

## Past promises

Of 18 company promises in the list due by the end of 2026, 13 were missed, 3 were partly met and 2 were met, one of them according to the company alone. Three of the 18 end on 31 December and are judged on 29 December. The list was chosen by hand and leans toward famous promises, so this is not a rate for the whole industry. Institutions such as the IFR miss too: its 2025 forecast, made in 2022, was about 14% too high.

## What is inside

- [families/](families/README.md): one sheet per field, in English and French, with a short text, what may come, the robots and every fact.
- `data/`: the same data in JSON and CSV. [SCHEMA.md](data/SCHEMA.md) gives the format.
  - `facts`: 575 facts. `robots`: 101 machines. `demos`: 42 films and events, with control, speed and editing as stated by the source.
  - `track_record`: 33 past predictions and their outcome. `horizons`: 49 statements about the future. `humanoid_forecasts`: published sales forecasts.
- `docs/`: the interactive page, one file, no dependency.
- `scripts/`: the builder of the page, sheets and CSV files, and the builder of the figures.

## How to read it

- Each fact has a kind of evidence: checked in a primary or independent source, stated by the company concerned, estimate, or forecast. A company figure stays a company figure.
- Shipped, sold, produced, ordered and planned are different things. The text keeps the word used by the source.
- For films, "autonomous" is written with who says it. Undisclosed means the source does not say.
- Interviews are kept apart from studies, with the interest of the speaker.

## Limits

- The films were labelled from the text of their pages. They were not analysed frame by frame.
- Several bank and analyst reports are not public. Their figures were read in published summaries or in the press.
- Among the sources read, no humanoid maker publishes a mean time between failures, and Tesla gives no Optimus count.
- When a page could not be opened, a public copy or another publication of the same text was read.
- Figures from countries at war, and from companies raising money, deserve more doubt than the others.
- Space, underwater and building robots are covered by a few facts only.

Corrections are welcome as an issue, with a dated source.

## Rebuild

```
python3 scripts/build_figures.py
python3 scripts/build_site.py
```

## License

Data and texts: [CC BY-SA 4.0](LICENSE). Code in `scripts/`: [MIT](LICENSE-CODE). Quotes belong to their authors.

---

State checked on 29 December 2026.

Ismaël Joffroy Chandoutis, 2026. Texts under [CC BY-SA 4.0](LICENSE).

By [Ismaël Joffroy Chandoutis](https://ismaeljoffroychandoutis.com).
