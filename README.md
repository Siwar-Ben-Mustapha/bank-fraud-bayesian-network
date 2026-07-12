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