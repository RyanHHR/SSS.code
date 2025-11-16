# -*- coding: utf-8 -*-
# -------------------------------------------------------------
# Bulk Configuration
# -------------------------------------------------------------

# Set up lattice
lattice = Triclinic(3.99429*Angstrom, 6.94192*Angstrom, 30.0*Angstrom, 90.0*Degrees, 90.0*Degrees, 90.0*Degrees)

# Define elements
elements = [Silicon, Silicon, Silicon, Silicon, Sulfur, Sulfur, Selenium,
            Selenium]

# Define coordinates
fractional_coordinates = [[ 0.764603274078,  0.865496004814,  0.522378381668],
                          [ 0.765221896796,  0.365388771823,  0.522370486596],
                          [ 0.264614423676,  0.865455234516,  0.479689364524],
                          [ 0.265241920406,  0.365375716765,  0.479681085131],
                          [ 0.806607696488,  0.615446565307,  0.567640034546],
                          [ 0.725435208327,  0.115442463714,  0.567691650742],
                          [ 0.213527855901,  0.615399827825,  0.427772741565],
                          [ 0.319071704169,  0.115400387975,  0.427776585692]]

# Set up configuration
bulk_configuration = BulkConfiguration(
    bravais_lattice=lattice,
    elements=elements,
    fractional_coordinates=fractional_coordinates
    )

# -------------------------------------------------------------
# Calculator
# -------------------------------------------------------------
k_point_sampling = MonkhorstPackGrid(
    na=15,
    nb=15,
    )
numerical_accuracy_parameters = NumericalAccuracyParameters(
    k_point_sampling=k_point_sampling,
    density_mesh_cutoff=45.0*Hartree,
    )

calculator = LCAOCalculator(
    numerical_accuracy_parameters=numerical_accuracy_parameters,
    )

bulk_configuration.setCalculator(calculator)
nlprint(bulk_configuration)
bulk_configuration.update()
nlsave('sCell_Cal.hdf5', bulk_configuration)

# -------------------------------------------------------------
# Bandstructure
# -------------------------------------------------------------
bandstructure = Bandstructure(
    configuration=bulk_configuration,
    kpoints = [ [0,0,0],
        [0.025,0,0],
        [0.05,0,0],
        [0.075,0,0],
        [0.1,0,0],
        [0.125,0,0],
        [0.15,0,0],
        [0.175,0,0],
        [0.20,0,0],
        [0.225  ,0,0],
        [0.250  ,0,0],
        [0.275  ,0,0],
        [0.30  ,0,0],
        [0.325  ,0,0],
        [0.35  ,0,0],
        [0.375  ,0,0],
        [0.40  ,0,0],
        [0.425  ,0,0],
        [0.45  ,0,0],
        [0.475 ,0,0],
        [0.50  ,0,0],        
        
        [0.5,  0.025,0],
        [0.5,  0.05,0],
        [0.5,  0.075,0],
        [0.5,  0.1,0],
        [0.5,  0.125,0],
        [0.5,  0.15   ,0],
        [0.5,  0.175   ,0],
        [0.5,  0.20   ,0],
        [0.5,  0.225   ,0],
        [0.5,  0.25   ,0],
        [0.5,  0.275   ,0],
        [0.5,  0.30   ,0],
        [0.5,  0.325   ,0],
        [0.5,  0.35   ,0],
        [0.5,  0.375   ,0],
        [0.5,  0.40   ,0],
        [0.5,  0.425   ,0],
        [0.5,  0.45   ,0],
        [0.5,  0.475   ,0],
        [0.5,  0.50  ,0],
    
        [0.475, 0.5, 0.0],
        [0.45, 0.5, 0.0],
        [0.425, 0.5, 0.0],
        [0.40, 0.5, 0.0],
        [0.375, 0.5, 0.0],
        [0.35, 0.5, 0.0],
        [0.325, 0.5, 0.0],
        [0.30, 0.5, 0.0],
        [0.275, 0.5, 0.0],
        [0.25, 0.5, 0.0],
        [0.225, 0.5, 0.0],
        [0.20, 0.5, 0.0],
        [0.175, 0.5, 0.0],
        [0.15, 0.5, 0.0],
        [0.125, 0.5, 0.0],
        [0.10, 0.5, 0.0],
        [0.075, 0.5, 0.0],
        [0.050, 0.5, 0.0],
        [0.025, 0.5, 0.0],
        [0.0, 0.5, 0.0],
        [0,0.5,0],
        
        [0 , 0.475, 0 ],
        [0 , 0.45 , 0 ],
        [0 , 0.425, 0 ],
        [0 , 0.40 , 0 ],
        [0 , 0.375, 0 ],
        [0 , 0.35 , 0 ],
        [0 , 0.325, 0 ],
        [0 , 0.30 , 0 ],
        [0 , 0.275, 0 ],
        [0 , 0.25 , 0 ],
        [0 , 0.225, 0 ],
        [0 , 0.20 , 0 ],
        [0 , 0.175, 0 ],
        [0 , 0.15 , 0 ],
        [0 , 0.125, 0 ],
        [0 , 0.10 , 0 ],
        [0 , 0.075, 0 ],
        [0 , 0.050 , 0 ],
        [0 , 0.025, 0 ],
        [0 , 0    , 0 ] ],
    bands_above_fermi_level=All
    )
