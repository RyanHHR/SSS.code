filename = "BAs-n-5-1-Q.hdf5"

# Read the device configs and Mulliken populations from the NC file
configuration_list = nlread(filename, DeviceConfiguration, read_state=False)
mulliken_list = nlread(filename, MullikenPopulation)
for MullikenPopulation in mulliken_list:
    print(MullikenPopulation.atomicCharge())
