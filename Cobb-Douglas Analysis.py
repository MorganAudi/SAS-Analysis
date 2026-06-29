# ================================================================
#  COBB-DOUGLAS PRODUCTION FUNCTION ANALYSIS
#  Sugar Industry Panel Data: 1990–2020
#  Y = Sugar Production | L = Total Workers | K = Capital Expenditure
#
#  Model: ln(Y) = ln(A) + β1*ln(L) + β2*ln(K) + ε
# ================================================================

# ── INSTALL (run once in terminal if needed) ──────────────────────
# pip install pandas numpy matplotlib seaborn statsmodels

# ── LIBRARIES ─────────────────────────────────────────────────────
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.formula.api as smf
import statsmodels.api as sm
from statsmodels.stats.outliers_influence import variance_inflation_factor
from statsmodels.stats.stattools import durbin_watson


# ================================================================
# STEP 1: DATA ENTRY
# ================================================================

data = {
    'YEAR': list(range(1990, 2021)),
    'Y': [431838, 433713, 371225, 381211, 303292, 384171, 389138,
          401810, 485000, 470788, 401984, 377438, 494249, 448489,
          516803, 488997, 475870, 520404, 517867, 548207, 523852,
          490210, 493937, 600179, 592868, 635674, 639741, 378111,
          491097, 440935, 803788],
    'L': [20238, 20666, 21130, 22952, 23896, 25481, 28457, 28047,
          29307, 29381, 29174, 29501, 28488, 28356, 28437, 28533,
          28697, 29115, 29083, 30152, 30262, 30628, 31665, 32881,
          31906, 32462, 32815, 32814, 32822, 31978, 30709],
    'K': [40496, 47881, 47622, 51936, 57392, 48588, 39249, 43814,
          50111, 51833, 57243, 47794, 54010, 50468, 54191, 56537,
          54621, 59201, 54465, 65774, 78517, 79000, 87340, 85857,
          72180, 77830, 85781, 67709, 73080, 71525, 89680]
}

df = pd.DataFrame(data)


# ================================================================
# STEP 2: LOG TRANSFORMATION  (Linearise the Cobb-Douglas model)
# ================================================================

df['lnY'] = np.log(df['Y'])   # ln(Sugar Production)
df['lnL'] = np.log(df['L'])   # ln(Total Workers)
df['lnK'] = np.log(df['K'])   # ln(Capital Expenditure)

print("=" * 65)
print("   RAW + LOG-TRANSFORMED DATA")
print("=" * 65)
print(df.to_string(index=False))


# ================================================================
# STEP 3: DESCRIPTIVE STATISTICS
# ================================================================

print("\n" + "=" * 65)
print("   DESCRIPTIVE STATISTICS")
print("=" * 65)
print(df[['Y', 'L', 'K', 'lnY', 'lnL', 'lnK']].describe().round(4))


# ================================================================
# STEP 4: CORRELATION MATRIX
# ================================================================

print("\n" + "=" * 65)
print("   PEARSON CORRELATION MATRIX  (Log-Transformed Variables)")
print("=" * 65)
corr = df[['lnY', 'lnL', 'lnK']].corr().round(4)
print(corr)


# ================================================================
# STEP 5: COBB-DOUGLAS OLS REGRESSION
#   Model: ln(Y) = ln(A) + β1*ln(L) + β2*ln(K) + ε
#   Intercept = ln(A) → Total Factor Productivity
#   β1        → Output elasticity of Labour
#   β2        → Output elasticity of Capital
# ================================================================

model = smf.ols('lnY ~ lnL + lnK', data=df).fit()

print("\n" + "=" * 65)
print("   COBB-DOUGLAS OLS REGRESSION RESULTS")
print("=" * 65)
print(model.summary())


# ── VIF  (Multicollinearity check) ───────────────────────────────

print("\n" + "=" * 65)
print("   VARIANCE INFLATION FACTOR (VIF)")
print("=" * 65)

X_vif = df[['lnL', 'lnK']].copy()
X_vif.insert(0, 'const', 1)

vif_df = pd.DataFrame({
    'Variable': ['lnL', 'lnK'],
    'VIF'     : [variance_inflation_factor(X_vif.values, 1),
                 variance_inflation_factor(X_vif.values, 2)]
})
print(vif_df.round(4))
print("Rule of Thumb: VIF > 10 = multicollinearity problem")


# ── Durbin-Watson  (Autocorrelation check — important for time series) ──

dw = durbin_watson(model.resid)
print(f"\nDurbin-Watson Statistic : {dw:.4f}")
print("Interpretation          : ~2.0 = No autocorrelation")
print("                          <1.5 or >2.5 = Possible autocorrelation")


