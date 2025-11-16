# -*- coding: utf-8 -*-
# -------------------------------------------------------------
# Bulk Configuration
# -------------------------------------------------------------

# Set up lattice
lattice = Triclinic(3.212723*Angstrom, 3.212723*Angstrom, 10.000278*Angstrom, 90.0*Degrees, 90.0*Degrees, 120.0*Degrees)

# Define elements
elements = [Boron, Phosphorus]

# Define coordinates
fractional_coordinates = [[ 0.      ,  0.      ,  0.      ],
                          [ 0.333333,  0.666667,  0.      ]]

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
    na=31,
    nb=31,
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
nlsave('rCell_Cal.hdf5', bulk_configuration)

# -------------------------------------------------------------
# Bandstructure
# -------------------------------------------------------------
bandstructure = Bandstructure(
    configuration=bulk_configuration,
    kpoints = [[0.0,0.0,0.0],
               [0.025,0.0,0],
               [0.05,0.0,0],
               [0.075,0.0,0],
               [0.1,0.0,0],
               [0.125,0,0],
               [0.15,0.0,0],
               [0.175,0.0,0],
               [0.2,0.0,0],
               [0.225,0.0,0],
               [0.25,0.0,0],
               [0.275,0.0,0],
               [0.3,0.0,0],
               [0.325,0.0,0],
               [0.35,0.0,0],
               [0.375,0.0,0],
               [0.4,0.0,0],
               [00.425,0.0,0],
               [0.45,0.0,0],
               [0.475,0.0,0],
               [0.5,0.0,0],
               
               [0.492,0.0167,0],
               [0.484,0.0334,0],
               [0.476,0.0501,0],
               [0.468,0.0668,0],
               [0.460,0.0835,0],
               [0.452,0.1002,0],
               [0.444,0.1169,0],
               [0.436,0.1336,0],
               [0.428,0.1503,0],
               [0.420,0.167,0],
               [0.412,0.1837,0],
               [0.404,0.2004,0],
               [0.396,0.2171,0],
               [0.388,0.2338,0],
               [0.380,0.2505,0],
               [0.372,0.2672,0],
               [0.364,0.2839,0],
               [0.356,0.3006,0],
               [0.348,0.3173,0],
               [0.3333,0.3333,0],
               
               [0.3173,0.3173,0],
               [0.3006,0.3006,0],
               [0.2839,0.2839,0],
               [0.2672,0.2672,0],
               [0.2505,0.2505,0],
               [0.2338,0.2338,0],
               [0.2171,0.2171,0],
               [0.2004,0.2004,0],
               [0.1837,0.1837,0],
               [0.167,0.167,0],
               [0.1503,0.1503,0],
               [0.1336,0.1336,0],
               [0.1169,0.1169,0],
               [0.1002,0.1002,0],
               [0.0835,0.0835,0],
               [0.0668,0.0668,0],
               [0.0501,0.0501,0],
               [0.0334,0.0334,0],
               [0.0167,0.0167,0],
               [0.0,0.0,0]],
    bands_above_fermi_level=All
    )
nlsave('rCell_Cal.hdf5', bandstructure)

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
nlsave('rCell_Cal.hdf5', density_of_states)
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
nlsave('rCell_Cal.hdf5', projected_density_of_states)

# -------------------------------------------------------------
# Fat Bandstructure
# -------------------------------------------------------------
fat_bandstructure = FatBandstructure(
    configuration=bulk_configuration,
    kpoints = [[0.0,0.0,0.0],
               [0.025,0.0,0],
               [0.05,0.0,0],
               [0.075,0.0,0],
               [0.1,0.0,0],
               [0.125,0.0,0],
               [0.15,0.0,0],
               [0.175,0.0,0],
               [0.2,0.0,0],
               [0.225,0.0,0],
               [0.25,0.0,0],
               [0.275,0.0,0],
               [0.3,0.0,0],
               [0.325,0.0,0],
               [0.35,0.0,0],
               [0.375,0.0,0],
               [0.4,0.0,0],
               [00.425,0.0,0],
               [0.45,0.0,0],
               [0.475,0.0,0],
               [0.5,0.0,0],
               
               [0.492,0.0167,0],
               [0.484,0.0334,0],
               [0.476,0.0501,0],
               [0.468,0.0668,0],
               [0.460,0.0835,0],
               [0.452,0.1002,0],
               [0.444,0.1169,0],
               [0.436,0.1336,0],
               [0.428,0.1503,0],
               [0.420,0.167,0],
               [0.412,0.1837,0],
               [0.404,0.2004,0],
               [0.396,0.2171,0],
               [0.388,0.2338,0],
               [0.380,0.2505,0],
               [0.372,0.2672,0],
               [0.364,0.2839,0],
               [0.356,0.3006,0],
               [0.348,0.3173,0],
               [0.3333,0.3333,0],
               
               [0.3173,0.3173,0],
               [0.3006,0.3006,0],
               [0.2839,0.2839,0],
               [0.2672,0.2672,0],
               [0.2505,0.2505,0],
               [0.2338,0.2338,0],
               [0.2171,0.2171,0],
               [0.2004,0.2004,0],
               [0.1837,0.1837,0],
               [0.167,0.167,0],
               [0.1503,0.1503,0],
               [0.1336,0.1336,0],
               [0.1169,0.1169,0],
               [0.1002,0.1002,0],
               [0.0835,0.0835,0],
               [0.0668,0.0668,0],
               [0.0501,0.0501,0],
               [0.0334,0.0334,0],
               [0.0167,0.0167,0],
               [0.0,0.0,0]],
    bands_above_fermi_level=All,
    projections=ProjectOnElements,
)
nlsave('rCell_Cal.hdf5', fat_bandstructure)
