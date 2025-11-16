# 20240510 @add all device in loop

import numpy as np
import math as ms

global bulk_configuration
global device_configuration
global Lattice_P
global Lattice_L
global all_length

doping_concentration = 0.02 # doping
Lg_list = [10,30,50]  # gate_length list
Lul_list = [0,10,20,30] # UL_length list
#haolexiexieshijie

for Lg in Lg_list:
    for Lul in Lul_list:
        bulk_configurations = nlread('unitcell.hdf5', BulkConfiguration)   # read unit cell
        bulk_configuration = bulk_configurations[0]


        lattice = bulk_configuration.bravaisLattice()
        vectors = lattice.primitiveVectors()
        Lattice_L = vectors[2][2].inUnitsOf(Ang)
        Lattice_P = vectors[1][1].inUnitsOf(Ang)  #


        dele_ay = list()
        dope_ay = list()



        # count all length = count_repeat_time(Lattice_L,Lg,Lul)[0]
        #      repeat time = count_repeat_time(Lattice_L,Lg,Lul)[1]



        def count_repeat_time(a,b,c):
            
            global bulk_configuration
            global device_configuration
            global Lattice_P
            global Lattice_L
            global all_length
            
            all = a*4+b+2*c
            times = all/a
            real_time = int(math.ceil(times))
            return all,real_time  


        def delete_atoms():
            
            global bulk_configuration
            global device_configuration
            global Lattice_P
            global Lattice_L
            global all_length
            
            all_length = count_repeat_time(Lattice_L,Lg,Lul)[0]
            b = count_repeat_time(Lattice_L,Lg,Lul)[1]
            ca_xy = bulk_configuration.cartesianCoordinates()
            for i in np.arange(bulk_configuration.numberOfAtoms()):
                if (ca_xy[i][2].inUnitsOf(Ang)>=all_length):  
                        dele_ay.append(i)
            new_vectors  = vectors
            
            new_vectors[2][2] = all_length*Angstrom
            
            bulk_configuration.setPrimitiveVectors(new_vectors[0],new_vectors[1],new_vectors[2])                     
            return dele_ay
            
        def diele():
            
            global bulk_configuration
            global device_configuration
            global Lattice_P
            global Lattice_L
            global all_length
            
            dielectric_region_0 = BoxRegion(
            3.9,
            xmin = 7.9*Angstrom, xmax = 12.0*Angstrom,
            ymin = 0.0*Angstrom, ymax = Lattice_P*Angstrom,   #
            zmin = 0.0*Angstrom, zmax = all_length*Angstrom,
            )

            dielectric_region_1 = BoxRegion(
            3.9,
            xmin = 18.0*Angstrom, xmax = 22.1*Angstrom,
            ymin = 0.0*Angstrom, ymax = Lattice_P*Angstrom,   #
            zmin = 0.0*Angstrom, zmax = all_length*Angstrom,
            )

            dielectric_regions = [dielectric_region_0, dielectric_region_1]
            bulk_configuration.setDielectricRegions(dielectric_regions)
            
            
        def To_Device():
            
            global bulk_configuration
            global device_configuration
            global Lattice_P
            global Lattice_L
            global all_length
            
            from NL.CommonConcepts.Configurations.DeviceFromBulk import deviceFromBulk
            device_configuration = deviceFromBulk(
                electrode_lengths = [2*Lattice_L,2*Lattice_L]*Angstrom,
                bulk_configuration = bulk_configuration,
                enable_minimal_electrodes = True,
                )
                
                
        def add_meta():
            
            global bulk_configuration
            global device_configuration
            global Lattice_P
            global Lattice_L
            global all_length
            
            
            metallic_region_0 = BoxRegion(
            0.0*Volt,
            xmin = 5.9*Angstrom, xmax = 7.9*Angstrom,
            ymin = 0.0*Angstrom, ymax = Lattice_P*Angstrom,  #
            zmin = (2*Lattice_L+Lul)*Angstrom, zmax = (2*Lattice_L+Lul+Lg)*Angstrom,
            )

            metallic_region_1 = BoxRegion(
            0.0*Volt,
            xmin = 22.1*Angstrom, xmax = 24.1*Angstrom,
            ymin = 0.0*Angstrom, ymax = Lattice_P*Angstrom,   #
            zmin = (2*Lattice_L+Lul)*Angstrom, zmax = (2*Lattice_L+Lul+Lg)*Angstrom,
            )   

            metallic_regions = [metallic_region_0, metallic_region_1]
            device_configuration.setMetallicRegions(metallic_regions)
            
            
            
        def add_dope():
            
            global bulk_configuration
            global device_configuration
            global Lattice_P
            global Lattice_L
            global all_length
                
            xyz = device_configuration.cartesianCoordinates()
            for i in np.arange(device_configuration.numberOfAtoms()):
                if ((xyz[i][2].inUnitsOf(Ang)>(2*Lul+Lg+2*Lattice_L)) or (xyz[i][2].inUnitsOf(Ang)<2*Lattice_L)):  
                        dope_ay.append(i)                
            device_configuration.addTags('doping',dope_ay)    
            external_potential = AtomicCompensationCharge([
                ('doping', doping_concentration)   #
                ])
            device_configuration.setExternalPotential(external_potential)
                
        def main_process():
            
            global bulk_configuration
            global Lattice_P
            global Lattice_L
            global all_length
            
            bulk_configuration = repeat(bulk_configuration,1,1,count_repeat_time(Lattice_L,Lg,Lul)[1]) 
            delete_atoms()
            bulk_configuration._deleteAtoms(delete_atoms())
            bulk_configuration = center(bulk_configuration,None,axes=[True,True,True])
            diele()
            nlsave(f'Bulk-{doping_concentration}.hdf5',bulk_configuration,object_id = 'gate'+str(Lg)+'UL'+str(Lul))     #
            To_Device()
            add_meta()
            add_dope()
            nlsave(f'Device-{doping_concentration}.hdf5',device_configuration,object_id = 'gate'+str(Lg)+'UL'+str(Lul))    #

        # main 函数执行脚本
        main_process()

        
# calculation part

#Device_configuration = device_configuration










      