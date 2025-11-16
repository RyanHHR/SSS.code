filename = "Si2H2-long-p-1-5-Q.hdf5"

electrode_atoms=8

# Read the device configs and Mulliken populations from the NC file
configuration_list = nlread(filename, DeviceConfiguration, read_state=False)
mulliken_list = nlread(filename, MullikenPopulation)
for MullikenPopulation in mulliken_list:
    print(sum(MullikenPopulation.atomicCharge()[electrode_atoms:len(MullikenPopulation.atomicCharge())-electrode_atoms]))

# please enter the atoms number of the left electrode. for this example is 8(refer to the tags-doping in the .py script)
