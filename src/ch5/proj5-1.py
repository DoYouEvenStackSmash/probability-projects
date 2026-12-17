import numpy as np
import matplotlib.pyplot as plt
def fileloader(filename):
  data = np.loadtxt(filename,dtype=float)
  return data

def get_params(data):
  n = len(data)
  data_sum = np.sum(data)
  data_sum_of_squares = np.sum(data**2)
  return n,data_sum,data_sum_of_squares

def estimate_sample_values(data):
  n,data_sum,data_sum_of_squares = get_params(data)
  sample_mean = 1/n * data_sum
  sample_variance = (1/n) * data_sum_of_squares - (1/(n**2) * data_sum**2)
  return n,sample_mean,sample_variance

def estimate_covariance(X1,m1,X2,m2,n):
  return (1/n) * np.sum(X1 * X2) - m1 * m2


def procedure(f1,f2,output="chart.png"):
  X1 = fileloader(f1)
  X2 = fileloader(f2)
  n1,m1,v1 = estimate_sample_values(X1)
  n2,m2,v2 = estimate_sample_values(X2)
  cov = estimate_covariance(X1,m1,X2,m2,n1)
  r = (cov / (np.sqrt(v1)*np.sqrt(v2)))
  
  # generated plotting code
  fig, axs = plt.subplots(3, 1, figsize=(8, 8))

  # Subplot 0: Scatter plot
  axs[0].scatter(np.arange(n1), X1, label="X1")
  axs[0].scatter(np.arange(n2), X2, label="X2")
  axs[0].set_title(f"Scatter Plot of X1 and X2\nr={r}")
  axs[0].grid()
  axs[0].legend()

  # Subplot 1: Histogram for X1 with m1 line
  axs[1].hist(X1, alpha=0.7)
  axs[1].axvline(m1, color='red', linestyle='--', linewidth=2, label=f'm1: {m1:.2f}')
  axs[1].set_title(f"X1 - m1: {m1}, v1: {v1}")
  axs[1].legend()

  # Subplot 2: Histogram for X2 with m2 line
  axs[2].hist(X2, alpha=0.7)
  axs[2].axvline(m2, color='red', linestyle='--', linewidth=2, label=f'm2: {m2:.2f}')
  axs[2].set_title(f"X2 - m2: {m2}, v2: {v2}")
  axs[2].legend()

  # Prevent titles and labels from overlapping
  plt.tight_layout()
  fig.savefig(f"figures/"+output)

import sys
def main():
  #"Scenarion 1"
  files = ["data/x501.dat","data/x502.dat"]
  procedure(files[0],files[1], "Scenario1.png")
  files = ["data/x503.dat","data/x504.dat"]
  procedure(files[0],files[1], "Scenario2.png")
  files = ["data/x505.dat","data/x506.dat"]
  procedure(files[0],files[1], "Scenario3.png")
if __name__ == '__main__':
  main()
