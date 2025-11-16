# -*- coding: utf-8 -*-

'''
@brief
    Automatically read all the .hdf5 files in current 
    Calculate the mullikencharge under the gate in QuantumATK-2018
@ver3.1 @Haoran Hu:
    - Automatically read all the .hdf5 files in current path No need to revise filename
    - Process all .hdf5 files in the current folder
    - Calculate the mullikencharge under the gate
    - [NEW] output two sums in one line
@author:
    Haoran Hu
@date: 2025-11-16
    20250303@hhr Device Q-results post process script ver3.0
    20240104@hhr Device Q-results post process script ver3.0
    20240103@hhr Device Q-results post process script ver2.2
'''

import os
import numpy as np
# from NL.IO.NLSaveUtilities import nlread
# from NL.ComputerScienceUtilities import Angstrom  # Ensure compatibility with QuantumATK

# Get all .hdf5 files in the current directory
hdf5_files = [f for f in os.listdir('.') if f.endswith('.hdf5')]

if not hdf5_files:
    print("No .hdf5 files found in the current directory.")
    exit()

# Process each .hdf5 file
for filename in hdf5_files:
    print "Processing file:", filename
    
    # Read DeviceConfiguration
    device_configurations = nlread(filename, DeviceConfiguration, read_state=False)
    if not device_configurations:
        print "Error: No DeviceConfiguration found in file:", filename
        continue
    
    device_configuration = device_configurations[-1]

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
            print "Error: Unsupported metallic region type in file:", filename
            continue
    else:
        print "Error: No metallic regions found in file:", filename
        continue

    electrode_ul_list = list()
    # Get the atom number
    for i in np.arange(device_configuration.numberOfAtoms()):
        if xyz[i][2].inUnitsOf(Angstrom) < metallic_start_Ang:
            electrode_ul_list.append(i)

    if not electrode_ul_list:
        print "Error: No atoms found below the metallic start region in file:", filename
        continue

    number = electrode_ul_list[-1] + 1

    # Read MullikenPopulation
    mulliken_list = nlread(filename, MullikenPopulation)
    if not mulliken_list:
        print "Error: No MullikenPopulation data found in file:", filename
        continue

    charge_values = []
    for mulliken_population in mulliken_list:
        charges = mulliken_population.atomicCharge()
        if len(charges) < 2 * number:
            print "Error: Atomic charges array is smaller than expected in file:", filename
            continue
        charge_sum = sum(charges[number:len(charges)-number])
        charge_values.append(str(charge_sum).replace(" e", ""))

    # Print the charges in pairs per line
    for i in range(0, len(charge_values), 2):
        if i + 1 < len(charge_values):
            print "{} {}".format(charge_values[i], charge_values[i + 1])
        else:
            print charge_values[i]
