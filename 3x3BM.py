import numpy as np
from scipy.linalg import expm
import matplotlib.pyplot as plt

def get_bloch_matrix(R1, R2, dw, w1):
  # Builds 3x3 Bloch matrix for single state (monomer only)
  # dw: offset in rad/s
  # w1: B1 field strength in rad/s

  A = np.array([
    [-R2, -dw, 0],
    [dw, -R2, w1],
    [0, -w1, -R1]
  ])
  return A

def simulate_unbound_dest(offsets_khz, R1, R2, B1_hz, T_sat):
  # Simulate I/I0
  w1 = 2 * np.pi * B1_hz
  intensities = []

  # Equilibrium magnetization (normalized to 1 at z)
  M_eq = np.array([0, 0, 1])

  for off in offsets_khz:
    dw = 2 * np.pi * off * 1000 # kHz to rad/s
    A = get_bloch_matrix(R1, R2, dw, w1)

    # Solving ODE dM/dt = AM + b
    # b = [0, 0, R1*M0]
    # Steady state solution over T_sat
    # M(t) = exp(At)M(0) + (exp(At)-I)A^-1 * b

    b = np.array([0, 0, R1])
    A_inv = np.linalg.inv(A)
    exp_At = expm(A * T_sat)

    # Magnetization after sat pulse
    M_t = exp_At @ M_eq + (exp_At - np.eye(3)) @ A_inv @ b

    # I/I0 is the z component
    intensities.append(M_t[2])

  return np.array(intensities)

# Parameters
R1_guess = 
R2_guess = 
B1_actual = 
T_sat = 

# Actual offsets
expt_offsets = np.array([-30, -28, -26, -24, -22, -20, -18, -16, -14, -12, -10, -8, -6, -4, -2, 0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30])

# Run simulation
y_sim = simulate_unbound_dest(apo_offsets, R1_guess, R2_guess, B1_actual, T_sat)
