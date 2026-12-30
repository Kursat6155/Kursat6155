<p align="center">
  <img src="assets/header.svg" alt="Kürşat Deniz — Energy · AI · Mathematics" width="100%" />
</p>

<p align="center">
  <b>I build at the intersection of energy systems, AI and mathematics education</b> — turning engineering depth into tools people actually use.
</p>

<p align="center">
  <a href="https://kursatdeniz.me"><img src="https://img.shields.io/badge/Website-kursatdeniz.me-E8803F?style=flat-square&logo=googlechrome&logoColor=0A0D11" alt="Website" /></a>
  <a href="https://www.linkedin.com/in/kursat-deniz34"><img src="https://img.shields.io/badge/LinkedIn-kursat--deniz34-3FA7E8?style=flat-square&logo=linkedin&logoColor=0A0D11" alt="LinkedIn" /></a>
  <img src="https://img.shields.io/badge/Genova-Italy-0A0D11?style=flat-square&logo=googlemaps&logoColor=E8803F" alt="Genova, Italy" />
</p>

---

I publish open projects on energy, AI and applied mathematics, and a short engineering problem every week. **Follow me here on GitHub** if you want to see the next one.

---

## Engineering projects

Open code with tests, stated assumptions and results you can reproduce.

<table>
  <tr>
    <td valign="top" width="50%">
      <a href="https://github.com/Kursat6155/grid-operator-sim"><img src="https://raw.githubusercontent.com/Kursat6155/grid-operator-sim/main/docs/img/frequency_validation.png" alt="Simulated and recorded grid frequency for two 2019 events in Great Britain" width="100%" /></a><br/>
      <b>What does it take to keep a power grid alive?</b><br/>
      Frequency, adequacy, cascading failures and operator decisions, checked against two recorded 2019 events in Great Britain. New: the overvoltage cascade of 28 April 2025. Listed in <a href="https://github.com/ps-wiki/best-of-ps">best-of-ps</a>.<br/>
      <a href="https://github.com/Kursat6155/grid-operator-sim"><b>grid-operator-sim</b></a> <a href="https://github.com/Kursat6155/grid-operator-sim/actions/workflows/ci.yml"><img src="https://github.com/Kursat6155/grid-operator-sim/actions/workflows/ci.yml/badge.svg" alt="CI" /></a>
    </td>
    <td valign="top" width="50%">
      <a href="https://github.com/Kursat6155/microgrid-energy-manager"><img src="https://raw.githubusercontent.com/Kursat6155/microgrid-energy-manager/main/docs/img/cost_gap_to_lower_bound.png" alt="Cost gap to the lower bound for rules, optimisation and reinforcement learning" width="100%" /></a><br/>
      <b>Does reinforcement learning beat a simple rule?</b><br/>
      Not here. On one unseen year, a tuned rule costs 2.4% more than a rigorous lower bound, rolling optimisation 1.5% and a Double DQN 11.3%.<br/>
      <a href="https://github.com/Kursat6155/microgrid-energy-manager"><b>microgrid-energy-manager</b></a> <a href="https://github.com/Kursat6155/microgrid-energy-manager/actions/workflows/ci.yml"><img src="https://github.com/Kursat6155/microgrid-energy-manager/actions/workflows/ci.yml/badge.svg" alt="CI" /></a>
    </td>
  </tr>
  <tr>
    <td valign="top" width="50%">
      <a href="https://github.com/Kursat6155/power-systems-notebooks#electricity-market-nodal-prices"><img src="https://raw.githubusercontent.com/Kursat6155/power-systems-notebooks/main/docs/img/nodal_prices.png" alt="Electricity prices at each bus of a 5-bus and a 14-bus grid when one line is full" width="100%" /></a><br/>
      <b>Why does electricity cost more on one side of a line?</b><br/>
      When one line is full, power can cost 45 $/MWh although no generator asks for more than 23. Load flow, faults, reliability and market prices from first principles, checked against pandapower and published references. <a href="https://colab.research.google.com/github/Kursat6155/power-systems-notebooks/blob/main/notebooks/06_dc_opf_nodal_prices.ipynb">Run it in Colab</a>.<br/>
      <a href="https://github.com/Kursat6155/power-systems-notebooks"><b>power-systems-notebooks</b></a> <a href="https://github.com/Kursat6155/power-systems-notebooks/actions/workflows/ci.yml"><img src="https://github.com/Kursat6155/power-systems-notebooks/actions/workflows/ci.yml/badge.svg" alt="CI" /></a>
    </td>
    <td valign="top" width="50%">
      <a href="https://github.com/Kursat6155/strategic-program-planner"><img src="https://raw.githubusercontent.com/Kursat6155/strategic-program-planner/main/docs/img/key_scurves.png" alt="Finish-date curves of a hydrogen programme under uncertainty" width="100%" /></a><br/>
      <b>How late will the project really be?</b><br/>
      A critical path promises 34 weeks. With limited teams, uncertainty and risks, the date you can promise with 80% confidence is week 51.5. Illustrative case; solver tested on 480 PSPLIB instances.<br/>
      <a href="https://github.com/Kursat6155/strategic-program-planner"><b>strategic-program-planner</b></a> <a href="https://github.com/Kursat6155/strategic-program-planner/actions/workflows/ci.yml"><img src="https://github.com/Kursat6155/strategic-program-planner/actions/workflows/ci.yml/badge.svg" alt="CI" /></a>
    </td>
  </tr>
