/* ================================================================
COBB-DOUGLAS PRODUCTION FUNCTION ANALYSIS
Sugar Industry Panel Data: 1990–2020
Y = Sugar Production | L = Total Workers | K = Capital Expenditure
================================================================ */

/* ── STEP 1: DATA ENTRY ─────────────────────────────────────── */
DATA sugar;
    INPUT YEAR Y L K;
    DATALINES;
1990  431838  20238  40496
1991  433713  20666  47881
1992  371225  21130  47622
1993  381211  22952  51936
1994  303292  23896  57392
1995  384171  25481  48588
1996  389138  28457  39249
1997  401810  28047  43814
1998  485000  29307  50111
1999  470788  29381  51833
2000  401984  29174  57243
2001  377438  29501  47794
2002  494249  28488  54010
2003  448489  28356  50468
2004  516803  28437  54191
2005  488997  28533  56537
2006  475870  28697  54621
2007  520404  29115  59201
2008  517867  29083  54465
2009  548207  30152  65774
2010  523852  30262  78517
2011  490210  30628  79000
2012  493937  31665  87340
2013  600179  32881  85857
2014  592868  31906  72180
2015  635674  32462  77830
2016  639741  32815  85781
2017  378111  32814  67709
2018  491097  32822  73080
2019  440935  31978  71525
2020  803788  30709  89680
;
RUN;

/* ── STEP 2: LOG TRANSFORMATION (Linearise Cobb-Douglas) ──── */
DATA sugar_log;
    SET sugar;
    lnY=LOG(Y); /* ln(Sugar Production)     */
    lnL=LOG(L); /* ln(Total Workers)         */
    lnK=LOG(K); /* ln(Capital Expenditure)   */
RUN;

PROC PRINT DATA=sugar_log;
    TITLE 'Raw + Log-Transformed Data';
RUN;

/* ── STEP 3: DESCRIPTIVE STATISTICS ─────────────────────────  */
PROC MEANS DATA=sugar_log N MEAN STD MIN MAX;
    VAR Y L K lnY lnL lnK;
    TITLE 'Descriptive Statistics – Sugar Industry (1990–2020)';
RUN;

/* ── STEP 4: CORRELATION MATRIX ──────────────────────────────  */
PROC CORR DATA=sugar_log NOSIMPLE;
    VAR lnY lnL lnK;
    TITLE 'Pearson Correlation – Log-Transformed Variables';
RUN;

/* ── STEP 5: COBB-DOUGLAS OLS REGRESSION ────────────────────  */

/*
Model: ln(Y) = ln(A) + β1*ln(L) + β2*ln(K) + ε
- Intercept = ln(A) = Total Factor Productivity
- β1        = Output elasticity of Labour
- β2        = Output elasticity of Capital
 */
PROC REG DATA=sugar_log;
    MODEL lnY=lnL lnK / CLB /* 95% Confidence intervals for β1 and β2  */ VIF
        /* Variance Inflation Factor (multicollinearity) */ DW
        /* Durbin-Watson (autocorrelation — time series) */ R;
        /* Residuals table                              */
    TITLE 'Cobb-Douglas OLS Regression Results (1990–2020)';
    RUN;
QUIT;

/* ── STEP 6: RETURNS TO SCALE TEST ──────────────────────────  */

/*
H0: β1 + β2 = 1  →  Constant Returns to Scale (CRS)
H1: β1 + β2 ≠ 1  →  Increasing or Decreasing Returns
 */
PROC REG DATA=sugar_log;
    MODEL lnY=lnL lnK;
    TEST lnL + lnK=1;
    TITLE 'Returns to Scale Test: H0: β1 + β2 = 1';
    RUN;
QUIT;

/* ── STEP 7: DIAGNOSTIC PLOTS ───────────────────────────────  */
PROC REG DATA=sugar_log PLOTS(MAXPOINTS=NONE)=(FitPlot ResidualPlot QQPlot);
    MODEL lnY=lnL lnK;
    TITLE 'Regression Diagnostic Plots – Cobb-Douglas';
    RUN;
QUIT;