# ================================================================
# STEP 6: RETURNS TO SCALE TEST
#   H0: β1 + β2 = 1  →  Constant Returns to Scale  (CRS)
#   H1: β1 + β2 ≠ 1  →  Increasing or Decreasing Returns to Scale
# ================================================================

b1  = model.params['lnL']
b2  = model.params['lnK']
rts = b1 + b2

f_test = model.f_test("lnL + lnK = 1")

print("\n" + "=" * 65)
print("   RETURNS TO SCALE TEST")
print("   H0: β1 + β2 = 1   (Constant Returns to Scale)")
print("=" * 65)
print(f"β1  – Labour elasticity  :  {b1:.4f}")
print(f"β2  – Capital elasticity :  {b2:.4f}")
print(f"β1 + β2                  :  {rts:.4f}")
fval = float(np.atleast_1d(f_test.fvalue).flat[0])
print(f"F-statistic              :  {fval:.4f}")
print(f"p-value                  :  {f_test.pvalue:.4f}")

if   rts > 1:  verdict = "INCREASING Returns to Scale  (IRS) — output grows faster than inputs"
elif rts < 1:  verdict = "DECREASING Returns to Scale  (DRS) — output grows slower than inputs"
else:          verdict = "CONSTANT Returns to Scale    (CRS) — output grows proportionally"

print(f"\nConclusion:  {verdict}")

if f_test.pvalue > 0.05:
    print("             Fail to reject H0 — evidence supports CRS at 5% significance")
else:
    print("             Reject H0 — evidence against CRS at 5% significance")


# ================================================================
# STEP 7: DIAGNOSTIC PLOTS
# ================================================================

fig, axes = plt.subplots(2, 3, figsize=(16, 10))
fig.suptitle(
    'Cobb-Douglas Production Function  –  Diagnostic Plots\n'
    'Sugar Industry  (1990–2020)',
    fontsize=13, fontweight='bold'
)

# ── Plot 1: Actual vs Fitted ──────────────────────────────────────
axes[0, 0].scatter(model.fittedvalues, df['lnY'],
                   color='steelblue', edgecolors='black', alpha=0.75, s=60)
ref = [df['lnY'].min(), df['lnY'].max()]
axes[0, 0].plot(ref, ref, 'r--', lw=2, label='Perfect fit')
axes[0, 0].set(xlabel='Fitted  ln(Y)', ylabel='Actual  ln(Y)',
               title='Actual vs Fitted Values')
axes[0, 0].legend(fontsize=8)
axes[0, 0].grid(True, alpha=0.3)

# ── Plot 2: Residuals vs Fitted ───────────────────────────────────
axes[0, 1].scatter(model.fittedvalues, model.resid,
                   color='darkorange', edgecolors='black', alpha=0.75, s=60)
axes[0, 1].axhline(0, color='red', linestyle='--', lw=2)
axes[0, 1].set(xlabel='Fitted Values', ylabel='Residuals',
               title='Residuals vs Fitted')
axes[0, 1].grid(True, alpha=0.3)

# ── Plot 3: Q-Q Plot  (Normality of residuals) ───────────────────
sm.qqplot(model.resid, line='s', ax=axes[0, 2], alpha=0.75)
axes[0, 2].set_title('Q-Q Plot  (Normality of Residuals)')
axes[0, 2].grid(True, alpha=0.3)

# ── Plot 4: Correlation Heatmap ───────────────────────────────────
sns.heatmap(corr, annot=True, cmap='coolwarm', center=0,
            ax=axes[1, 0], fmt='.3f', linewidths=0.5, annot_kws={'size': 11})
axes[1, 0].set_title('Correlation Heatmap  (Log Variables)')

# ── Plot 5: Sugar Production over Time ───────────────────────────
axes[1, 1].plot(df['YEAR'], df['Y'], color='green',
                marker='o', markersize=5, lw=2)
axes[1, 1].set(xlabel='Year', ylabel='Sugar Production  (Y)',
               title='Sugar Production Over Time  (1990–2020)')
axes[1, 1].grid(True, alpha=0.3)

# ── Plot 6: Residuals over Time  (visual autocorrelation check) ──
axes[1, 2].plot(df['YEAR'], model.resid, color='purple',
                marker='s', markersize=4, lw=2)
axes[1, 2].axhline(0, color='red', linestyle='--', lw=2)
axes[1, 2].set(xlabel='Year', ylabel='Residuals',
               title='Residuals Over Time')
axes[1, 2].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('cobb_douglas_diagnostics.png', dpi=150, bbox_inches='tight')
plt.show()

print("\n✓ Plot saved as: cobb_douglas_diagnostics.png")
print("\n✓ Analysis complete.")