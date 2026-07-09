import numpy as np
import torch
from torch.optim import linprog

def microbial_growth_lp(profitabilities, budget):
    """
    Solve the linear programming problem for microbial growth.

    Args:
        profitabilities (torch.Tensor): Profitabilities of substrates (1D tensor).
        budget (float): Total proteome budget.

    Returns:
        torch.Tensor: Allocation of proteome budget among substrates.
    """
    num_substrates = len(profitabilities)
    
    # Objective function: maximize profitabilities
    c = -profitabilities  # Negative because linprog minimizes by default
    
    # Constraints: sum of allocations <= budget
    A = torch.ones((1, num_substrates))
    b = torch.tensor([budget], dtype=torch.float32)
    
    # Bounds: allocations >= 0
    bounds = [(0, None) for _ in range(num_substrates)]
    
    # Solve the linear programming problem
    result = linprog(c.numpy(), A_ub=A.numpy(), b_ub=b.numpy(), bounds=bounds, method='highs')
    
    if result.success:
        return torch.tensor(result.x, dtype=torch.float32)
    else:
        raise ValueError("Linear programming did not converge.")

if __name__ == '__main__':
    # Dummy data for testing
    profitabilities = torch.tensor([0.8, 0.6, 0.4], dtype=torch.float32)  # Profitabilities of glucose, xylose, lactose
    budget = 1.0  # Total proteome budget
    
    allocation = microbial_growth_lp(profitabilities, budget)
    print("Proteome allocation:", allocation)