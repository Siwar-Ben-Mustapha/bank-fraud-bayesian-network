# Bank Fraud Detection using a Bayesian Network

## Project Date

**April 2026**

## Overview

This project presents a probabilistic model for bank transaction fraud detection using a Bayesian Network. The objective is to estimate the probability that a transaction is fraudulent by combining uncertain and partially observable risk factors such as client history, transaction amount, unusual location, suspicious timing, transaction frequency, and payment type.

The project was completed as part of the **Decision Theory Under Uncertainty** course (Master AIDA, Université Paris Dauphine-PSL), supervised by **Pr. Ben Amor Nahla**.

## Project Context

Bank fraud causes several billion euros in losses annually in Europe (ECB, 2023). Fixed-rule systems struggle against evolving fraudulent behaviors. A Bayesian Network — a graphical probabilistic model (DAG + CPTs) — allows modeling causal relationships between risk factors and reasoning under uncertainty, with complete or partial information.

This project investigates the following question:

> How can a fraudulent transaction be detected in the presence of uncertain, incomplete, and sometimes contradictory information, while minimizing false positives?

The domain covers bank transaction fraud broadly: identity theft, card-not-present fraud, card testing, and account takeover — a domain that is inherently uncertain, since a high amount can be legitimate and a trusted client's account can be compromised.

## Bayesian Network Design

The model is built as a Bayesian Network with **8 variables** and **15 causal arcs**.

### Variables

| Variable | Name | Values | Node type |
|---|---|---|---|
| HC | HistoriqueClient (Client History) | bon / mauvais | Root |
| TP | TypePaiement (Payment Type) | standard / risqué | Root |
| MT | MontantTransaction (Transaction Amount) | faible / eleve | Intermediate |
| FT | FrequenceTransactions (Transaction Frequency) | normale / elevee | Intermediate |
| LI | LocalisationInhabituelle (Unusual Location) | non / oui | Intermediate |
| HS | HeureSuspecte (Suspicious Time) | non / oui | Intermediate |
| AS | AlerteSysteme (System Alert) | non / oui | Intermediate |
| F | Fraude (Fraud) | non / oui | Target |

The target variable is:

```
F = Fraude
```

### Causal Structure

The network combines three main groups of factors:

**Client and payment profile (root causes)**
* Client history (HC)
* Payment type (TP)

**Transaction behavior (intermediate factors)**
* Transaction amount (MT), depends on HC
* Transaction frequency (FT), depends on HC
* Unusual location (LI), depends on HC and TP
* Suspicious time (HS), depends on TP

**Detection and decision layer**
* System alert (AS), depends on MT, FT, LI, HS
* Fraud probability (F), depends on MT, FT, LI, HS, TP, AS

![Bayesian Network Structure](images/bayesian_network_dag.png)

## Implementation

The model was implemented using **pyAgrum**, a Python library for probabilistic graphical models.

Main implementation steps:

1. Creation of the Bayesian Network and its 8 variables
2. Definition of the 15 causal arcs
3. DAG structure verification (root nodes, leaf nodes)
4. Construction of Conditional Probability Tables (CPTs) — including a 16-combination table for `AS` and a rule-based 64-combination table for `F`
5. Inference using `LazyPropagation`
6. Prior vs posterior probability analysis under evidence
7. Comparison of contradictory evidence scenarios

## Evidence Scenario

A suspicious transaction scenario was tested:

```
MontantTransaction = eleve
LocalisationInhabituelle = oui
HeureSuspecte = oui
```

This scenario represents a transaction with a high amount, from an unusual location, at a suspicious time.

## Results

### Prior vs Posterior Probabilities

| Variable | Suspicious value | Prior | Posterior under evidence | Variation |
|---|---|---:|---:|---:|
| F (Fraud) | oui | 0.1532 | 0.7583 | +395.1% |
| AS (Alert) | oui | 0.1681 | 0.8377 | +398.4% |
| MT (Amount) | eleve | 0.1450 | 1.0000 | +589.7% |
| LI (Location) | oui | 0.1213 | 1.0000 | +724.7% |
| HS (Time) | oui | 0.1750 | 1.0000 | +471.4% |
| FT (Frequency) | elevee | 0.0950 | 0.2514 | +164.7% |
| HC (Client History) | mauvais | 0.1500 | 0.6714 | +347.6% |
| TP (Payment Type) | risque | 0.2500 | 0.7650 | +206.0% |

