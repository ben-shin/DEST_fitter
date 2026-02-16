from scipy.optimize import least_squares

def objective(param, x_data, y_data):
  # params[0] is R2
  sim = simulate_unbound_dest(x_data, R1_guess, params[0], B1_actual, T_sat)
  return sim - y_data

res = least_squares(objective, [15.0], args=(apo_offsets, apo_intensities))
best_R2 = res.x[0]
print(f"Fitted R2 for Apo: {best_R2:.2f} s^-1")
