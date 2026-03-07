#Program 4.7: Probability Estimation
#Sample Space - total number of cards
cards = 52
# Outcomes - getting a card of king
king = 4

# Divide possible outcomes by the sample space
king_probability = king / cards
#probability rounded to two decimal places
king_round_probability = round(king_probability, 2)*100
print("\n\n PROBABILITY ESTIMATION")
print("------------------------------")
print("\n Sample Space (Total number of Cards) : ",cards)
print(" Expected  Possible Outcome (Card of King) : ", king)
print(" Probability of Getting Card of King : %.2f percent "%king_round_probability)

#Calculate odds and risks
odds = king_probability / (1 - king_probability)
risk = odds / (1+odds)
print(" Odds = %.3f"%odds)
print(" Risk = %.3f"%risk)
