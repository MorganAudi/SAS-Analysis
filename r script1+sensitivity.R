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
sigma <- 0.25
alpha    <- 0.12
mu    <- 0.02
delta    <- 0.02


R0 <- function(beta, sigma, alpha, mu, delta){
  (beta*sigma)/((sigma+mu)*(alpha+delta+mu))
}


R0(beta,sigma,alpha,mu,delta)
beta.seq <- seq(0.2,0.8,0.02)

R0.beta <- sapply(beta.seq,function(x)
  R0(x,sigma,alpha,mu,delta))

plot(beta.seq,R0.beta,
     type="l",
     lwd=2,
     col="blue",
     xlab="Transmission rate (beta)",
     ylab="R0",
     main="Sensitivity of R0 to beta")
r.seq <- seq(0.05,0.50,0.02)

R0.r <- sapply(r.seq,function(x)
  R0(beta,sigma,x,mu,delta))

plot(r.seq,R0.r,
     type="l",
     lwd=2,
     col="green",
     xlab="Recovery rate (r)",
     ylab="R0")
delta.seq <- seq(0.01,0.20,0.01)

R0.delta <- sapply(delta.seq,function(x)
  R0(beta,sigma,r,mu,x))

plot(delta.seq,R0.delta,
     type="l",
     lwd=2,
     col="purple",
     xlab="Disease mortality (delta)",
     ylab="R0")
mu.seq <- seq(0.005,0.10,0.005)

R0.mu <- sapply(mu.seq,function(x)
  R0(beta,sigma,r,x,delta))

plot(mu.seq,R0.mu,
     type="l",
     lwd=2,
     col="orange",
     xlab="Natural mortality (mu)",
     ylab="R0")
control <- seq(0,0.9,0.05)

R0.control <- sapply(control,function(c){
  
  beta.new <- beta*(1-c)
  
  R0(beta.new,sigma,alpha,mu,delta)
  
})

plot(control*100,
     R0.control,
     type="l",
     lwd=2,
     col="darkgreen",
     xlab="Transmission reduction (%)",
     ylab="R0",
     main="Management sensitivity")

