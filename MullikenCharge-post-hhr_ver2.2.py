'''
20240103@hhr
Device Q-results post process script ver2.0
ver2.0:
    Calculate the mullikencharge under the gate
    Revise the filename according to your own file
'''
filename = 'BPS4_0.91-p50-Q.hdf5'  

# Read DeviceConfiguration
import numpy as np
from NL.IO.NLSaveUtilities import nlread
device_configuration = nlread(filename, DeviceConfiguration, read_state=False)[-1]

# Get the metallic_regions
metallic_regions = device_configuration.metallicRegions()

# Get atoms with coordinates
xyz = device_configuration.cartesianCoordinates()  # Get atoms with coordinates

# Get the starting length of the metallic region in Angstrom
if metallic_regions:
    region = metallic_regions[0]  
    if isinstance(region, BoxRegion):
        metallic_start_Ang = region.zmin().inUnitsOf(Angstrom)
    elif isinstance(region, TubeRegion):
        start_num1 = region.startPoint().inUnitsOf(Angstrom)
        metallic_start_Ang = start_num1[2]
    else:
        print("Error: Unsupported metallic region type.")
        exit()
else:
    print("Error: No metallic regions found.")
    exit()
electrode_ul_list = list()
# Get the atom number
for i in np.arange(device_configuration.numberOfAtoms()):
    if xyz[i][2].inUnitsOf(Ang) < metallic_start_Ang:   
        electrode_ul_list.append(i)    
#len(electrode_ul_list)
#print(electrode_ul_list)

number = electrode_ul_list[-1] + 1

mulliken_list = nlread(filename, MullikenPopulation)
for MullikenPopulation in mulliken_list:
    #print(MullikenPopulation.atomicCharge())
    print(sum(MullikenPopulation.atomicCharge()[number:len(MullikenPopulation.atomicCharge())-number]))

