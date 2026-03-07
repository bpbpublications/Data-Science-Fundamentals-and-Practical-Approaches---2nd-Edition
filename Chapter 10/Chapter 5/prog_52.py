# Program 5.2: Bayesian Inference using coin toss data  
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import beta

# Observed data: 7 heads, 3 tails
heads = 7
tails = 3
total_flips = heads + tails
# Prior: Beta(1, 1) => Uniform (non-informative prior)
alpha_prior = 1
beta_prior = 1

# Posterior parameters: Beta(alpha + heads, beta + tails)
alpha_post = alpha_prior + heads
beta_post = beta_prior + tails

# Plot the prior and posterior distributions
x = np.linspace(0, 1, 1000)
prior = beta.pdf(x, alpha_prior, beta_prior)
posterior = beta.pdf(x, alpha_post, beta_post)
plt.plot(x, prior, 'k--', label='Prior: Beta(1,1)')
plt.plot(x, posterior, 'r-', label=f'Posterior: Beta({alpha_post},{beta_post})')
plt.title("Bayesian Updating: Coin Flip")
plt.xlabel("Probability of Heads")
plt.ylabel("Density")
plt.legend()
plt.grid(True)
plt.show()
# Bayes Factor: Comparing H0: p=0.5 vs H1: p!=0.5
# Using Savage-Dickey density ratio method (approximate)
posterior_at_0_5 = beta.pdf(0.5, alpha_post, beta_post)
prior_at_0_5 = beta.pdf(0.5, alpha_prior, beta_prior)
bayes_factor = posterior_at_0_5 / prior_at_0_5
print(f"Bayes Factor (BF₁₀): {bayes_factor:.3f}")

# Interpret using Jeffreys' scale
if bayes_factor < 1:
    interpretation = "Evidence favors H0 (fair coin)"
elif 1 <= bayes_factor < 3:
    interpretation = "Weak evidence for H1"
elif 3 <= bayes_factor < 10:
    interpretation = "Moderate evidence for H1"
elif 10 <= bayes_factor < 30:
    interpretation = "Strong evidence for H1"
elif 30 <= bayes_factor < 100:
    interpretation = "Very strong evidence for H1"
else:
    interpretation = "Decisive evidence for H1"
print(f"Interpretation: {interpretation}")
