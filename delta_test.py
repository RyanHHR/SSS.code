# -*- coding: utf-8 -*-
"""
Example: Using a DeltaTest script to test the delta convergence of effective mass for a 2D material
Author: Your Name
Date: YYYY-MM-DD
"""

import numpy as np
import matplotlib.pyplot as plt

# Import the DeltaTest module (please refer to the QuantumATK documentation for the specific import method)
from QuantumATK.Tools.DeltaTest import DeltaTest

# ---------------------------
# Parameter settings
# ---------------------------

# 1. Specify the k-point of interest (e.g., the X point of a 2D material in fractional coordinates)
k_point = [0.5, 0.0, 0.0]  # Adjust based on your system

# 2. Specify the calculation direction (here we test along the y direction, i.e., local direction [0, 1, 0])
direction = [0.0, 1.0, 0.0]

# 3. Set the band index of interest (for conduction or valence band; note that the index starts from 0 or 1 depending on the software)
band_index = 9

# 4. Set the stencil order for finite difference calculation (e.g., 5-point stencil)
stencil_order = 5

# 5. Define a series of delta values (units in 1/Å)
delta_values = np.linspace(0.001, 0.02, 10)  # Take 10 evenly spaced points from 0.001 to 0.02

# For storing the effective mass computed for each delta
effective_masses = []

# ---------------------------
# Iteratively compute DeltaTest
# ---------------------------
for delta in delta_values:
    # Construct a DeltaTest object with the necessary parameters
    dt = DeltaTest(
        k_point=k_point,
        direction=direction,
        delta=delta,
        band_index=band_index,
        stencil_order=stencil_order
    )
    
    # Execute the computation (internally uses finite difference method to compute the second derivative of the band energy near the k-point)
    dt.run()
    
    # Extract the computed result; effective mass is usually stored in the dt.effective_mass attribute
    m_eff = dt.effective_mass
    effective_masses.append(m_eff)
    
    print(f"Delta = {delta:.4f} 1/Å, Effective Mass = {m_eff:.4f} m_e")

# ---------------------------
# Plot the results
# ---------------------------
plt.figure(figsize=(6,4))
plt.plot(delta_values, effective_masses, marker='o', linestyle='-')
plt.xlabel("Delta (1/Å)")
plt.ylabel("Effective Mass (m_e)")
plt.title("DeltaTest: Effective Mass Convergence (2D Material)")
plt.grid(True)
plt.show()
