# Probability Density Function using Non-Linear Model

## 1. Introduction

This project focuses on estimating the parameters of a probability density function after applying a non-linear transformation to real-world data. The aim is to understand how transformation and statistical estimation techniques work together in practical scenarios.

**Project Workflow:**

```
Data Collection → Column Selection → Data Transformation → Parameter Estimation → Printing Results
```

---

## 2. Dataset Details

| Property | Details |
|---|---|
| **Dataset File** | `data.csv` |
| **Selected Column** | `no2` |

> - Missing values are removed before performing calculations.
> - Data is converted into numerical format for mathematical operations.

---

## 3. Data Transformation

The selected column values $x$ are transformed using the formula:

$$z = T(x) = x + a \sin(bx)$$

Where:
- `a` and `b` are constants derived from the roll number
- This ensures that each implementation produces slightly different transformed values
- The transformation introduces non-linearity into the dataset

---

## 4. Probability Density Function

After transformation, the following probability model is assumed:

$$p(z) = c \cdot e^{-\lambda(z - \mu)^2}$$

Where:

| Parameter | Description |
|---|---|
| $\lambda$ (lambda) | Controls the spread of the distribution |
| $\mu$ (mu) | Represents the central value (mean) |
| $c$ | Scaling constant |

---

## 5. Parameter Estimation

The parameters $(\lambda, \mu, c)$ are estimated using:

- **Maximum Likelihood Estimation (MLE)**
- **Minimization of the Negative Log-Likelihood function**
- **L-BFGS-B optimization algorithm**

The optimization process finds the parameter values that best fit the transformed data.

---

## 6. Objectives

- Apply non-linear transformation to real data
- Estimate unknown parameters using statistical techniques
- Implement numerical optimization
- Print optimal values of lambda, mu, and c

---

## 7. Output

The program prints:
- Estimated value of **Lambda**
- Estimated value of **Mu**
- Estimated value of **C**
- Convergence status of the optimization

**Example Output:**

```
Estimated Parameters:
Lambda = 0.00010102423320044736
Mu     = 25.808239987287866
C      = 1.0000046153960878
```

---

## 8. Conclusion

This project demonstrates how statistical modeling and optimization techniques can be used to estimate parameters of a probability distribution. It provides practical exposure to likelihood-based estimation methods and non-linear data transformation.
