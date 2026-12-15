import math

def Q(x):
	return 0.5 * math.erfc(x/math.sqrt(2))
	
import numpy as np
import matplotlib.pyplot as plt
def p3_2b():
	A = 5
	N = 500
	tau = np.linspace(1,4,N)
	sigma = 1.581
	pr_error = np.array([Q((-tau[i]+A)/sigma) * (2/3)+ Q((tau[i]/sigma)) * (1/3) for i in range(N)])
	plt.plot(tau,pr_error,"x-")
	plt.grid()
	plt.xlabel(r"$\tau$")
	plt.ylabel("Pr[error]")
	plt.title("Probability of error at different thresholds")
	print(tau[np.argmin(pr_error)])
	plt.show()

def p3_2_2a():
	A = 5
	N = 25
	tau = np.linspace(1,4,N)
	sigma = 1.581
	pfa = np.array([Q(tau[i]/sigma) for i in range(N)])
	pd = np.array([1-Q((-tau[i]+A)/sigma) for i in range(N)])
	plt.plot(pfa,pd,"x-")
	plt.grid()
	plt.xlabel(r"$p_{fa}$")
	plt.ylabel(r"$p_d$")
	plt.title("reciever operating characteristic")
	plt.show()
	
G = lambda N,mu,sigma: np.random.randn(N)*sigma + mu

def calc_hat(H_hat,h0,h1,tau,N):
	H_hat[0:N] = h0-tau > 0
	H_hat[N:] = h1-tau > 0
	e0 = np.sum(H_hat[0:N]) / N
	e1 = (N - np.sum(H_hat[N:])) / N
	return e1,e0
	
def p3_2_3():
	N = 1000
	mu0 = 0
	mu1 = 5
	sigma = np.sqrt(2.5)
	h0 = G(N,mu0,sigma)
	h1 = G(N,mu1,sigma)
	H_hat = np.zeros(2*N)
	tau = 2.5
	e1_hat, e0_hat = calc_hat(H_hat,h0,h1,tau,N)
	print(e1_hat, e0_hat)
	
def foo():
	tau = np.array([2.5])
	sigma = 1.581
	pr_error = np.array([Q((-tau[i]+mu1)/sigma) * (1/2)+ Q((tau[i]/sigma)) * (1/2) for i in range(N)])
	pfa = np.array([Q(tau[i]/sigma) for i in range(N)])
	pd = np.array([1-Q((-tau[i]+mu1)/sigma) for i in range(N)])


	
p3_2_3()
