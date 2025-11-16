# -*- coding: utf-8 -*-
# -------------------------------------------------------------
# Analysis from File
# -------------------------------------------------------------
read_file = "CSiH2-long-n-5-0-Q.hdf5"
save_file = "CSiH2-long-n50-sc.hdf5"

import numpy

# DeviceConfiguration
device_configurations = nlread(read_file, DeviceConfiguration)
if not device_configurations:
    raise RuntimeError("No DeviceConfiguration found in {}".format(read_file))

# Set calculation parameters
biases = [0.640000] * Volt
kpoint_grid = MonkhorstPackGrid(nb=30)
self_energy_calculator = RecursionSelfEnergy()
energy_zero_parameter = AverageFermiLevel
infinitesimal = 1e-06 * eV

# process all DeviceConfiguration
for index, device_configuration in enumerate(device_configurations):
    print "Processing DeviceConfiguration {}/{}".format(index + 1, len(device_configurations))
    calculator = device_configuration.calculator()
    nlsave(save_file, device_configuration)
    # IV Curve
    iv_curve = IVCurve(
        configuration=device_configuration,
        biases=biases,
        energies=numpy.linspace(-6,6,301)*eV,
        kpoints=kpoint_grid,
        self_energy_calculator=self_energy_calculator,
        energy_zero_parameter=energy_zero_parameter,
        infinitesimal=infinitesimal,
        selfconsistent_configurations_filename_prefix="ivcurve_selfconsistent_configuration_{}_".format(index),
        log_filename_prefix=None
    )
    nlsave(save_file, iv_curve)
    nlprint(iv_curve)

print "All IV curves saved to {}".format(save_file)
