# Capsule Network Implementation in Python (PyTorch)
import torch
import torch.nn.functional as F

# ------------------------------------------------------
# Squash Function for Capsule Outputs
# ------------------------------------------------------
def squash(s, dim=-1, epsilon=1e-7):
    """
    Non-linear squashing function to scale vectors to length between 0 and 1.
    
    Args:
        s (torch.Tensor): Input tensor (capsule outputs)
        dim (int): Dimension along which to compute the norm
        epsilon (float): Small value to avoid division by zero

    Returns:
        torch.Tensor: Squashed output tensor
    """
    s_norm_sq = (s ** 2).sum(dim=dim, keepdim=True)
    s_norm = torch.sqrt(s_norm_sq + epsilon)
    return (s_norm_sq / (1.0 + s_norm_sq)) * (s / s_norm)


# ------------------------------------------------------
# Dynamic Routing Algorithm
# ------------------------------------------------------
def dynamic_routing(u_hat, num_iterations=3):
    """
    Dynamic routing between capsules.
    
    Args:
        u_hat (torch.Tensor): Predicted vectors from lower-level capsules
                              Shape: [batch, num_lower_caps, num_upper_caps, dim_upper_caps]
        num_iterations (int): Number of routing iterations

    Returns:
        torch.Tensor: Output vectors of upper-level capsules
    """
    batch_size, num_lower_caps, num_upper_caps, dim_caps = u_hat.size()
    
    # Initialize routing logits
    b_ij = torch.zeros(batch_size, num_lower_caps, num_upper_caps, device=u_hat.device)
    
    for r in range(num_iterations):
        # Compute coupling coefficients
        c_ij = F.softmax(b_ij, dim=2)  # shape: [batch, num_lower, num_upper]
        c_ij = c_ij.unsqueeze(-1)      # shape: [batch, num_lower, num_upper, 1]
        
        # Weighted sum over lower capsules
        s_j = (c_ij * u_hat).sum(dim=1)  # shape: [batch, num_upper_caps, dim_upper_caps]
        v_j = squash(s_j)                 # squash to get output of upper capsules
        
        if r < num_iterations - 1:
            # Update routing logits
            b_ij = b_ij + (u_hat @ v_j.unsqueeze(-1)).squeeze(-1)
    
    return v_j


# ------------------------------------------------------
# Test Dynamic Routing with Random Inputs
# ------------------------------------------------------
batch_size = 1
num_lower_caps = 3
num_upper_caps = 2
dim_upper_caps = 4

torch.manual_seed(0)
u_hat = torch.randn(batch_size, num_lower_caps, num_upper_caps, dim_upper_caps)

# Run dynamic routing
v_j = dynamic_routing(u_hat)

# Print the results
print("Output capsule vectors v_j:\n", v_j)
print("Shape:", v_j.shape)
