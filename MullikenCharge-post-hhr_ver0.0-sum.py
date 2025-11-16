filename = "Si2H2-long-p-1-5-Q.hdf5"

# Read the device configs and Mulliken populations from the NC file
configuration_list = nlread(filename, DeviceConfiguration, read_state=False)
mulliken_list = nlread(filename, MullikenPopulation)
for MullikenPopulation in mulliken_list:
    print(sum(MullikenPopulation.atomicCharge()[8:len(MullikenPopulation.atomicCharge())-8]))

# please enter the atoms number o