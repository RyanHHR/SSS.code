# -*- coding: utf-8 -*-
# user@hhr.20/8/2024
# user_def
read_file = "CSiH2-long-n-1-2-Q.hdf5"
seq = 0 # 1 2 3 4
result_name = "CSiH2-long-n12"
# End_user_def

device_configuration = nlread(read_file, DeviceConfiguration)[seq]       
calculator = device_configuration.calculator()
metallic_regions = device_configuration.metallicRegions()
#gate_voltage_list=[0.01]*Volt       
                      
# enter loop

# Set new calculator with modified electrode voltages on the configuration
# use the self consistent state of  the old calculation as starting input.
#new_regions = [m(value = gate_voltage) for m in metallic_regions]
#device_configuration.setMetallicRegions(new_regions)
device_configuration.setCalculator(
    calculator(electrode_voltages=(0.64*Volt, 0*Volt)),        
    initial_state=device_configuration)
device_configuration.update() 
nlsave(result_name + '-' + str(seq) + '-DOS.hdf5', device_configuration, object_id="dc %s" % seq)  
kpoint_grid = MonkhorstPackGrid(
nb=13,   # 
)

projected_local_density_of_states = ProjectedLocalDensityOfStates(
configuration=device_configuration,
method=LocalDeviceDensityOfStates,
energies=numpy.linspace(-2, 2, 101)*eV,   # 1eV 25 points
#energies=numpy.linspace(-1, 1, 51)*eV,   # 1eV 25 points
kpoints=kpoint_grid,
contributions=All,
self_energy_calculator=RecursionSelfEnergy(),
energy_zero_parameter=AverageFermiLevel,
infinitesimal=1e-06*eV,
)
nlsave(result_name + '-' + str(seq) + '-DOS.hdf5', projected_local_density_of_states, object_id="dos %s" % seq)
#nlsave(f"{result_name}-seq-DOS.hdf5", projected_local_density_of_states, object_id=f"dos {seq}")
#nlsave(result_name + '-' + str(seq) + '-DOS.hdf5', projected_local_density_of_states, object_id="dos %d" % seq)
# ------------------------------------------------------------