</table>

<table>
  <tr>
    <td valign="top" width="20%">Electric car charging</td>
    <td valign="top"><a href="https://github.com/Kursat6155/ev-garage-limit"><b>ev-garage-limit</b></a> <a href="https://github.com/Kursat6155/ev-garage-limit/actions/workflows/ci.yml"><img src="https://github.com/Kursat6155/ev-garage-limit/actions/workflows/ci.yml/badge.svg" alt="CI" /></a><br/>How much grid does a garage full of electric cars need? 34,499 real charging sessions from 12 garages replayed. In one of them, a 24 kW cable serves all 21 cars if the garage knows when each one leaves. Behind a building of 40 homes, about 13 % above the building's own peak is enough. <a href="https://kursat6155.github.io/ev-garage-limit/">Run the live simulation</a>.</td>
  </tr>
  <tr>
    <td valign="top" width="20%">Solar charging at work</td>
    <td valign="top"><a href="https://github.com/Kursat6155/workplace-solar-charging"><b>workplace-solar-charging</b></a> <a href="https://github.com/Kursat6155/workplace-solar-charging/actions/workflows/ci.yml"><img src="https://github.com/Kursat6155/workplace-solar-charging/actions/workflows/ci.yml/badge.svg" alt="CI" /></a><br/>Can cars at work charge with the sun? If they all wait for it, one cloudy day doubles the grid peak to 101 kW. A little power all the time keeps 85 % solar at 34 kW. Real sessions from 25 workplaces replayed over a year. <a href="https://kursat6155.github.io/workplace-solar-charging/">Run the live simulation</a>.</td>
  </tr>
  <tr>
    <td valign="top" width="20%">Wind farms</td>
    <td valign="top"><a href="https://github.com/Kursat6155/steer-the-wake"><b>steer-the-wake</b></a> <a href="https://github.com/Kursat6155/steer-the-wake/actions/workflows/ci.yml"><img src="https://github.com/Kursat6155/steer-the-wake/actions/workflows/ci.yml/badge.svg" alt="CI" /></a><br/>Can a wind farm make more power if the front turbine looks away? In a row of six, yes: 3.5 % more, because its wake bends past the others. Leave that setting alone while the wind turns five degrees the wrong way and the farm loses 12 %. <a href="https://kursat6155.github.io/steer-the-wake/">Run the live simulation</a>.</td>
  </tr>
  <tr>
    <td valign="top" width="20%">Rooftop solar</td>
    <td valign="top"><a href="https://github.com/Kursat6155/street-solar-limit"><b>street-solar-limit</b></a> <a href="https://github.com/Kursat6155/street-solar-limit/actions/workflows/ci.yml"><img src="https://github.com/Kursat6155/street-solar-limit/actions/workflows/ci.yml/badge.svg" alt="CI" /></a><br/>How many solar roofs can one street take? Seven can be too many, fifty-one can be fine. Over a whole year, inverters that trim themselves lose 1.5 % at 245 V where refusing roofs loses 29 %. Three-phase power flow checked against OpenDSS. <a href="https://kursat6155.github.io/street-solar-limit/">Run the live simulation</a>.</td>
  </tr>
  <tr>
    <td valign="top" width="20%">Inverter power quality</td>
    <td valign="top"><a href="https://github.com/Kursat6155/inverter-harmonics"><b>inverter-harmonics</b></a> <a href="https://github.com/Kursat6155/inverter-harmonics/actions/workflows/ci.yml"><img src="https://github.com/Kursat6155/inverter-harmonics/actions/workflows/ci.yml/badge.svg" alt="CI" /></a><br/>How clean is solar power? In this open-loop model most of the distortion comes from a 2 µs pause between switches, not from the fast switching. With eight inverters side by side the filter itself can push one harmonic past its limit; a small resistor fixes it. <a href="https://kursat6155.github.io/inverter-harmonics/">Run the live simulation</a>.</td>
  </tr>
  <tr>
    <td valign="top" width="20%">Fast charging</td>
    <td valign="top"><a href="https://github.com/Kursat6155/fast-charge-limit"><b>fast-charge-limit</b></a> <a href="https://github.com/Kursat6155/fast-charge-limit/actions/workflows/ci.yml"><img src="https://github.com/Kursat6155/fast-charge-limit/actions/workflows/ci.yml/badge.svg" alt="CI" /></a><br/>Why does charging slow down? Not at 80 %, but from about 9 %, and mostly because of the cell, not the charger. A full lithium-ion cell model that runs in the browser, checked against PyBaMM. <a href="https://kursat6155.github.io/fast-charge-limit/">Run the live simulation</a>.</td>
  </tr>
  <tr>
    <td valign="top" width="20%">Battery state of charge</td>
    <td valign="top"><a href="https://github.com/Kursat6155/battery-fuel-gauge"><b>battery-fuel-gauge</b></a> <a href="https://github.com/Kursat6155/battery-fuel-gauge/actions/workflows/ci.yml"><img src="https://github.com/Kursat6155/battery-fuel-gauge/actions/workflows/ci.yml/badge.svg" alt="CI" /></a><br/>Does a battery gauge know how wrong it is? Kalman filters tested on a Tesla Model 3 cell down to -10 °C. <a href="https://kursat6155.github.io/battery-fuel-gauge/">Run the live simulation</a>.</td>
  </tr>
  <tr>
    <td valign="top" width="20%">Smart meter data</td>
    <td valign="top"><a href="https://github.com/Kursat6155/household-peak-demand"><b>household-peak-demand</b></a> <a href="https://github.com/Kursat6155/household-peak-demand/actions/workflows/ci.yml"><img src="https://github.com/Kursat6155/household-peak-demand/actions/workflows/ci.yml/badge.svg" alt="CI" /></a><br/>How many homes does it take to smooth an electricity peak? Measured on 3,676 London smart meters. <a href="https://kursat6155.github.io/household-peak-demand/">Run the live simulation</a>.</td>
  </tr>
  <tr>
    <td valign="top" width="20%">Energy security</td>
    <td valign="top"><a href="https://github.com/Kursat6155/energy-supply-routes"><b>energy-supply-routes</b></a> <a href="https://github.com/Kursat6155/energy-supply-routes/actions/workflows/ci.yml"><img src="https://github.com/Kursat6155/energy-supply-routes/actions/workflows/ci.yml/badge.svg" alt="CI" /></a><br/>Where oil and LNG go when a strait closes: open-data sea routes tested on the 2026 disruption of the Strait of Hormuz, including what the model misses.</td>
  </tr>
  <tr>
    <td valign="top" width="20%">Hydrogen</td>
    <td valign="top"><a href="https://github.com/Kursat6155/hydrogen-power-model"><b>hydrogen-power-model</b></a> <a href="https://github.com/Kursat6155/hydrogen-power-model/actions/workflows/ci.yml"><img src="https://github.com/Kursat6155/hydrogen-power-model/actions/workflows/ci.yml/badge.svg" alt="CI" /></a><br/>Electricity from hydrogen: electrolyser, storage, fuel cell and cost, plus how cheap a battery must be to make solar hydrogen cheaper. Inspired by my graduation project.</td>
  </tr>
  <tr>
    <td valign="top" width="20%">Design under uncertainty</td>
    <td valign="top"><a href="https://github.com/Kursat6155/robust-energy-design"><b>robust-energy-design</b></a> <a href="https://github.com/Kursat6155/robust-energy-design/actions/workflows/ci.yml"><img src="https://github.com/Kursat6155/robust-energy-design/actions/workflows/ci.yml/badge.svg" alt="CI" /></a><br/>Robust sizing and measurement checking for a green hydrogen plant on real weather at three sites.</td>
  </tr>
  <tr>
    <td valign="top" width="20%">Heat and cables</td>
    <td valign="top"><a href="https://github.com/Kursat6155/pde-lab"><b>pde-lab</b></a> <a href="https://github.com/Kursat6155/pde-lab/actions/workflows/ci.yml"><img src="https://github.com/Kursat6155/pde-lab/actions/workflows/ci.yml/badge.svg" alt="CI" /></a><br/>From a vibrating string to a buried power cable, tested on a heated sand box and 14 years of measured soil temperatures.</td>
  </tr>
  <tr>
    <td valign="top" width="20%">AI evaluation</td>
    <td valign="top"><a href="https://github.com/Kursat6155/llm-engineering-eval"><b>llm-engineering-eval</b></a> <a href="https://github.com/Kursat6155/llm-engineering-eval/actions/workflows/ci.yml"><img src="https://github.com/Kursat6155/llm-engineering-eval/actions/workflows/ci.yml/badge.svg" alt="CI" /></a><br/>How well language models solve engineering problems, with dated and reproducible results.</td>
  </tr>
  <tr>
    <td valign="top" width="20%">Decision support</td>
    <td valign="top"><a href="https://github.com/Kursat6155/mcda-university-admissions"><b>mcda-university-admissions</b></a> <a href="https://github.com/Kursat6155/mcda-university-admissions/actions/workflows/ci.yml"><img src="https://github.com/Kursat6155/mcda-university-admissions/actions/workflows/ci.yml/badge.svg" alt="CI" /></a><br/>Weighted sum, AHP, TOPSIS and sensitivity analysis: the method behind YKS Tercih Yap.</td>
  </tr>
  <tr>
    <td valign="top" width="20%">Teaching</td>
    <td valign="top"><a href="https://github.com/Kursat6155/problem-of-the-week"><b>problem-of-the-week</b></a> <a href="https://github.com/Kursat6155/problem-of-the-week/actions/workflows/ci.yml"><img src="https://github.com/Kursat6155/problem-of-the-week/actions/workflows/ci.yml/badge.svg" alt="CI" /></a><br/>One short engineering problem a week with a machine-checked answer. <a href="https://kursat6155.github.io/problem-of-the-week/">Browse the archive</a>.</td>
  </tr>
