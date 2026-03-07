Program 5.5: Bootstrapping to estimate the Confidence Interval
import numpy as np
import matplotlib.pyplot as plt

# Create a simple dataset
data = np.array([5, 7, 8, 12, 15, 18, 22, 25, 30])

# Function to perform bootstrap resampling
def bootstrap_mean(data, num_samples=1000):
    means = []
    n = len(data)
    for _ in range(num_samples):
        sample = np.random.choice(data, size=n, replace=True)
        means.append(np.mean(sample))
    return np.array(means)

# Perform bootstrap
bootstrap_means = bootstrap_mean(data, num_samples=1000)

# Calculate 95% confidence interval
lower_bound = np.percentile(bootstrap_means, 2.5)
upper_bound = np.percentile(bootstrap_means, 97.5)

# Print results
print(f"Original Mean: {np.mean(data):.2f}")
print(f"Bootstrap 95% Confidence Interval: [{lower_bound:.2f}, {upper_bound:.2f}]")

# Plot the bootstrap distribution
plt.hist(bootstrap_means, bins=30, edgecolor='k', alpha=0.7)
plt.axvline(lower_bound, color='red', linestyle='dashed', linewidth=2, label=f'2.5% ({lower_bound:.2f})')
plt.axvline(upper_bound, color='red', linestyle='dashed', linewidth=2, label=f'97.5% ({upper_bound:.2f})')
plt.title('Bootstrap Distribution of the Mean')
plt.xlabel('Mean')
plt.ylabel('Frequency')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
