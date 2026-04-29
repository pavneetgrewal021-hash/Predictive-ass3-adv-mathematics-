# Import libraries
import pandas as pd
import numpy as np
from scipy.optimize import minimize

# Roll number
roll_no = 102303622

# Reading the data
df = pd.read_csv("archive/data.csv", encoding="latin1")

# Taking NO2 column and removing missing values
x_values = df["no2"].dropna()
x_values = np.array(x_values, dtype=float)

# Creating transformation constants using roll number
a = 0.05 * (roll_no % 7)
b = 0.3 * ((roll_no % 5) + 1)

# Applying transformation
z_values = x_values + a * np.sin(b * x_values)


# Defining negative log likelihood function
def nll(params):

    lam = params[0]
    mu = params[1]
    c = params[2]

    # To avoid invalid values
    if lam <= 0 or c <= 0:
        return 10**10

    # Calculating pdf
    pdf_values = c * np.exp(-lam * (z_values - mu) ** 2)

    # Avoid log(0)
    pdf_values[pdf_values < 1e-10] = 1e-10

    # Return negative log likelihood
    return -np.sum(np.log(pdf_values))


# Initial guesses
lam_initial = 1 / (2 * np.var(z_values))
mu_initial = np.mean(z_values)
c_initial = 1

initial_guess = [lam_initial, mu_initial, c_initial]

# Optimization
result = minimize(nll, initial_guess, method="L-BFGS-B")

# Extracting estimated parameters
lam_est = result.x[0]
mu_est = result.x[1]
c_est = result.x[2]

print("Estimated Parameters:")
print("Lambda =", lam_est)
print("Mu =", mu_est)
print("C =", c_est)
