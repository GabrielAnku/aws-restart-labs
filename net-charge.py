# Python3.11  
# Coding: utf-8  

# Store the human preproinsulin sequence in a variable called preproinsulin:  
preproInsulin = "malwmrllpllallalwgpdpaaafvnqhlcgshlvealylvcgergffytpktrreaedlqvgqvelgggpgagslqplalegslqkrgiveqcctsicslyqlenycn"  

# Store the remaining sequence elements of human insulin in variables:  
lsInsulin = "malwmrllpllallalwgpdpaaa"  
bInsulin = "fvnqhlcgshlvealylvcgergffytpkt"  
aInsulin = "giveqcctsicslyqlenycn"  
cInsulin = "rreaedlqvgqvelgggpgagslqplalegslqkr"  
insulin = bInsulin + aInsulin

# Exercise 1: Dictionary of pKa values for charge-contributing amino acids
pKR = {'y':10.07, 'c':8.18, 'k':10.53, 'h':6.00, 'r':12.48, 'd':3.65, 'e':4.25}

# Exercise 2: Using count() and list comprehension to find target amino acid frequencies
seqCount = ({x: float(insulin.count(x)) for x in ['y','c','k','h','r','d','e']})

# Exercise 3: Writing the net charge formula loop from pH 0 to 14
pH = 0
while (pH <= 14):
    # Mathematical ratio formula isolating positive and negative charge variants
    netCharge = (
        +(sum({x: ((seqCount[x]*(10**pKR[x]))/((10**pH)+(10**pKR[x]))) for x in ['k','h','r']}.values()))
        -(sum({x: ((seqCount[x]*(10**pH))/((10**pH)+(10**pKR[x]))) for x in ['y','c','d','e']}.values()))
    )
    
    # Print formatted output displaying pH level alongside its corresponding net charge
    print('{0:.2f}'.format(pH), f"Net Charge: {netCharge:.4f}")
    pH += 1