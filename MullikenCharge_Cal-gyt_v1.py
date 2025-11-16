# -*- coding: utf-8 -*-
'''
@brief
    Read DeviceConfiguration & Cal Charge under diff gate voltage
@author:
    Yuting Guo@NJUPT
@date: 2023
'''

# MullikenPopulation
device_configuration = nlread('53-SnNBr-short-p.hdf5', DeviceConfiguration)[0]  # 
calculator = device_configuration.calculator()
metallic_regions = device_configuration.metallicRegions()
gate_voltage_list=[1.27,0.63,1.43,0.79]*Volt  #

for gate_voltage in gate_voltage_list:
    # Set new calculator with modified electrode voltages on the configuration
    # use the self consistent state of  the old calculation as starting input.
    new_regions = [m(value = gate_voltage) for m in metallic_regions]
    device_configuration.setMetallicRegions(new_regions)
    device_configuration.setCalculator(
        calculator(electrode_voltages=(0.64*Volt, 0*Volt)),    # In ATK left is the Drain, right is the source
        initial_state=device_configuration)
    device_configuration.update()
    nlsave('5-3-short-pQ.hdf5', device_configuration, object_id="dc %s" % gate_voltage) # 
    # -------------------------------------------------------------
    # Mulliken population
    # -------------------------------------------------------------
    mulliken_population = MullikenPopulation(device_configuration)
    nlsave('5-3-short-pQ.hdf5', mulliken_population, object_id="Mulliken %s" % gate_voltage) # 
    # ------------------------------------------------------------