The probability of fraud rises from **15.3%** to **75.8%** after evidence propagation on amount, location, and time alone — even without any information about client history.

### Contradictory Evidence Scenarios

A key strength of Bayesian reasoning is handling contradictory or missing evidence gracefully, rather than blocking on it.

| Scenario | Evidence | P(Fraude = oui) |
|---|---|---:|
| S1 — No client history info | MT=eleve, LI=oui, HS=oui | 0.7583 |
| S2 — Contradiction: good client history | HC=bon, MT=eleve, LI=oui, HS=oui | 0.7383 |
| S3 — Reinforcement: bad client history | HC=mauvais, MT=eleve, LI=oui, HS=oui | 0.7680 |

Interestingly, even when the client has a **good** history (S2), the combination of a high amount, unusual location, and suspicious time is strong enough to keep the fraud probability high (73.8%) — only slightly lower than without any client history information at all (75.8%) or with a bad history (76.8%). This shows the network does not over-rely on a single factor and appropriately balances contradictory signals.

![Scenario Comparison](images/scenario_comparison.png)

## Key Insights

* Location and timing evidence (`LI`, `HS`) become fully certain once observed (posterior = 1.0000, as expected — they are the evidence itself), but their downstream effect on `AS` and `F` is what matters.
* Client history (`HC`) has real but secondary influence: a good history only slightly reduces fraud probability (75.8% → 73.8%) when strong behavioral red flags are present.
* The system alert variable (`AS`) closely tracks the fraud probability, confirming it is a well-designed intermediate detection signal.
* The model does not block or ignore contradictory evidence — it redistributes uncertainty and still produces an interpretable, actionable probability.

## Project Structure

```text
bank-fraud-bayesian-network/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── src/
│   └── fraud_bayesian_network.py
│
├── reports/
│   └── bank_fraud_bayesian_report.pdf
│
└── images/
    ├── bayesian_network_dag.png
    └── scenario_comparison.png
```

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/Siwar-Ben-Mustapha/bank-fraud-bayesian-network.git
cd bank-fraud-bayesian-network
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

On Windows:

```bash
.venv\Scripts\activate
```

On macOS/Linux:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the script

```bash
python src/fraud_bayesian_network.py
```

This will print the prior/posterior probability analysis and the contradictory-evidence scenario comparison to the console, and regenerate both `bayesian_network_dag.png` and `scenario_comparison.png`.

## Requirements

Main libraries used:

* pyagrum
* matplotlib

## Key Takeaways

* Bayesian Networks are well suited to modeling fraud detection under uncertainty, combining transactional data with expert-defined conditional probabilities.
* Evidence propagation makes the reasoning process fully explainable — every posterior probability can be traced back to specific observed evidence.
* Under a suspicious transaction scenario (high amount, unusual location, suspicious time), fraud probability rises nearly 5x, from 15.3% to 75.8%.
* Contradictory evidence (e.g., a good client history despite red-flag behavior) is handled gracefully through probabilistic reasoning rather than a rigid binary rule.

## Limitations

* Conditional Probability Tables were manually defined based on expert judgment and domain literature, not learned from real transaction data.
* The model is not trained or validated on a real labeled fraud dataset.
* Temporal dynamics of evolving fraud patterns are not modeled (a Dynamic Bayesian Network could address this).
* The rule-based function generating the `F` CPT (`calcul_p_fraude`) is a simplified linear approximation, not derived from statistical estimation.

## Future Improvements

* Learn CPTs from real, labeled bank transaction data
* Add temporal modeling using a Dynamic Bayesian Network for evolving fraud campaigns
* Validate the model against real fraud/non-fraud labeled outcomes (precision, recall, ROC-AUC)
* Add a sensitivity analysis to identify which variables most influence the fraud probability
* Build an interactive dashboard for real-time evidence input and fraud probability visualization

## Course Context

This project was completed as part of the **Decision Theory Under Uncertainty** course, Master AIDA, Université Paris Dauphine-PSL, Academic Year 2025-2026.

Supervised by **Pr. Ben Amor Nahla**.

## Author

**Siwar Ben Mustapha**<br>
AI, Data Science & Agentic AI Student<br>
GitHub: https://github.com/Siwar-Ben-Mustapha<br>
LinkedIn: https://www.linkedin.com/in/siwar-ben-mustapha/
