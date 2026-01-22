# N-Player Quantum Public Goods Game on Calibrated Noise Models

This repository contains the implementation and experimental data for the paper: 
**"A Statistically Robust Analysis of the N-Player Quantum Public Goods Game on a Calibrated Noise Model"**.

## Overview
This project explores the **Quantum Advantage** in social dilemmas under realistic NISQ-era conditions. Unlike idealized simulations, this work utilizes a **calibrated noise model (IBM ibmq_manila)** to identify the specific scalability limits of entangled coordination.

## Key Features
* **Statistically Robust:** Includes repeated simulations with **95% confidence intervals**.
* **Noise-Aware:** Evaluates the impact of gate errors and decoherence on GHZ-state based coordination.
* **Scalability Analysis:** Evaluates player counts $N=4$ and $N=5$ to demonstrate the "break-even" point of quantum payoffs.

## Getting Started
1. Clone the repo: `git clone https://github.com/ktk811/quantum-pgg.git`
2. Install dependencies: `pip install -r requirements.txt`
3. Run the scripts to reproduce the payoff analysis vs. pot multipliers ($m=1.5, 2.0$).

## Citation
If you use this code for your research, please cite our paper:
> Paper ID 459: A Statistically Robust Analysis of the N-Player Quantum Public Goods Game on a Calibrated Noise Model.
> 
## Experimental Results
The following figure showcases the results obtained from our simulations using the **FakeManilaV2** calibrated noise model. 

![N-Player PGG Results](results.jpg)