nlsave('sCell_Cal.hdf5', bandstructure)

# -------------------------------------------------------------
# Density Of States
# -------------------------------------------------------------
kpoint_grid = MonkhorstPackGrid(
    na=31,
    nb=31,
    )

density_of_states = DensityOfStates(
    configuration=bulk_configuration,
    kpoints=kpoint_grid,
    energy_zero_parameter=FermiLevel,
    bands_above_fermi_level=All,
    )
nlsave('sCell_Cal.hdf5', density_of_states)
nlprint(density_of_states)

# -------------------------------------------------------------
# Projected Density Of States
# -------------------------------------------------------------
kpoint_grid = MonkhorstPackGrid(
    na=31,
    nb=31,
    )

projected_density_of_states = ProjectedDensityOfStates(
    configuration=bulk_configuration,
    kpoints=kpoint_grid,
    projections=ProjectOnElements,
    energies=numpy.linspace(-5, 5, 401)*eV,
    energy_zero_parameter=FermiLevel,
    bands_above_fermi_level=All,
    spectrum_method=TetrahedronMethod,
)
nlsave('sCell_Cal.hdf5', projected_density_of_states)

# -------------------------------------------------------------
# Fat Bandstructure
# -------------------------------------------------------------
fat_bandstructure = FatBandstructure(
    configuration=bulk_configuration,
    kpoints = [ [0,0,0],
        [0.025,0,0],
        [0.05,0,0],
        [0.075,0,0],
        [0.1,0,0],
        [0.125,0,0],
        [0.15,0,0],
        [0.175,0,0],
        [0.20,0,0],
        [0.225  ,0,0],
        [0.250  ,0,0],
        [0.275  ,0,0],
        [0.30  ,0,0],
        [0.325  ,0,0],
        [0.35  ,0,0],
        [0.375  ,0,0],
        [0.40  ,0,0],
        [0.425  ,0,0],
        [0.45  ,0,0],
        [0.475 ,0,0],
        [0.50  ,0,0],        
        
        [0.5,  0.025,0],
        [0.5,  0.05,0],
        [0.5,  0.075,0],
        [0.5,  0.1,0],
        [0.5,  0.125,0],
        [0.5,  0.15   ,0],
        [0.5,  0.175   ,0],
        [0.5,  0.20   ,0],
        [0.5,  0.225   ,0],
        [0.5,  0.25   ,0],
        [0.5,  0.275   ,0],
        [0.5,  0.30   ,0],
        [0.5,  0.325   ,0],
        [0.5,  0.35   ,0],
        [0.5,  0.375   ,0],
        [0.5,  0.40   ,0],
        [0.5,  0.425   ,0],
        [0.5,  0.45   ,0],
        [0.5,  0.475   ,0],
        [0.5,  0.50  ,0],
    
        [0.475, 0.5, 0.0],
        [0.45, 0.5, 0.0],
        [0.425, 0.5, 0.0],
        [0.40, 0.5, 0.0],
        [0.375, 0.5, 0.0],
        [0.35, 0.5, 0.0],
        [0.325, 0.5, 0.0],
        [0.30, 0.5, 0.0],
        [0.275, 0.5, 0.0],
        [0.25, 0.5, 0.0],
        [0.225, 0.5, 0.0],
        [0.20, 0.5, 0.0],
        [0.175, 0.5, 0.0],
        [0.15, 0.5, 0.0],
        [0.125, 0.5, 0.0],
        [0.10, 0.5, 0.0],
        [0.075, 0.5, 0.0],
        [0.050, 0.5, 0.0],
        [0.025, 0.5, 0.0],
        [0.0, 0.5, 0.0],
        [0,0.5,0],
        
        [0 , 0.475, 0 ],
        [0 , 0.45 , 0 ],
        [0 , 0.425, 0 ],
        [0 , 0.40 , 0 ],
        [0 , 0.375, 0 ],
        [0 , 0.35 , 0 ],
        [0 , 0.325, 0 ],
        [0 , 0.30 , 0 ],
        [0 , 0.275, 0 ],
        [0 , 0.25 , 0 ],
        [0 , 0.225, 0 ],
        [0 , 0.20 , 0 ],
        [0 , 0.175, 0 ],
        [0 , 0.15 , 0 ],
        [0 , 0.125, 0 ],
        [0 , 0.10 , 0 ],
        [0 , 0.075, 0 ],
        [0 , 0.050 , 0 ],
        [0 , 0.025, 0 ],
        [0 , 0    , 0 ] ],
    bands_above_fermi_level=All,
    projections=ProjectOnElements,
)
nlsave('sCell_Cal.hdf5', fat_bandstructure)
