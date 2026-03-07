# Setup
import torch
import torch.nn as nn
import torch.nn.functional as F
import torch.optim as optim
import numpy as np

# -------------------------------
# Reproducibility
# -------------------------------
torch.manual_seed(0)
np.random.seed(0)

# -------------------------------
# Define the Subnetwork (Feature Extractor)
# -------------------------------
class SiameseSubNet(nn.Module):
    def __init__(self):
        super(SiameseSubNet, self).__init__()
        self.fc = nn.Sequential(
            nn.Linear(10, 16),
            nn.ReLU(),
            nn.Linear(16, 8)
        )

    def forward(self, x):
        return self.fc(x)

# -------------------------------
# Contrastive Loss Function
# -------------------------------
class ContrastiveLoss(nn.Module):
    """
    Contrastive loss for Siamese Network
    label: 0 = similar, 1 = dissimilar
    """
    def __init__(self, margin=1.0):
        super(ContrastiveLoss, self).__init__()
        self.margin = margin

    def forward(self, output1, output2, label):
        euclidean_distance = F.pairwise_distance(output1, output2)
        loss = torch.mean(
            (1 - label) * torch.pow(euclidean_distance, 2) + 
            label * torch.pow(torch.clamp(self.margin - euclidean_distance, min=0.0), 2)
        )
        return loss

# -------------------------------
# Create Dummy Data Inputs
# -------------------------------
# 4 samples, 10 features each
input1 = torch.tensor(np.random.rand(4, 10), dtype=torch.float32)
input2 = torch.tensor(np.random.rand(4, 10), dtype=torch.float32)

# Labels: 0 = similar, 1 = dissimilar
labels = torch.tensor([0, 1, 0, 1], dtype=torch.float32)

# -------------------------------
# Initialize Model, Optimizer, and Loss
# -------------------------------
model = SiameseSubNet()
optimizer = optim.Adam(model.parameters(), lr=0.01)
criterion = ContrastiveLoss(margin=1.0)

# -------------------------------
# Forward Pass, Loss Computation, Backward Pass
# -------------------------------
output1 = model(input1)
output2 = model(input2)

loss = criterion(output1, output2, labels)

optimizer.zero_grad()
loss.backward()
optimizer.step()

print(f"Loss: {loss.item():.4f}")
