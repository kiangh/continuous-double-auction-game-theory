# Continuous Double Auction Simulation using Game Theory
**Bachelor’s Thesis Project**

## Overview
This repository contains the implementation of my **Bachelor’s Thesis**, which focuses on the **design, simulation, and analysis of a Continuous Double Auction (CDA)** using **Game Theory**.

The project models a two‑sided market with strategic buyers and sellers and studies how rational agents behave under different bidding strategies. The implementation bridges **economic theory** and **computational simulation**, providing both analytical and interactive components.

---

## Research Motivation
Continuous Double Auctions are widely used in real‑world markets (e.g., stock exchanges).  
This project aims to:
- Understand strategic behavior in two‑sided markets
- Analyze equilibrium outcomes using game‑theoretic concepts
- Evaluate market efficiency and profit distribution through simulation

---

## Theoretical Foundations
The project is grounded in:
- **Game Theory**
  - Nash Equilibrium
  - Best Response Functions
- **Auction Theory**
  - Continuous Double Auction mechanisms
  - Buyer–Seller interaction dynamics
- **Optimization & Utility Theory**
  - Profit maximization
  - Strategy comparison and dominance-

## Core Components

### 1. Auction Engine
- Implements a **Continuous Double Auction**
- Supports dynamic bid and ask submissions
- Matches buyers and sellers in real time
- Records transaction prices and volumes

### 2. Strategic Agent Modeling
- Buyers and sellers modeled as **rational agents**
- Profit and utility functions defined per agent
- Strategy updates based on **best response dynamics**
- Convergence behavior toward equilibrium analyzed

### 3. API Interface
- Auction logic exposed through an API‑style layer
- Enables automated experiments and external interaction
- Designed for extensibility and reuse

### 4. Interactive Visualization
- Implemented using **Streamlit**
- Visualizes:
  - Bid/ask evolution
  - Market prices
  - Agent profits
- Allows parameter changes to observe market behavior live

---

## Key Findings
- Rational strategies tend to converge toward equilibrium outcomes
- Profit distribution depends strongly on bidding behavior
- Market efficiency varies with agent strategy selection
- Simulation results align with theoretical expectations from auction theory

---

## Bachelor’s Thesis Document
**Title (Persian):**  
پیاده‌سازی یک طراحی مزایده با استفاده از نظریه بازی‌ها

The thesis includes:
- Formal mathematical modeling
- Strategy analysis
- Experimental results
- Discussion of limitations and future work

---

## Technologies Used
- Python
- Jupyter Notebook
- Game Theory & Auction Theory
- Streamlit
- NumPy, Pandas, Matplotlib

---

## How to Run
```bash
pip install -r requirements.txt
streamlit run Streamlit.py

