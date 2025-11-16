# -*- coding: utf-8 -*-
read_file = "CSiH2-long-n-1-2-Q.hdf5"
# -------------------------------------------------------------
# Analysis from File
# -------------------------------------------------------------
device_configuration = nlread(read_file, DeviceConfiguration)[0]       
calculator = device_configuration.calculator()
metallic_regions = device_configuration.metallicRegions()

# -------------------------------------------------------------
# IV Curve
# -------------------------------------------------------------
biases = [0.640000]*Volt

kpoint_grid = MonkhorstPackGrid(
    nb=20,
    )

iv_curve = IVCurve(
    configuration=configuration,
    biases=biases,
    energies=numpy.linspace(-3,2,151)*eV,
    kpoints=kpoint_grid,
    self_energy_calculator=RecursionSelfEnergy(),
    energy_zero_parameter=AverageFermiLevel,
    infinitesimal=1e-06*eV,
    selfconsistent_configurations_filename_prefix="ivcurve_selfconsistent_configuration_",
    log_filename_prefix=None
    )
nlsave('BP-n-5-1-SI.hdf5', iv_curve)
nlprint(iv_curve)
