import numpy as np
from scipy.linalg import expm

def get_6x6_matrix(R1, R2A, R2B, dwA, dwB, w1, k_on, k_off):
  # Build the 6x6 Bloch McConnell matrix
  # dwA/B - offsets in rad/s
  # w1 - B1 field strength in rad/s
  # k_on - rate from apo->bound
  # k_off - rate from bound->apo

  # Block A - Monomer dynamics + leaving rate
  A_block = np.array([
    [-R2A - k_on, -dwA, 0],
    [dwA, -R2A - k_on, w1],
    [0, -w1, -R1 - k_on]
  ])

  # Block B - Bound dynamics + leaving rate
  B_block = np.array([
    [-R2B - k_off, -dwB, 0],
    [dwB, -R2B - k_off, w1],
    [0, -w1, -R1 - k_off]
  ])

  # Exchange blocks (identity matrix*rates)
  # eg K_on =
  # [k_on, 0, 0]
  # [0, k_on, 0]
  # [0, 0, k_on]
  K_on = np.eye(3) * k_on
  K_off = np.eye(3) * k_off

  # Assemble matrix
  # [A K_off]
  # [K_on B]
  M_matrix = np.block([
    [A_block, K_off],
    [K_on, B_block]
  ])

  return M_matrix

def simulate_holo_dest(offsets_khz, R1, R2A, R2B, kex, pb, B1_hz, T_sat):
  
  
