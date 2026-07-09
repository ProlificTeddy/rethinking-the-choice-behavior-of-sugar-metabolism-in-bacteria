# Rethinking the Choice Behavior of Sugar Metabolism in Bacteria

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python Version](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![Research Paper](https://img.shields.io/badge/Research-Paper-blue.svg)](https://arxiv.org/pdf/2607.07677v1)
[![Build Status](https://img.shields.io/badge/Status-Complete-brightgreen.svg)]()

---

## Overview

This repository contains the implementation of the research paper **"Rethinking the Choice Behavior of Sugar Metabolism in Bacteria"** by Jeffrey D. Varner. The paper revisits the cybernetic model of microbial growth and reformulates it as a microeconomic consumer choice problem. The central idea is that bacterial cells allocate their limited proteome budget among competing catabolic enzymes to maximize growth utility, subject to a budget constraint. This approach provides a geometric and economic perspective on sequential substrate utilization (diauxic growth) and simultaneous substrate consumption.

The implementation is designed to simulate the linear programming (LP)-based decision-making process described in the paper, reproducing experimental observations of diauxic and triauxic growth in bacteria such as *Klebsiella oxytoca*.

---

## Core Idea

The paper introduces a novel interpretation of microbial sugar metabolism:

1. **Economic Framework**: The enzyme synthesis control in bacteria is modeled as a linear programming (LP) problem, where the cell maximizes growth utility under a linear proteome budget constraint.
2. **Sequential vs. Simultaneous Consumption**:
   - **Sequential Substrate Use (Diauxic Growth)**: Occurs when the iso-utility line's slope differs from the budget constraint's slope, leading to a corner solution where the entire proteome budget is allocated to the most profitable enzyme.
   - **Simultaneous Substrate Use**: Occurs when the slopes coincide, resulting in a degenerate solution where the budget is spread across multiple enzymes.
3. **Experimental Validation**: The LP-derived cybernetic variables successfully reproduce diauxic and triauxic growth patterns observed in bacterial batch cultures, using parameters estimated from single-substrate experiments.

---

## How It Works

The implementation follows the methodology outlined in the paper:

1. **Linear Programming Formulation**:
   - The bacterial cell's decision-making process is modeled as an LP problem:
     - **Objective Function**: Maximize growth utility (linear function of enzyme activity).
     - **Constraint**: Proteome budget (linear constraint on enzyme synthesis resources).
   - The LP is solved to determine the optimal allocation of the proteome budget among catabolic enzymes.

2. **Simulation of Growth Dynamics**:
   - The script simulates bacterial growth on various sugar mixtures (e.g., glucose-xylose, glucose-xylose-lactose).
   - It predicts diauxic and triauxic growth patterns based on the profitability of substrates and proteome allocation.

3. **Key Features**:
   - Reproduces sequential substrate utilization (corner solutions).
   - Identifies conditions for simultaneous substrate consumption (degenerate solutions).
   - Uses experimentally derived parameters for realistic modeling.

---

## Installation

To use this implementation, ensure you have Python 3.8 or higher installed. Then, clone the repository and install the required dependencies:

```bash
git clone https://github.com/yourusername/sugar-metabolism-bacteria.git
cd sugar-metabolism-bacteria
pip install -r requirements.txt
```

---

## Usage

The main script for running simulations is `implementation.py`. Below are the instructions for using the script:

### Running Simulations

To simulate bacterial growth on a sugar mixture, run the script with the desired parameters:

```bash
python implementation.py --substrates glucose xylose lactose --parameters params.json
```

#### Arguments:
- `--substrates`: List of sugars in the mixture (e.g., `glucose xylose lactose`).
- `--parameters`: Path to a JSON file containing model parameters (e.g., enzyme efficiencies, proteome budget).

### Example Parameters File (`params.json`):
```json
{
    "proteome_budget": 100,
    "substrates": {
        "glucose": {"efficiency": 1.2, "profitability": 0.8},
        "xylose": {"efficiency": 0.9, "profitability": 0.6},
        "lactose": {"efficiency": 1.0, "profitability": 0.7}
    }
}
```

### Output

The script generates the following outputs:
- **Growth Dynamics**: A time-series plot showing substrate consumption and bacterial growth.
- **Proteome Allocation**: A bar chart illustrating enzyme synthesis resource allocation.
- **Log File**: Detailed logs of the LP solution and simulation results.

---

## Example

To simulate diauxic growth on glucose and xylose:

```bash
python implementation.py --substrates glucose xylose --parameters params.json
```

Expected output:
- Sequential consumption of glucose followed by xylose.
- Growth dynamics plot saved as `output/growth_dynamics.png`.

---

## Dependencies

- Python 3.8+
- NumPy
- SciPy
- Matplotlib
- JSON

---

## Contributing

Contributions are welcome! If you'd like to improve the implementation or add new features, feel free to submit a pull request. Please ensure your code adheres to the repository's coding standards.

---

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

## References

- Jeffrey D. Varner, "Rethinking the Choice Behavior of Sugar Metabolism in Bacteria", [arXiv:2607.07677v1](https://arxiv.org/pdf/2607.07677v1).
- Ramkrishna, Kompala, and Tsao, "Cybernetic Model of Microbial Growth".

---

## Contact

For questions or feedback, please contact [your-email@example.com](mailto:your-email@example.com).

Happy coding! 🚀