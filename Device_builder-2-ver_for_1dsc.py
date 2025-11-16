# 20240510 @add all device in loop

import numpy as np
import math as ms

global bulk_configuration
global device_configuration
global Lattice_P
global Lattice_L
global all_length

di_inner_radius = 2.5 #A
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
            
            dielectric_region_0 = TubeRegion(
            3.9,
            start_point = [10.0, 10.0, 0.0]*Angstrom,
            end_point = [10.0, 10.0, all_length]*Angstrom,
            inner_radius = di_inner_radius*Angstrom,
            thickness = 4.1*Angstrom,
            )
            '''
            dielectric_region_1 = BoxRegion(
            3.9,
            xmin = 20*Angstrom, xmax = 24.1*Angstrom,
            ymin = 0.0*Angstrom, ymax = Lattice_P*Angstrom,   #
            zmin = 2*Lattice_L*Angstrom, zmax = (all_length-2*Lattice_L)*Angstrom,
            )
            '''
            #dielectric_regions = [dielectric_region_0, dielectric_region_1]
            dielectric_regions = [dielectric_region_0]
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
            
            # Add metallic region
            metallic_region_0 = TubeRegion(
                0.0*Volt,
                start_point = [10.0, 10.0, 2*Lattice_L+Lul]*Angstrom,
                end_point = [10.0, 10.0, 2*Lattice_L+Lul+Lg]*Angstrom,
                inner_radius = (di_inner_radius+4.1)*Angstrom,
                thickness = 2*Angstrom,
            )
            # metallic_region_0 = BoxRegion(
            # 0.0*Volt,
            # xmin = 8.9*Angstrom, xmax = 10.9*Angstrom,
            # ymin = 0.0*Angstrom, ymax = Lattice_P*Angstrom,  #
            # zmin = (2*Lattice_L+Lul)*Angstrom, zmax = (2*Lattice_L+Lul+Lg)*Angstrom,
            # )

            # metallic_region_1 = BoxRegion(
            # 0.0*Volt,
            # xmin = 24.1*Angstrom, xmax = 26.1*Angstrom,
            # ymin = 0.0*Angstrom, ymax = Lattice_P*Angstrom,   #
            # zmin = (2*Lattice_L+Lul)*Angstrom, zmax = (2*Lattice_L+Lul+Lg)*Angstrom,
            # )   

            # metallic_regions = [metallic_region_0, metallic_region_1]
            metallic_regions = [metallic_region_0]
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
                ('doping', 0.02)   #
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
            nlsave('bulk-n-0.02.hdf5',bulk_configuration,object_id = 'gate'+str(Lg/10)+'UL'+str(Lul/10))     #
            To_Device()
            add_meta()
            add_dope()
            nlsave('device-n-0.02.hdf5',device_configuration,object_id = 'gate'+str(Lg/10)+'UL'+str(Lul/10))    #

        main_process()

                


        #### the calculator below  for iv
        '''
        left_electrode_k_point_sampling = MonkhorstPackGrid(
            na=20,   #
            nc=15,
            )
        left_electrode_numerical_accuracy_parameters = NumericalAccuracyParameters(
            occupation_method=FermiDirac(300.0*Kelvin*boltzmann_constant),
            k_point_sampling=left_electrode_k_point_sampling,
            density_mesh_cutoff=150.0*Rydberg,
            )

        right_electrode_k_point_sampling = MonkhorstPackGrid(
            na=20,  #
            nc=15,
            )
        right_electrode_numerical_accuracy_parameters = NumericalAccuracyParameters(
            occupation_method=FermiDirac(300.0*Kelvin*boltzmann_constant),
            k_point_sampling=right_electrode_k_point_sampling,
            density_mesh_cutoff=150.0*Rydberg,
            )

        device_k_point_sampling = MonkhorstPackGrid(
            na=20,
            nc=15,
            )
        device_numerical_accuracy_parameters = NumericalAccuracyParameters(
            occupation_method=FermiDirac(300.0*Kelvin*boltzmann_constant),
            k_point_sampling=device_k_point_sampling,
            density_mesh_cutoff=150.0*Rydberg,
            )

        #----------------------------------------
        # Iteration Control Settings
        #----------------------------------------
        left_electrode_iteration_control_parameters = IterationControlParameters(
            max_steps=200,
            )

        right_electrode_iteration_control_parameters = IterationControlParameters(
            max_steps=200,
            )

        device_iteration_control_parameters = IterationControlParameters(
            max_steps=200,
            )

        #----------------------------------------
        # Poisson Solver Settings
        #----------------------------------------
        left_electrode_poisson_solver = MultigridSolver(
            boundary_conditions=[[PeriodicBoundaryCondition(),PeriodicBoundaryCondition()],
                                 [NeumannBoundaryCondition(),NeumannBoundaryCondition()],
                                 [PeriodicBoundaryCondition(),PeriodicBoundaryCondition()]]
            )

        right_electrode_poisson_solver = MultigridSolver(
            boundary_conditions=[[PeriodicBoundaryCondition(),PeriodicBoundaryCondition()],
                                 [NeumannBoundaryCondition(),NeumannBoundaryCondition()],
                                 [PeriodicBoundaryCondition(),PeriodicBoundaryCondition()]]
            )

        device_poisson_solver = MultigridSolver(
            boundary_conditions=[[PeriodicBoundaryCondition(),PeriodicBoundaryCondition()],
                                 [NeumannBoundaryCondition(),NeumannBoundaryCondition()],
                                 [DirichletBoundaryCondition(),DirichletBoundaryCondition()]]
            )

        #----------------------------------------
        # Contour Integral Settings
        #----------------------------------------
        equilibrium_contour = SemiCircleContour(
            integral_lower_bound=3.11634266127*Hartree,
            circle_points=30,
            )
        contour_parameters = ContourParameters(
            equilibrium_contour=equilibrium_contour,
            )

        #----------------------------------------
        # Device Algorithm Settings
        #----------------------------------------
        initial_density_type = EquivalentBulk()

        device_algorithm_parameters = DeviceAlgorithmParameters(
            initial_density_type=initial_density_type,
            )

        #----------------------------------------
        # Electrode Calculators
        #----------------------------------------
        left_electrode_calculator = LCAOCalculator(
            numerical_accuracy_parameters=left_electrode_numerical_accuracy_parameters,
            iteration_control_parameters=left_electrode_iteration_control_parameters,
            poisson_solver=left_electrode_poisson_solver,
            )

        right_electrode_calculator = LCAOCalculator(
            numerical_accuracy_parameters=right_electrode_numerical_accuracy_parameters,
            iteration_control_parameters=right_electrode_iteration_control_parameters,
            poisson_solver=right_electrode_poisson_solver,
            )

        #----------------------------------------
        # Device Calculator
        #----------------------------------------
        calculator = DeviceLCAOCalculator(
            numerical_accuracy_parameters=device_numerical_accuracy_parameters,
            iteration_control_parameters=device_iteration_control_parameters,
            poisson_solver=device_poisson_solver,
            contour_parameters=contour_parameters,
            device_algorithm_parameters=device_algorithm_parameters,
            electrode_calculators=
                [left_electrode_calculator, right_electrode_calculator],
            )

        device_configuration.setCalculator(calculator)
        nlprint(device_configuration)
        nlsave('30-AsSeCl-a-n.hdf5', device_configuration)   # 

        # -------------------------------------------------------------
        # IV Characteristics
        # -------------------------------------------------------------
        # Kpoint sampling
        kpoint_grid = MonkhorstPackGrid(
            na=20,   #
            )

        # Gate-source voltages
        gate_source_voltages = numpy.linspace(-1.6, 0.0, 17)*Volt   #

        # Drain-source voltages
        drain_source_voltages = numpy.linspace(0.64, 0.64, 1)*Volt

        # File name.
        filename = u'30-AsSeCl-a-n.hdf5'   #

        iv_characteristics = IVCharacteristics(
            configuration=device_configuration,
            filename=filename,
            object_id='ivcharacteristics',
            gate_regions=[0, 1],
            gate_source_voltages=gate_source_voltages,
            drain_source_voltages=drain_source_voltages,
            energies=None,
            kpoints=kpoint_grid,
            self_energy_calculator=RecursionSelfEnergy(),
            energy_zero_parameter=AverageFermiLevel,
            infinitesimal=1e-06*eV,
            log_filename_prefix=LogToStdOut,
            number_of_processes_per_task=None,
        )
        iv_characteristics.update()
        nlprint(iv_characteristics)
        '''
