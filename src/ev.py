

def implied_odds(odds):
    if odds > 0:
        return [1 / o for o in odds]


#baseline method provided by oddspapi
def devig_proportinal(odds):

    implied = implied_odds(odds)

    booksum = sum(implied)
    
    fair_probs = [p/booksum for p in implied]

    return [round(1/p,3) for p in fair_probs]


"""
power method, corrects longshot bias, raises each implied probability to
an exponent k, chosen so the results sum to exactly 1. 
Raising a small number to a power above 1 shrinks it faster than a larger one,
more vig comes off the longshot
"""
def devig_power(odds):
    
    implied = implied_odds(odds)

    lo, hi = 0.5, 3.0

    for _ in range(200):
        k = (lo + hi) / 2
        if sum(p**k for p in implied) - 1 > 0:
            lo = k
        else:
            hi = k
    fair_prob = [p**k for p in implied]
    return[round(1/p, 3) for p in fair_prob]



"""
shin method, models the vig as the book's insurance against insider-informed bettors,
solving for the proportion z informed money.
Sits between proportional and power, used moth often to form a consensus
"""

def devig_shin(odds):

    b = implied_odds(odds)
    B = sum(b)

    def probs(z):
        return [(z * z + 4 * (1-z) * (bi*bi)/B) ** 0.5 - z / (2*(1-z)) for bi in b]
    
    lo, hi = 1e-9, 0.5

    for _ in range(200):
        z= (lo + hi) / 2
        if sum(probs(z)) - 1 > 0:
            lo = z
        else:
            hi = z
    return [round(1/p,3) for p in probs(z)]