</table>

**Looking for a topic?** The [topic explorer](https://kursat6155.github.io/strategos-portfolio/) links 79 topics in energy, optimisation, risk and applied mathematics to a teaching page and tested code ([source](https://github.com/Kursat6155/strategos-portfolio)).

---

## What I work on

<p align="center">
  <img src="assets/pillars.svg" alt="Energy Systems, AI and Agents, Mathematics Education" width="100%" />
</p>

### ⚡ Energy systems
Power systems, hydrogen and critical infrastructure resilience — from fuel-cell and electrolyser fundamentals to grid reliability. My B.Sc. graduation project at Istanbul Technical University explored **electricity generation from hydrogen energy**, a thread I am continuing through my current studies.

### 🤖 AI
I build with AI rather than only talk about it: AI-assisted development, hands-on experiments building agents (**Agent Factory**, in progress) and practical tools such as a Python daily English speaking coach.

### 📐 Mathematics education
Founder of **Matematiğin Denizi**, an independent mathematics education brand delivering digital content, online lessons and mentoring. I care about clear reasoning and making difficult ideas approachable.

---

## Built & shipped

| Product | What it does | Stack / focus | Live |
| --- | --- | --- | --- |
| **YKS Tercih Yap** | Data-driven university preference and multi-criteria decision-support platform for Turkish university admissions | Next.js · TypeScript · Supabase | [ykstercihyap.com](https://ykstercihyap.com) |
| **Matematiğin Denizi** | Independent mathematics education platform: digital content, online lessons and mentoring | Mathematics education | [matematikdenizi.com](https://matematikdenizi.com) |
| **YouNG – You New Generation** | Non-profit supporting students and graduates through career simulations and education programmes | Career simulation · education | [younewgeneration.com](https://younewgeneration.com) |
| **İtalyanca Hocam** | Italian-learning platform for Turkish speakers | PostgreSQL · Supabase | Live (no public link) |
| **Agent Factory** | Experiments in building AI agents | AI agents | In progress · private |
| **Daily English Speaking Coach** | Python AI conversation coach for daily speaking practice | Python · AI | Private |

---

## Interactive engineering demos

The same subjects as short challenges in your browser: free, no sign-up, with the method and its checks in each repository.

<table>
  <tr>
    <td valign="top" width="50%">
      <a href="https://kursat6155.github.io/fewer-lines-more-power/"><img src="https://raw.githubusercontent.com/Kursat6155/fewer-lines-more-power/main/docs/img/game.gif" alt="Lines of a power grid are switched off and the delivered power rises from 40 to 118 MW" width="100%" /></a><br/>
      <b>Can fewer power lines deliver more?</b><br/>
      <a href="https://kursat6155.github.io/fewer-lines-more-power/"><b>▶ Try it</b></a> · <a href="https://github.com/Kursat6155/fewer-lines-more-power">Source</a>
    </td>
    <td valign="top" width="50%">
      <a href="https://kursat6155.github.io/draw-a-wind-tunnel/"><img src="https://raw.githubusercontent.com/Kursat6155/draw-a-wind-tunnel/main/docs/img/game.gif" alt="Vortices behind a round payload disappear when a tail is drawn behind it" width="100%" /></a><br/>
      <b>Can you draw a shape with less drag?</b><br/>
      <a href="https://kursat6155.github.io/draw-a-wind-tunnel/"><b>▶ Try it</b></a> · <a href="https://github.com/Kursat6155/draw-a-wind-tunnel">Source</a>
    </td>
  </tr>
</table>

- [**Can you stop a lie that no alarm can see?**](https://kursat6155.github.io/guard-the-grid/) False meter readings on a power grid · [source](https://github.com/Kursat6155/guard-the-grid)
- [**Can you keep the lights on?**](https://kursat6155.github.io/grid-operator-sim/) Cascading line outages and the 28 April 2025 blackout · [source](https://github.com/Kursat6155/grid-operator-sim)
- [**Can you draw the lightest bridge?**](https://kursat6155.github.io/lightest-bridge/) Truss design with a proven minimum · [source](https://github.com/Kursat6155/lightest-bridge)
- [**How short a pole can you balance?**](https://kursat6155.github.io/balance-the-shortest-pole/) The limit that reaction time sets for control · [source](https://github.com/Kursat6155/balance-the-shortest-pole)
- [**Can a machine predict you?**](https://kursat6155.github.io/outguess-the-machine/) Game theory against a learning attacker · [source](https://github.com/Kursat6155/outguess-the-machine)
- [**Can you spot the wrong physics?**](https://kursat6155.github.io/simulations-that-lie/) Finding bugs in simulations · [source](https://github.com/Kursat6155/simulations-that-lie)

More live simulations, 48 in all, are on my free science site [**Eigenarium**](https://eigenarium.com/en/).

---

## Now

- **M.Sc. student** in Engineering Technology for Strategy and Security (**STRATEGOS**) at the University of Genoa, Italy (2025–2027), based in Genova.
- Exploring research questions around **hydrogen** and **critical infrastructure resilience**, with the aim of contributing to international research and pursuing a **Ph.D.**
- Measuring **LLMs on engineering problems** with **llm-engineering-eval**, and shipping AI-assisted tools and mathematics education products.

---

## Toolbox

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,c,ts,js,html,css,nextjs,supabase,postgres,arduino,cloudflare,matlab,git,github,vscode&theme=dark&perline=15" alt="Python, C, TypeScript, JavaScript, HTML, CSS, Next.js, Supabase, PostgreSQL, Arduino, Cloudflare, MATLAB, Git, GitHub, VS Code" />
</p>

- **Electrical & simulation:** Electrical power systems · ELCAD · AUCOPLAN · NxTools · MATLAB · mathematical modelling & simulation
- **Software & data:** Python · C · TypeScript · JavaScript · HTML/CSS · Next.js · Supabase/PostgreSQL · Arduino · Cloudflare
- **AI & strategy:** AI-assisted development · strategic purchasing · ISO 9001 · digital transformation

---

## Experience & education

| Years | Role / programme | Organisation |
| --- | --- | --- |
| 2025 – 2027 | M.Sc. Engineering Technology for Strategy and Security (STRATEGOS) | University of Genoa, Italy |
| 2022 – 2024 | Working Student — Strategic Purchasing & Electrical Engineering | Siemens |
| 2021 – 2022 | Digital Transformation Intern | Eczacıbaşı Group |
| 2021 | Customer Satisfaction & Quality Intern | Schneider Electric |
| 2021 | Production Intern | Kastamonu Entegre |
| 2018 – 2025 | B.Sc. Electrical Engineering | Istanbul Technical University |

**B.Sc. graduation project:** Electricity Generation from Hydrogen Energy.

---

## Beyond engineering

- Former competitive volleyball player.
- Passionate about teaching and mentoring.
- Interested in international research collaboration.

---

## 📐 Problem of the week

One short engineering-flavoured problem, rotated every Monday across energy, AI and mathematics.

Full archive and machine-checked solutions: [problem-of-the-week](https://github.com/Kursat6155/problem-of-the-week) · [browse online](https://kursat6155.github.io/problem-of-the-week/)

<!-- POTW:START -->
### Fuel-cell stack output

⚡ **Energy** · Problem #01

A hydrogen fuel-cell stack has 60 cells in series. Each cell outputs 0.70 V at a current of 50 A. What is the total stack power in kW?

<details>
<summary>⚡ Hint &amp; answer</summary>

**Hint:** Cells in series add voltage; power is voltage times current.

**Answer:** $P = 0.70 \times 60 \times 50 = 2100\thinspace \text{W} = \mathbf{2.1\thinspace kW}$.

</details>
<!-- POTW:END -->

---

## Contributions

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Kursat6155/Kursat6155/output/snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Kursat6155/Kursat6155/output/snake.svg" />
    <img src="https://raw.githubusercontent.com/Kursat6155/Kursat6155/output/snake-dark.svg" alt="Contribution snake" width="100%" />
  </picture>
</p>

---

<p align="center">
  <sub><i>Build carefully. Explain clearly. Keep learning.</i></sub>
</p>
