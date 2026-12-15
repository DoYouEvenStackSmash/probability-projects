import numpy as np
import matplotlib.pyplot as plt
def a():
	#simulation
	N = 100000
	n = 12
	p = 0.5109
	M = np.random.rand(N,n) > (1-p)
	k = np.sum(M,axis=1)
	h = np.bincount(k)/N
	#theoretical
	#f_K(k) = \binom{n}{k}\cdotp^k\cdot\left(1-p\right)^{N-k}
	fac = np.arange(n+1)
	fac[0] = 1
	fac = np.cumprod(fac)
	k_base = np.arange(n+1)
	combo = fac[-1] / (fac[k_base] * fac[n - k_base])
	fk = combo[k_base] * np.power(p,k_base) * np.power(1-p,n-k_base)
	
	#CDF
	c_h = np.cumsum(h)
	#_fk = 
	plt.quiver(k_base, np.zeros(n+1), np.zeros(n+1), fk, scale=1, angles='xy', scale_units='xy',pivot="tail")
	plt.bar(np.arange(h.shape[0]),h,width=1.0,edgecolor="black",alpha=0.5)
	
	#,c="r")
	plt.grid()
	plt.ylabel("Pr[k]")
	plt.xlabel("k")
	plt.legend([r"$f_K(k)$","sim"])
	plt.title(f"Binomial distribution, n={n} p={p}\n"+r"PMF: $f_K(k) = \binom{N}{k} \cdot p^k \cdot \left(1-p\right)^{N-k}$", fontsize=10)
	plt.show()
	plt.close()
	
def b():
	N = 10000
	n = 80
	p = 0.0125
	T = np.random.rand(N,n) < p
	M = np.sum(T,axis=1)
	h = np.bincount(M)/N
	
	k_base = np.arange(n+1)
	k_base[0] = 1
	kfac = np.cumprod(k_base)
	k_base[0] = 0
	fk = 1 / kfac * np.exp(-1)
	plt.bar(np.arange(h.shape[0]),h,width=1.0,edgecolor="black",alpha=0.5)
	plt.quiver(k_base, np.zeros(n+1), np.zeros(n+1), fk, scale=1, angles='xy', scale_units='xy',pivot="tail")
	plt.grid()
	plt.ylabel("Pr[k]")
	plt.xlabel("k")
	plt.xlim([0,20])
	plt.legend([r"$f_K(k)$","sim"])
	plt.title(f"Poisson distribution, n={n}, p={p}")
	plt.show()
	
def c():
	N = 100000
	p = 0.09
	n = 100
	T = np.random.rand(N,n) < p
	M = np.argmax(T>0, axis=1)
	h = np.bincount(M)/N
	k_base = np.arange(len(h)+1)
	fk = p * np.power(1-p, k_base)
	plt.bar(np.arange(h.shape[0]),h,width=1.0,edgecolor="black",alpha=0.5)
	plt.quiver(k_base, np.zeros(n+1), np.zeros(n+1), fk, scale=1, angles='xy', scale_units='xy',pivot="tail")
	plt.grid()
	plt.ylabel("Pr[k]")
	plt.xlabel("k")
	plt.xlim([-1,40])
	plt.legend([r"$f_K(k)$","sim"])
	plt.title(f"type 1 geometric distribution")
	plt.show()
	
def d():
	N = 10000
	b = 5
	a = -2
	w = b - a
	mid = (b + a)/2
	T = (np.random.rand(N) - 0.5)*w + mid
	n_bins = 250
	
	fk = np.ones(N)/N
	Fk = (np.cumsum(fk) - 0.5) * w + mid
	plt.hist(T,n_bins,density=True, histtype="step",cumulative=True, label="sim")
	#plt.plot(np.linspace(-2,5,N),Fk,label=r"F_K(k)")
	plt.hist(Fk,n_bins,density=True, histtype="step",cumulative=True, label="theoretical")
	plt.xlim([-2,5])
	plt.grid()
	plt.ylabel("Pr[X<x]")
	plt.xlabel("x")
	plt.legend()
	plt.title("CDF of continuous uniform random variable")
	plt.show()

def e():
	N = 100000
	mu = 1.3172
	n_bins=250
	sigma = np.sqrt(1.9236)
	T = np.random.randn(N)
	T = T -np.mean(T)
	print(np.mean(T))
	print(np.std(T))
	x = np.linspace(mu-5,mu+5,N)
	T = T*sigma+ mu
	c = 1/np.sqrt(2*np.pi*sigma**2)
	g = np.exp(-((x - mu)**2 /(2 *sigma**2)))
	fk = c * g
	plt.hist(T,n_bins,density=True)
	plt.plot(x,fk,color="r")
	plt.legend([r"$f_K(k)$","sim"])
	plt.ylabel("Pr(x)")
	plt.xlabel("x")
	plt.grid()
	plt.title("Gaussian RV: "+r"$\mu=1.3172, \sigma^2=1.9236$")
	plt.show()

e()
