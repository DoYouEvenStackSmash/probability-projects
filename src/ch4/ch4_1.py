import numpy as np
import matplotlib.pyplot as plt

mean_hat = lambda x: (1/x.shape[0]) * np.sum(x)
var_hat = lambda x,m: (1/x.shape[0])*np.sum((x-m)**2)

def theoretical_a(N=10000):
	n = 12
	p = 0.5109
	k = np.arange(n+1)
	k_fac = np.arange(n+1)
	k_fac[0] = 1
	k_fac = np.cumprod(k_fac)
	n_fac = k_fac[n]
	n_choose_k = n_fac / (k_fac * k_fac[n-k])
	p_term = np.power(p,k) * np.power(1-p,n-k)
	fx = n_choose_k * p_term
	mk = np.sum(k*fx)
	vk = np.sum((k**2)*fx) - (mk**2)
	return mk,vk

def theoretical_b():
	n = 80
	p = 0.0125
	k = np.arange(n+1)
	k_fac = np.arange(n)+1
	
	#k_fac[0] = 1
	k_fac = np.cumsum(np.log(k_fac))
	print(k_fac)
	log_mk =(1 + np.sum(-(np.log(k[1:]) - (k_fac))))
	mk = np.exp(log_mk)
	log_vk =  -1*(1+np.sum((np.log(k[1:]) + np.log(k[1:])) - k_fac))
	vk = np.exp(log_vk) - (mk**2)
	return mk,vk
	
def theoretical_c():
	n = 100
	p=0.09
	k = np.arange(n)
	p_term = np.power(1-p,k)
	mk = p*np.sum(k*p_term)
	vk = p * np.sum((k**2)*p_term) - mk**2
	return mk,vk
	
def theoretical_d():
	mx = 3/2
	vx = 49/12
	return mx,vx
	
def theoretical_e():
	mu = 1.3172
	sigmasq = 1.9236
	mx = mu
	vx = sigmasq
	return mx,vx
	

def sample_a():
	#simulation
	N = 100000
	n = 12
	p = 0.5109
	M = np.random.rand(N,n) > (1-p)
	k = np.sum(M,axis=1)
	mk_hat = mean_hat(k)
	vk_hat = var_hat(k,mk_hat)
	return mk_hat,vk_hat

def sample_b():
	N = 10000
	n = 80
	p = 0.0125
	T = np.random.rand(N,n) < p
	k = np.sum(T,axis=1)
	mk_hat = mean_hat(k)
	vk_hat = var_hat(k,mk_hat)
	return mk_hat,vk_hat
	
def sample_c():
	N = 100000
	p = 0.09
	n = 100
	T = np.random.rand(N,n) < p
	k = np.argmax(T>0, axis=1)
	mk_hat = mean_hat(k)
	vk_hat = var_hat(k,mk_hat)
	return mk_hat,vk_hat
	
def sample_d():
	N = 10000
	b = 5
	a = -2
	w = b - a
	mid = (b + a)/2
	k = (np.random.rand(N) - 0.5)*w + mid
	mk_hat = mean_hat(k)
	vk_hat = var_hat(k,mk_hat)
	return mk_hat,vk_hat
	
def sample_e():
	N = 100000
	mu = 1.3172
	n_bins=250
	sigma = np.sqrt(1.9236)
	T = np.random.randn(N)
	T = T -np.mean(T)
	k = T*sigma+ mu
	mk_hat = mean_hat(k)
	vk_hat = var_hat(k,mk_hat)
	return mk_hat,vk_hat
	
theoretical = [theoretical_a(),theoretical_b(),theoretical_c(),theoretical_d(),theoretical_e()]
sample = [sample_a(),sample_b(),sample_c(),sample_d(),sample_e()]

for i in range(5):
	print("\n")
	print(theoretical[i])
	print(sample[i])
