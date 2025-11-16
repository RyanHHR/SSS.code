# -*- coding: utf-8 -*-

'''
@brief
    LDDOS & SC in QuantumATK-2018
@author:
    Haoran Hu
@date: 2025-11-16
'''

# user@hhr.19/Apr/2024
read_file = "CSiH2-long-n-5-0-Q.hdf5"
save_file = "CSiH2-long-n50-pdossc.hdf5"
gate_voltage_list=[1.29,0.65]*Volt   

device_configuration = nlread(read_file, DeviceConfiguration)[0]      
if not device_configuration:
    raise RuntimeError("No DeviceConfiguration found in {}".format(read_file))

calculator = device_configuration.calculator()
metallic_regions = device_configuration.metallicRegions()

for gate_voltage in gate_voltage_list:
    # Set new calculator with modified electrode voltages on the configuration
    # use the self consistent state of  the old calculation as starting input.
    new_regions = [m(value = gate_voltage) for m in metallic_regions]
    device_configuration.setMetallicRegions(new_regions)
    device_configuration.setCalculator(
        calculator(electrode_voltages=(0.64*Volt, 0*Volt)),      
        initial_state=device_configuration)
    device_configuration.update()
    nlsave(save_file, device_configuration, object_id="dc %s" % gate_voltage)  
    # -------------------------------------------------------------
    # Projected Density of States
    # -------------------------------------------------------------
    kpoint_grid = MonkhorstPackGrid(
        nb=13,   
    )

    projected_local_density_of_states = ProjectedLocalDensityOfStates(
        configuration=device_configuration,
        method=LocalDeviceDensityOfStates,
        energies=numpy.linspace(-2, 2, 101)*eV,  
        kpoints=kpoint_grid,
        contributions=All,
        self_energy_calculator=RecursionSelfEnergy(),
        energy_zero_parameter=AverageFermiLevel,
        infinitesimal=1e-06*eV,
    )
    nlsave(save_file, projected_local_density_of_states, object_id="DOS %s" % gate_voltage) 
    # ------------------------------------------------------------
    # IV Curve
    # ------------------------------------------------------------
    biases = [0.640000] * Volt
    kpoint_grid = MonkhorstPackGrid(nb=30)
    self_energy_calculator = RecursionSelfEnergy()
    energy_zero_parameter = AverageFermiLevel
    infinitesimal = 1e-06 * eV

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
    nlsave(save_file, iv_curve, object_id="DOS %s" % gate_voltage)
    # nlprint(iv_curve)
