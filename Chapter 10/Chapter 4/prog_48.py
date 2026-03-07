#Program 4.8: Bayesian Probability
print("\n BAYESIAN PROBABILITY ")
print("-------------------------- \n");

# likelihood = probability of patients suffering from headache is having dengue
likelihood = 0.70
# prior = probability of dengue
prior = 0.05
# evidence = probability of headache
evidence = 0.12
print("Evidence of patients having headache = ", evidence)
print("Evidence of patients having dengue   = ", prior)
print("Probability of patients having headache in dengue = ",likelihood)

# find posterior = probability of dengue given headache symptom
posterior = likelihood * prior / evidence
posterior=posterior*100
print("\n Therefore, Probability of patients having dengue if symptom of headache = %.3f percent"%posterior)
