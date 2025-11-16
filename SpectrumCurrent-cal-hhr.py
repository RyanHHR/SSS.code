# -*- coding: utf-8 -*-
# -------------------------------------------------------------
# Analysis from File
# -------------------------------------------------------------
path = u'E:/HaoranHU/00ATKProject/BP-BAs-FET/Results/Q-results/BP-n-5-1-Q.hdf5'
configuration = nlread(path, object_id='dc 0.31 V')[0]

# -------------------------------------------------------------
# IV Curve
# -------------------------------------------------------------
biases = [0.650000]*Volt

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
