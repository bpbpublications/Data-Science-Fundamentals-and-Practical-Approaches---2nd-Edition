# -------------------------------
# Install Required Libraries
# -------------------------------
# pip install torch numpy

# -------------------------------
# Import Libraries
# -------------------------------
import torch
import torch.nn as nn
import torch.optim as optim
import numpy as np

# -------------------------------
# Define the KAN Layer
# -------------------------------
class KANLayer(nn.Module):
    """
    A simplified KAN layer using spline-like coefficients.
    Each input feature is transformed by a learnable spline (approximated here as linear).
    """
    def __init__(self, input_dim, output_dim, num_spline_coeffs=5):
        super(KANLayer, self).__init__()
        self.input_dim = input_dim
        self.output_dim = output_dim

        # Spline coefficients (ψ_{j,i})
        self.spline_coeffs = nn.Parameter(
            torch.randn(output_dim, input_dim, num_spline_coeffs) * 0.1
        )

    def forward(self, x):
        # x: (batch_size, input_dim)
        batch_size = x.shape[0]
        outputs = torch.zeros(batch_size, self.output_dim, device=x.device)

        # Simplified spline: only use the first coefficient as linear transformation
        for j in range(self.output_dim):
            for i in range(self.input_dim):
                outputs[:, j] += self.spline_coeffs[j, i, 0] * x[:, i]

        return outputs

# -------------------------------
# Define the Full KAN Model
# -------------------------------
class KAN(nn.Module):
    def __init__(self, input_dim, hidden_dim, output_dim):
        super(KAN, self).__init__()
        self.layer1 = KANLayer(input_dim, hidden_dim)
        self.layer2 = KANLayer(hidden_dim, output_dim)

    def forward(self, x):
        x = torch.relu(self.layer1(x))  # Optional non-linearity
        x = self.layer2(x)
        return x

# -------------------------------
# Generate Synthetic Data
# -------------------------------
# Toy function: y = sin(x1) + cos(x2)
X = torch.rand(1000, 2) * 4 - 2  # Uniform distribution [-2, 2]
y = torch.sin(X[:, 0]) + torch.cos(X[:, 1])
y = y.unsqueeze(1)  # Shape: (1000, 1)

# -------------------------------
# Initialize Model, Loss, Optimizer
# -------------------------------
model = KAN(input_dim=2, hidden_dim=10, output_dim=1)
criterion = nn.MSELoss()
optimizer = optim.Adam(model.parameters(), lr=0.01)

# -------------------------------
# Training Loop
# -------------------------------
epochs = 1000
for epoch in range(epochs):
    optimizer.zero_grad()
    outputs = model(X)
    loss = criterion(outputs, y)
    loss.backward()
    optimizer.step()

    if epoch % 100 == 0:
        print(f"Epoch {epoch}, Loss: {loss.item():.4f}")

# -------------------------------
# Test the Model
# -------------------------------
X_test = torch.tensor([[1.0, 0.5], [-1.0, 0.0]])
y_pred = model(X_test)
print("Predictions:", y_pred.detach().numpy())
