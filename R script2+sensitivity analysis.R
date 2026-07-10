install.packages("epimdr")
library(deSolve)
install.packages("ReacTran")
library(ReacTran)
sugarcane_smut <- function(t, state, parms) {
  
  with(as.list(c(state, parms)), {
    
    dS <- -beta*S*I/N
    dE <- beta*S*I/N - sigma*E
    dI <- sigma*E - (alpha + mu + delta)*I
    dR <- alpha*I
    
    list(c(dS, dE, dI, dR))
    
  })
}
parameters <- c(
  beta = 0.48,
  sigma = 0.25,
  alpha = 0.12,
  mu = 0.02,
  delta = 0.02,
  N = 18000
)
initial <- c(
  S = 15300,
  E = 1500,
  I = 900,
  R = 300
)
R0 <- (parameters["beta"]*parameters["alpha"])/
  ((parameters["alpha"]+parameters["h"])*
     (parameters["r"]+parameters["h"]+parameters["mu"]))

R0

times <- seq(0, 50, by = 1)
out <- ode(
  y = initial,
  times = times,
  func = sugarcane_smut,
  parms = parameters
)
matplot(out[,1], out[,2:5],
        type = "l",
        lty = 1,
        lwd = 2,
        col = c("blue", "orange", "red", "green"),
        xlab = "Time (Weeks)",
        ylab = "Number of Sugarcane Plants",
        main = "SEIR Model of Sugarcane Smut Disease")

legend(
  "topright",
  legend = c("S", "E", "I", "R"),
  col = c("blue", "orange", "red", "green"),
  lty = 1,
  lwd = 2,
  bty = "n"
)

beta  <- 0.48
alpha <- 0.25
r     <- 0.12
mu    <- 0.02
h     <- 0.02


R0 <- (beta * alpha) / ((alpha + h) * (r + h + mu))

R0
S_beta  <- 1

S_alpha <- h/(alpha + h)

S_h <- -(h/(alpha + h)) - (h/(r + h + mu))

S_r <- -r/(r + h + mu)

S_mu <- -mu/(r + h + mu)

Sensitivity <- data.frame(
  Parameter = c("beta","alpha","h","r","mu"),
  Index = c(S_beta,S_alpha,S_h,S_r,S_mu)
)

print(Sensitivity)
barplot(
  Sensitivity$Index,
  names.arg = Sensitivity$Parameter,
  col = c("blue","orange","red","green","purple"),
  ylab = "Sensitivity Index",
  main = "Epidemiological Sensitivity Analysis of R0"
)

abline(h = 0, lty = 2)
