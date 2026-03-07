# -------------------------------
# Install Required Libraries
# -------------------------------
# pip install torch torchvision matplotlib

# -------------------------------
# Import Libraries
# -------------------------------
import torch
import torch.nn as nn
import torchvision
import torchvision.transforms as transforms
from torch.utils.data import DataLoader
import matplotlib.pyplot as plt

# -------------------------------
# Device Configuration
# -------------------------------
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')

# -------------------------------
# Hyperparameters
# -------------------------------
latent_size = 64      # Size of the latent vector (input to Generator)
hidden_size = 256
image_size = 784      # 28 x 28 images flattened
batch_size = 100
num_epochs = 50
learning_rate = 0.0002

# -------------------------------
# Image Preprocessing
# -------------------------------
transform = transforms.Compose([
    transforms.ToTensor(),
    transforms.Normalize((0.5,), (0.5,))  # Scale images to [-1, 1]
])

# -------------------------------
# Load MNIST Dataset
# -------------------------------
mnist = torchvision.datasets.MNIST(root='.', train=True, transform=transform, download=True)
data_loader = DataLoader(dataset=mnist, batch_size=batch_size, shuffle=True)

# -------------------------------
# Define Discriminator
# -------------------------------
D = nn.Sequential(
    nn.Linear(image_size, hidden_size),
    nn.LeakyReLU(0.2),
    nn.Linear(hidden_size, 1),
    nn.Sigmoid()
).to(device)

# -------------------------------
# Define Generator
# -------------------------------
G = nn.Sequential(
    nn.Linear(latent_size, hidden_size),
    nn.ReLU(),
    nn.Linear(hidden_size, image_size),
    nn.Tanh()  # Output scaled between [-1, 1]
).to(device)

# -------------------------------
# Loss Function and Optimizers
# -------------------------------
criterion = nn.BCELoss()
d_optimizer = torch.optim.Adam(D.parameters(), lr=learning_rate)
g_optimizer = torch.optim.Adam(G.parameters(), lr=learning_rate)

# Labels
real_label = 1.
fake_label = 0.

# -------------------------------
# Training Loop
# -------------------------------
for epoch in range(num_epochs):
    for i, (images, _) in enumerate(data_loader):
        images = images.reshape(batch_size, -1).to(device)

        # ----------------------
        # Train Discriminator
        # ----------------------
        # Real images
        real_labels = torch.full((batch_size, 1), real_label, device=device)
        outputs = D(images)
        d_loss_real = criterion(outputs, real_labels)
        real_score = outputs

        # Fake images
        z = torch.randn(batch_size, latent_size).to(device)
        fake_images = G(z)
        fake_labels = torch.full((batch_size, 1), fake_label, device=device)
        outputs = D(fake_images.detach())
        d_loss_fake = criterion(outputs, fake_labels)
        fake_score = outputs

        # Total discriminator loss
        d_loss = d_loss_real + d_loss_fake
        D.zero_grad()
        d_loss.backward()
        d_optimizer.step()

        # ----------------------
        # Train Generator
        # ----------------------
        outputs = D(fake_images)
        g_loss = criterion(outputs, real_labels)  # Generator tries to fool D
        G.zero_grad()
        g_loss.backward()
        g_optimizer.step()

    # Print Loss
    print(f"Epoch [{epoch+1}/{num_epochs}], D Loss: {d_loss.item():.4f}, G Loss: {g_loss.item():.4f}")

    # ----------------------
    # Visualize Samples Every 10 Epochs
    # ----------------------
    if (epoch + 1) % 10 == 0:
        with torch.no_grad():
            z = torch.randn(64, latent_size).to(device)
            fake_images = G(z).reshape(-1, 1, 28, 28)
            grid = torchvision.utils.make_grid(fake_images, nrow=8, normalize=True)
            plt.imshow(grid.permute(1, 2, 0).cpu().numpy())
            plt.title(f"Epoch {epoch+1}")
            plt.axis('off')
            plt.show()
