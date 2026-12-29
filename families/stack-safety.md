[English](stack-safety.md) · [Français](stack-safety.fr.md) · [Index](README.md)

# Safety and security

Fixed robots have mature standards. Legged machines that fall when power is cut do not: ISO 25785-1 is still being written. Researchers have published flaws that gave full control of several Unitree robots; the company said in September 2025 that most of the fixes were done.

## What may come

- **2027, possible** (confidence: medium). ISO 25785-1, the standard for industrial robots that must balance to stay upright, is published. Signals to watch: the draft reaching the enquiry stage (40) before summer.
- **2035, possible** (confidence: medium). Legged robots work close to people without fences under published standards. Signals to watch: public accident data by type of robot.

## Facts

- ISO 10218-1:2025 (industrial robots) and 10218-2:2025 (robot applications and cells) were published in February 2025. (checked in a primary or independent source, [ISO 10218-2:2025 catalogue page](https://www.iso.org/standard/73934.html), 2025-02)
- ISO 25785-1, the safety standard for industrial mobile robots that need active control to stay upright (legged or balancing), is still a committee draft (stage 30.60), not a published standard. (checked in a primary or independent source, [ISO/CD 25785-1 catalogue page](https://www.iso.org/standard/91469.html), 2026-07-08)
- The second edition of ISO 13482 (service robot safety) entered the publication stage (60.00) on 11 November 2026; the catalogue copy consulted on 29 December 2026 still listed it as under publication, not published. (checked in a primary or independent source, [Genorma, ISO 13482 catalogue entry](https://genorma.com/en/standards/iso-13482/amp), 2026-11-11)
- OSHA has no specific standard for the robotics industry. (checked in a primary or independent source, [OSHA, Robotics overview](https://www.osha.gov/robotics), 2026)
- In OSHA's 2024 injury narratives from US manufacturing, 550 incidents involved robots, 2% of them leading to inpatient hospitalisation. (checked in a primary or independent source, [OSHA, 2024 Annual Report of Injuries and Illnesses](https://www.osha.gov/sites/default/files/OSHA_2024_Work-Related_Injury_and_Illness_Summary.pdf), 2026-02-26)
- A peer-reviewed study found 41 robot-related work deaths in the US from 1992 to 2017, 83% of them involving stationary robots. (checked in a primary or independent source, [Layne, Robot-related fatalities at work in the United States, American Journal of Industrial Medicine](https://onlinelibrary.wiley.com/doi/10.1002/ajim.23470), 2023-02-27)
- In September 2025 researchers disclosed a Bluetooth flaw that gave full control of several Unitree robots (Go2, B2, G1, H1) and that, they said, could spread from one robot to the next. On 29 September 2025 Unitree said it had completed most of the fixes and would roll them out. (checked in a primary or independent source, [Exploit Allows for Takeover of Fleets of Unitree Robots](https://spectrum.ieee.org/unitree-robot-exploit), 2025-09-25)
- In August 2026 a public vulnerability record (CVE-2026-76639) described a flaw that lets an attacker on a nearby network run any command on a Unitree G1 EDU humanoid with firmware up to version 1.5.2 without logging in. (checked in a primary or independent source, [CVE-2026-76639 (INCIBE-CERT)](https://www.incibe.es/en/incibe-cert/early-warning/vulnerabilities/cve-2026-76639), 2026-08-27)
- The security company Alias Robotics reported in a 2025 preprint that the Unitree G1 humanoid sent sensor and status data to two remote servers every 300 seconds without telling its operator. (checked in a primary or independent source, [Cybersecurity AI: Humanoid Robots as Attack Vectors](https://arxiv.org/html/2509.14139v2), 2025-09)
