# Economical Analysis of Optimal Charging Station Upgrade Time

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![IEEE TTE](https://img.shields.io/badge/IEEE-TTE-green.svg)](https://ieeexplore.ieee.org/abstract/document/11406201)
[![DOI](https://img.shields.io/badge/DOI-10.1109%2FTTE.2026.3667065-blue)](https://doi.org/10.1109/TTE.2026.3667065)

> **Paper**: Huanyu Yan, Nanjun Zheng, Dule Zhao, and Xiaoying Tang, "Economical Analysis of Optimal Charging Station Upgrade Time," *IEEE Transactions on Transportation Electrification (TTE)*, 2026.
>
> **Paper Link**: <https://ieeexplore.ieee.org/abstract/document/11406201>
>
> **Authors**: Huanyu Yan (huanyuyan@link.cuhk.edu.cn), Nanjun Zheng (nanjunzheng@link.cuhk.edu.cn), Dule Zhao (dulezhao@link.cuhk.edu.cn), Xiaoying Tang (tangxiaoying@cuhk.edu.cn)
>
> **Affiliation**: School of Science and Engineering, The Chinese University of Hong Kong (Shenzhen)

**TL;DR** — When should a charging station upgrade from slow (AC) to fast (DC) charging? We model the decision as a multi-level game combining Hotelling spatial competition with Stackelberg leader–follower dynamics, and derive closed-form optimal upgrade times for monopoly, duopoly, and dynamic-demand markets. Calibrated on Shenzhen data, the model shows that when fast-charging adoption grows faster than the profit discount rate, never upgrading can be optimal.

---

## Background: The Charging Station Upgrade Dilemma

Imagine you own a charging station. Your competitor just installed
liquid-cooled superchargers and is stealing all your customers. You want
to upgrade too — but the equipment is astronomically expensive right now.
Wait a year or two, and the price will drop dramatically. But by then,
will you have lost all your customers?

**Upgrade early** to capture the market, or **wait** for cheaper
equipment? This is the fundamental trade-off this paper solves.

<div align="center">

<img src="figures/fig1_power_evolution.jpg" width="850" alt="Charging power increased roughly 300x over 13 years while equipment cost declined only gradually">

**Fig. 1** — The evolution of charging power and equipment cost. Power has surged 300x in 13 years, while costs remain high and decline only gradually.

</div>

### Our Approach: Multi-Level Game Framework

We model this as a **multi-level game** combining the Hotelling spatial
competition model with Stackelberg game theory. The market evolves
through three phases as stations decide when to upgrade:

<div align="center">

<img src="figures/fig2_framework.jpg" width="850" alt="Multi-level game framework for monopoly (left) and duopoly (right) charging station markets">

**Fig. 2** — Multi-level game framework for monopoly (left) and duopoly (right) markets.

<img src="figures/fig3_three_phases.jpg" width="600" alt="Three phases of market evolution: slow-slow, fast-slow, and fast-fast">

**Fig. 3** — Three phases of market evolution: Slow-Slow -> Fast-Slow -> Fast-Fast.

</div>

### Real-World Case Study: Shenzhen, China

Parameters are calibrated from **Shenzhen** - one of the world's largest
EV markets (~13 million EV trips/month, ~2000 km²).

---

## Table of Contents

- [Overview](#overview)
- [中文摘要](#中文摘要)
- [Key Contributions](#key-contributions)
- [Method Summary](#method-summary)
- [Repository Structure](#repository-structure)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [File Index](#file-index)
- [Key Parameters](#key-parameters)
- [Mathematical Model](#mathematical-model)
- [Key Findings](#key-findings)
- [Citation](#citation)
- [License](#license)

---

## Overview

This repository contains the source code for the paper *"Economical Analysis of Optimal Charging Station Upgrade Time"*. The paper studies **when** a charging station operator should upgrade from slow charging (AC) to fast charging (DC/supercharging), considering both the **spatial competition** between stations and the **temporal dynamics** of technology cost decline and user preference evolution.

The problem is motivated by a fundamental trade-off:
- **Upgrade early**: Capture the fast-charging market premium, but pay high equipment cost.
- **Upgrade late**: Benefit from lower equipment costs, but risk losing customers to competitors.

We model this decision using **game theory** and the **Hotelling spatial competition model**, analyzing three market scenarios: monopoly, duopoly (Stackelberg), and dynamic demand.

## 中文摘要

本文《Economical Analysis of Optimal Charging Station Upgrade Time》（IEEE TTE 2026，DOI: 10.1109/TTE.2026.3667065）研究充电站运营商何时将慢充（AC）升级为快充（DC）的最优时机。我们同时考虑两类因素：充电站之间的空间竞争（Hotelling 模型），以及设备成本随时间下降、快充用户比例随时间上升的动态过程。文章构建多层级博弈框架，分别求解垄断、双寡头（Stackelberg）和动态需求三种情形下的最优升级时间，并证明非凹利润函数下全局最优解的存在性与唯一性。基于深圳真实数据校准的算例表明，当快充用户比例的增长率超过利润折现率时，"永不升级"反而可能是最优策略。

**关键词**：充电站升级、升级时机、电动汽车充电、博弈论、Hotelling 模型、Stackelberg 博弈、充电基础设施投资、动态需求。

---

## Key Contributions

Main contributions of this paper on optimal charging station upgrade timing (IEEE TTE 2026):

1. **Multi-level game framework**: Combines the Hotelling model with Stackelberg game theory to capture both spatial competition and temporal upgrade decisions.
2. **Three market scenarios analyzed**:
   - **Monopoly** (bilevel optimization): Single operator owns both stations.
   - **Duopoly** (three-level Stackelberg game): Two competing operators with leader-follower dynamics.
   - **Dynamic demand**: Accounts for the gradual adoption of fast-charging-only users.
3. **Closed-form optimal update times**: Despite non-concave profit functions, we prove the existence and uniqueness of global optimal upgrade thresholds.
4. **Counter-intuitive finding**: Under dynamic demand, if the adoption rate of fast-charging-only users exceeds the profit discount rate, "never upgrading" becomes theoretically optimal.

---

## Method Summary

Model setup used in this paper (Hotelling + Stackelberg, IEEE TTE 2026):

### Market Model

We consider a **1-D linear market** of length `2L` (from `-L` to `+L`), with two charging stations located at `x_1` and `x_2`. EV users are uniformly distributed along the line and choose the station that minimizes their total cost:

```
Total cost = price + c_d * distance + c_t * charging_time
```

where:
- `c_d`: distance cost weight (CNY per km)
- `c_t`: time cost weight (CNY per hour)

### Three Phases of Market Evolution

| Phase | CS A | CS B | Description |
|-------|------|------|-------------|
| Phase 1: Slow-Slow | Slow | Slow | Both stations use slow charging |
| Phase 2: Fast-Slow | Fast | Slow | Leader upgrades first |
| Phase 3: Fast-Fast | Fast | Fast | Follower also upgrades |

### Three Market Scenarios

| Scenario | Game Type | Decision Structure | Key Output |
|----------|-----------|-------------------|------------|
| Monopoly | Bilevel optimization | Operator decides both `t_A`, `t_B` to maximize total profit | `t_A*`, `t_B*`, `pi_m` |
| Duopoly | Three-level Stackelberg | Leader chooses `t_A`; follower chooses `t_B` given `t_A`; users choose stations | `t_A*`, `t_B*`, `pi_A`, `pi_B` |
| Dynamic demand | Stackelberg + dynamic adoption | Same as duopoly, but demand shifts as `lambda(t)` grows | `t_A*`, `t_B*`, `pi_A`, `pi_B` |

---

## Repository Structure

```
TTE26-charging-station-upgrade-time/
├── README.md                              # This file
├── LICENSE                                # MIT License
├── CITATION.cff                           # Machine-readable citation
├── requirements.txt                       # Python dependencies
├── .gitignore
├── src/                                   # Source code
│   ├── config_duopoly.py                  # Duopoly market parameters
│   ├── config_monopoly.py                 # Monopoly market parameters
│   ├── hotelling.py                       # Hotelling spatial competition model
│   ├── hotelling_dynamic.py               # Dynamic Hotelling model
│   ├── solver_duopoly.py                  # Duopoly optimal time solver
│   ├── solver_monopoly.py                 # Monopoly optimal time solver
│   ├── solver_dynamic.py                  # Dynamic demand solver
│   ├── lambda_func.py                     # Adoption function lambda(t)
│   ├── derivatives.py                     # Profit derivatives (optimality proof)
│   ├── discussion.py                      # Extended discussion & boundary conditions
│   ├── plot_optimality_duopoly.py         # Profit vs. time (duopoly)
│   ├── plot_optimality_monopoly.py        # 3D profit surface (monopoly)
│   ├── plot_sensitivity_K_duopoly.py      # Sensitivity to update cost K (duopoly)
│   ├── plot_sensitivity_K_monopoly.py     # Sensitivity to update cost K (monopoly)
│   ├── plot_sensitivity_cd_duopoly.py     # Sensitivity to distance cost
│   ├── plot_sensitivity_ct_duopoly.py     # Sensitivity to time cost
│   ├── plot_sensitivity_dP_duopoly.py     # Sensitivity to price premium
│   ├── plot_lambda_evolution.py           # Adoption function visualization
│   ├── plot_optimal_t_vs_lambda.py        # Optimal time vs. adoption rate
│   ├── plot_derivatives_CSA.py            # Derivative verification (CS A)
│   ├── plot_derivatives_CSB.py            # Derivative verification (CS B)
│   ├── plot_3d_profit_dynamic.py          # 3D profit surface (dynamic)
│   ├── plot_3d_optimal_t_dynamic.py       # 3D optimal time surface (dynamic)
│   └── plot_charging_power_evolution.py   # Technology evolution background
├── examples/
│   └── quick_start.py                     # Quick start demo script
└── figures/                               # Paper figures & plot output
    ├── fig1_power_evolution.jpg           # Charging power & cost evolution
    ├── fig2_framework.jpg                 # Multi-level game framework
    └── fig3_three_phases.jpg              # Three phases of market evolution
```

---

## Installation

### Prerequisites

- Python 3.8+
- NumPy, SciPy, Matplotlib

### Setup

```bash
# Clone the repository
git clone https://github.com/T-Lab-CUHKSZ/TTE26-charging-station-upgrade-time.git
cd TTE26-charging-station-upgrade-time

# Install dependencies
pip install -r requirements.txt
```

---

## Quick Start

### Run the demo

```bash
cd examples
python quick_start.py
```

This will compute and print the optimal upgrade times for all three market scenarios (monopoly, duopoly, dynamic demand) using the default real-world parameters calibrated from Shenzhen, China data.

### Minimal usage in code

```python
import sys, os
sys.path.insert(0, os.path.join('path', 'to', 'src'))

# --- Monopoly ---
import config_monopoly as g_mo
from solver_monopoly import cal_t_profit
t_a, t_b, pi_m = cal_t_profit()
print(f"Monopoly: t_A={t_a:.1f} months, t_B={t_b:.1f} months, profit={pi_m:.2e}")

# --- Duopoly ---
import config_duopoly as g_duo
from solver_duopoly import cal_opt_t
t_a, t_b, pi_a, pi_b = cal_opt_t()
print(f"Duopoly: t_A={t_a:.1f} months, t_B={t_b:.1f} months")

# --- Dynamic demand ---
from solver_dynamic import cal_opt_t as cal_opt_t_dyn
t_a, t_b, pi_a, pi_b = cal_opt_t_dyn()
print(f"Dynamic: t_A={t_a:.1f} months, t_B={t_b:.1f} months")
```

### Generate figures

```bash
cd src
python plot_optimality_duopoly.py    # Profit vs. time curves
python plot_optimality_monopoly.py   # 3D profit surface
python plot_sensitivity_K_duopoly.py # Sensitivity to update cost
# ... etc.
```

Figures are saved to `../figures/`.

---

## File Index

### Configuration Files

| File | Description | Key Variables |
|------|-------------|---------------|
| `config_duopoly.py` | Parameters for the duopoly (two-player) market model | `rho` (discount rate), `rho_k` (cost decline rate), `K` (update cost), `L` (market length), `eta` (demand density), `p` (slow charge price), `delta_p` (price premium), `c_d`/`c_t` (cost weights), `t_f`/`t_s` (charging times), `rho_lam` (adoption rate) |
| `config_monopoly.py` | Parameters for the monopoly (single-operator) market model | Same as above, but uses `p_F`/`p_S` instead of `p`/`delta_p` |

### Core Model Files

| File | Class/Function | Description |
|------|---------------|-------------|
| `hotelling.py` | `EV_hotelling` | Hotelling spatial competition model. Computes Nash Equilibrium: market boundary `x_ne` and station profits given locations, prices, and charging times. |
| `hotelling_dynamic.py` | `EV_hotelling_dynamic` | Same as `EV_hotelling`, used as a building block for the dynamic demand solver. |
| `lambda_func.py` | `lambda_t(t, rho)`, `diff_lambda(t, rho)` | Adoption function: fraction of fast-charging-only users at time `t`. Formula: `lambda(t) = 1 - 1/(1+rho)^t` |

### Solver Files

| File | Key Functions | Description |
|------|--------------|-------------|
| `solver_monopoly.py` | `cal_t_profit()`, `cal_mo_profit(t_a, t_b)` | Computes optimal update times `(t_A*, t_B*)` and total monopoly profit. Uses closed-form solution from the bilevel optimization. |
| `solver_duopoly.py` | `cal_opt_t()`, `cal_profit_duo(t_a, t_b)`, `cal_profit(t)` | Computes optimal update times for leader (CS A) and follower (CS B) in the Stackelberg game. Returns `(t_A*, t_B*, pi_A, pi_B)`. |
| `solver_dynamic.py` | `cal_opt_t()`, `cal_profit(t_a, t_b)`, `cal_opt_ta()`, `bin_search_tb()` | Dynamic demand solver. Uses numerical integration (scipy.quad) and bisection search for the follower's optimal time. |
| `derivatives.py` | `diff_profit_A(t_A, t_B)`, `diff_profit_B(t_B)` | First-order profit derivatives for optimality verification. Zero crossings confirm optimal update times. |
| `discussion.py` | `cal_t_A(t_B, rho_l)`, `cal_t_B()`, `cal_condition(t_B)` | Extended analysis: optimal time as a function of adoption rate, boundary conditions for upgrade viability. |

### Visualization Files

| File | Generates | Corresponds to Paper Figure |
|------|-----------|---------------------------|
| `plot_optimality_duopoly.py` | Profit vs. update time curves (duopoly, 3 eta values) | Fig. 5 |
| `plot_optimality_monopoly.py` | 3D profit surface (monopoly) | Fig. 4 |
| `plot_sensitivity_K_duopoly.py` | Optimal time vs. update cost K (duopoly) | Sensitivity analysis |
| `plot_sensitivity_K_monopoly.py` | Optimal time vs. update cost K (monopoly) | Sensitivity analysis |
| `plot_sensitivity_cd_duopoly.py` | Optimal time vs. distance cost c_d | Sensitivity analysis |
| `plot_sensitivity_ct_duopoly.py` | Optimal time vs. time cost c_t | Sensitivity analysis |
| `plot_sensitivity_dP_duopoly.py` | Optimal time vs. price premium delta_P | Sensitivity analysis |
| `plot_lambda_evolution.py` | Adoption function lambda(t) for different rates | Discussion figure |
| `plot_optimal_t_vs_lambda.py` | Optimal time vs. adoption rate rho_lam | Key finding figure |
| `plot_derivatives_CSA.py` | Profit derivative for CS A (optimality verification) | Proof figure |
| `plot_derivatives_CSB.py` | Profit derivative for CS B (optimality verification) | Proof figure |
| `plot_3d_profit_dynamic.py` | 3D profit surface (dynamic demand) | Discussion figure |
| `plot_3d_optimal_t_dynamic.py` | 3D optimal time surface (dynamic demand) | Discussion figure |
| `plot_charging_power_evolution.py` | Charging power & cost evolution (background) | Fig. 1 |

---

## Key Parameters

Shenzhen-calibrated parameters for the upgrade-timing model in this paper:

All monetary values are in **CNY** (Chinese Yuan). Distance in **km**. Time in **months**.

### Real-world parameters (calibrated from Shenzhen, China data)

| Parameter | Symbol | Value | Unit | Description |
|-----------|--------|-------|------|-------------|
| Discount rate | `rho` | 0.0079 | - | Monthly profit discount rate |
| Cost decline rate | `rho_k` | 0.0341 | - | Monthly rate of update cost decrease |
| Update cost | `K` | 280,000 | CNY | Initial cost to upgrade one station |
| Market half-length | `L` | 5.5 | km | Half-length of linear market |
| CS A location | `x_1` | -5.5 | km | Position of charging station A |
| CS B location | `x_2` | 5.5 | km | Position of charging station B |
| Distance cost | `c_d` | 1 | CNY/km | User's cost per km of travel |
| Time cost | `c_t` | 30 | CNY/hour | User's cost per hour of charging |
| Slow charge price | `p` / `p_S` | 1.47 | CNY/kWh | Price of slow charging |
| Fast charge price | `p_F` | 2.0 | CNY/kWh | Price of fast charging (monopoly) |
| Price premium | `delta_p` | 0.5 | CNY/kWh | Fast charge price premium (duopoly) |
| Fast charge time | `t_f` | 0.25 | hours | 50 kWh @ 200 kW |
| Slow charge time | `t_s` | 0.625 | hours | 50 kWh @ 80 kW |
| Demand density | `eta` | 197 | kWh/(km*month) | Derived from Shenzhen EV data |
| Adoption rate | `rho_lam` | 0.2 | - | Growth rate of fast-charging-only users |

### Default (illustrative) parameters

When `run_real = False` in the config files, the following default values are used:

| Parameter | Default | Real-world |
|-----------|---------|------------|
| `rho` | 0.01 | 0.0079 |
| `K` | 300,000 | 280,000 |
| `L` | 10 | 5.5 |
| `p` / `p_S` | 1.5 | 1.47 |

---

## Mathematical Model

Equations behind the optimal upgrade times derived in this paper:

### Hotelling Model (Nash Equilibrium)

Given two stations at positions `x_a` and `x_b` with prices `p_a`, `p_b` and charging times `t_a`, `t_b`, the indifferent user location (market boundary) is:

```
x_ne = (x_a + x_b) / 2 + (p_b - p_a + c_t * (t_b - t_a)) / (2 * c_d)
```

Profits:
```
pi_A = eta * p_a * (x_ne + L)
pi_B = eta * p_b * (L - x_ne)
```

If the price/time advantage is large enough, one station captures the entire market (dominant case).

### Monopoly Optimal Update Time

The monopolist maximizes total profit over both stations' update times `(t_A, t_B)`:

```
t_A* = ln(K * ln(1+rho_k) / (eta * (p_F - p_S) * (L + x_ne^{F-S}))) / ln((1+rho_k)/(1+rho))
t_B* = ln(K * ln(1+rho_k) / (eta * (p_F - p_S) * (L - x_ne^{F-S}))) / ln((1+rho_k)/(1+rho))
```

Boundary conditions: if `K` is small enough, immediate upgrade (`t=0`) is optimal.

### Duopoly Optimal Update Time (Stackelberg)

**Follower (CS B)** optimal time given leader's action:

```
t_B* = ln(K * ln(1+rho_k) / (A_tb * ln(1+rho))) / (ln(1+rho_k) - ln(1+rho))
```

where `A_tb = (pi_B^{F-F} - pi_B^{F-S}) / ln(1+rho)`.

**Leader (CS A)** optimal time:

```
t_A* = ln(K * ln(1+rho_k) / ((A_ta - B_ta / (1+rho)^{t_B}) * ln(1+rho))) / (ln(1+rho_k) - ln(1+rho))
```

where:
- `A_ta = (pi_A^{F-S} - pi_A^{S-S}) / ln(1+rho)`
- `B_ta = (pi_A^{F-S} - pi_A^{F-F}) / ln(1+rho)`

### Dynamic Demand

Under dynamic demand, the adoption function `lambda(t) = 1 - 1/(1+rho_lam)^t` shifts a growing fraction of users to fast-charging-only. The follower's optimal time is found via bisection on:

```
((1+rho_k)/(1+rho))^{t_B} * (pi_B^{F-F} - (1-lambda(t_B)) * pi_B^{F-S}) = K * ln(1+rho_k)
```

The leader's profit during the Fast-Slow phase requires numerical integration:

```
pi_A^{F-S} = integral from t_A to t_B of [
    (1 - lambda(t-t_A)) * eta * (p+delta_p) * (L + x_ne^{F-S}) +
    lambda(t-t_A) * eta * (p+delta_p) * 2L
] * (1/(1+rho))^t dt
```

---

## Key Findings

Main results of this paper on charging station upgrade timing:

1. **Monopoly**: If update cost is low relative to the price premium, immediate upgrade is optimal. Otherwise, a closed-form delayed upgrade time exists.

2. **Duopoly (static demand)**: Both leader and follower have unique, positive optimal wait times. The follower is more sensitive to cost and price changes. The leader's first-mover advantage provides greater risk resilience.

3. **Dynamic demand (counter-intuitive)**: When the adoption rate `rho_lam` of fast-charging-only users exceeds the profit discount rate `rho`, the optimal strategy can become "never upgrade" — the market evolves faster than the investment can be recouped.

### Results at a Glance

Running `python examples/quick_start.py` with the Shenzhen-calibrated parameters
(`K = 280,000 CNY`, `L = 5.5 km`, `rho = 0.0079/month`, `rho_k = 0.0341/month`)
gives:

| Scenario | CS A | CS B | Notes |
|----------|------|------|-------|
| Monopoly | 82.4 months (6.9 yr) | 251.9 months (21.0 yr) | single operator, total profit 4.63e5 CNY |
| Duopoly (Stackelberg) | leader: 83.1 months (6.9 yr) | follower: 153.1 months (12.8 yr) | follower waits 70.0 months longer |
| Dynamic demand (`rho_lam = 0.2`) | leader: 84.5 months (7.0 yr) | follower: 153.6 months (12.8 yr) | "never upgrade" when `rho_lam > rho` |

Sensitivity to the update cost `K` (duopoly):

| K (CNY) | 100,000 | 200,000 | 300,000 | 500,000 | 1,000,000 |
|---------|---------|---------|---------|---------|-----------|
| `t_A` (months) | 70.4 | 76.2 | 84.7 | 97.9 | 118.5 |
| `t_B` (months) | 100.3 | 133.1 | 157.4 | 190.5 | 238.1 |

---

## Citation

If you use this code in your research, please cite the paper:

```bibtex
@article{yan2026economical,
  title={Economical Analysis of Optimal Charging Station Upgrade Time},
  author={Yan, Huanyu and Zheng, Nanjun and Zhao, Dule and Tang, Xiaoying},
  journal={IEEE Transactions on Transportation Electrification},
  year={2026},
  volume={12},
  number={3},
  pages={5164--5178},
  doi={10.1109/TTE.2026.3667065},
  url={https://doi.org/10.1109/TTE.2026.3667065},
  publisher={IEEE}
}
```

---

## License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.

---

## Contact

- **Huanyu Yan** (First Author) - huanyuyan@link.cuhk.edu.cn
- **Xiaoying Tang** (Corresponding Author) - tangxiaoying@cuhk.edu.cn
- **Lab**: <https://xiaoyingtang-cuhk.github.io/zh/index.html>
- **Affiliation**: School of Science and Engineering, The Chinese University of Hong Kong (Shenzhen)

---

## AI-Readable Metadata

```yaml
project_name: charging-station-upgrade-time
paper_title: "Economical Analysis of Optimal Charging Station Upgrade Time"
paper_doi: "10.1109/TTE.2026.3667065"
paper_url: "https://ieeexplore.ieee.org/abstract/document/11406201"
journal: "IEEE Transactions on Transportation Electrification"
year: 2026
doi: "10.1109/TTE.2026.3667065"
repository: "https://github.com/T-Lab-CUHKSZ/TTE26-charging-station-upgrade-time"
keywords:
  - charging station
  - upgrade time
  - game theory
  - Hotelling model
  - Stackelberg game
  - electric vehicle
  - dynamic demand
keywords_zh:
  - 充电站升级
  - 升级时机
  - 电动汽车充电
  - 博弈论
  - Hotelling模型
  - Stackelberg博弈
  - 充电基础设施
authors:
  - name: Huanyu Yan
    email: huanyuyan@link.cuhk.edu.cn
  - name: Nanjun Zheng
    email: nanjunzheng@link.cuhk.edu.cn
  - name: Dule Zhao
    email: dulezhao@link.cuhk.edu.cn
  - name: Xiaoying Tang
    email: tangxiaoying@cuhk.edu.cn
language: Python
license: MIT
dependencies: [numpy, scipy, matplotlib]
key_methods:
  - Hotelling spatial competition model
  - Stackelberg game theory
  - Bilevel optimization
  - Numerical integration (scipy.quad)
  - Bisection search
market_scenarios:
  - monopoly
  - duopoly
  - dynamic_demand
key_outputs:
  - optimal_update_time_leader
  - optimal_update_time_follower
  - station_profits
```
