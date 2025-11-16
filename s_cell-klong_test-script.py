# Set up lattice
vector_a = [30.0, 0.0, 0.0]*Angstrom
vector_b = [0.0, 3.44751, 0.0]*Angstrom
vector_c = [0.0, 0.0, 5.97126]*Angstrom
lattice = UnitCell(vector_a, vector_b, vector_c)

# Define elements
elements = [Scandium, Scandium, Carbon, Chlorine, Chlorine, Scandium, Scandium,
            Carbon, Chlorine, Chlorine]

# Define coordinates
fractional_coordinates = [[ 0.458923396055,  0.250000011502,  0.750000003998],
                          [ 0.541076574945,  0.250000011502,  0.416666659998],
                          [ 0.5           ,  0.749999996502,  0.583333331998],
                          [ 0.596862835771,  0.250000011502,  0.750000003998],
                          [ 0.403137164229,  0.250000011502,  0.416666659998],
                          [ 0.458923396055,  0.750000011502,  0.250000003998],
                          [ 0.541076574945,  0.750000011502,  0.916666659998],
                          [ 0.5           ,  0.249999996502,  0.083333331998],
                          [ 0.596862835771,  0.750000011502,  0.250000003998],
                          [ 0.403137164229,  0.750000011502,  0.916666659998]]

# Set up configuration
bulk_configuration = BulkConfiguration(
    bravais_lattice=lattice,
    elements=elements,
    fractional_coordinates=fractional_coordinates
    )






# -------------------------------------------------------------
# Calculator
# -------------------------------------------------------------
k_list = numpy.arange(1,22,2)
for k in k_list:
    k_point_sampling = MonkhorstPackGrid(
        nb=k,      # need to be revised according to the cell's real direction (the long & short correspond to a/b/c in the atkpython caltulation)
        nc=17,  
        )
    numerical_accuracy_parameters = NumericalAccuracyParameters(
        occupation_method=FermiDirac(300.0*Kelvin*boltzmann_constant),
        k_point_sampling=k_point_sampling,
        density_mesh_cutoff=150.0*Rydberg,
        )

    calculator = LCAOCalculator(
        numerical_accuracy_parameters=numerical_accuracy_parameters,
        )

    bulk_configuration.setCalculator(calculator)
    nlprint(bulk_configuration)
    bulk_configuration.update()
    nlsave('klong.hdf5', bulk_configuration)  # two directions: long & short (psble:a b c)

    # -------------------------------------------------------------
    # Total Energy
    # -------------------------------------------------------------
    total_energy = TotalEnergy(bulk_configuration)
    nlsave('klong.hdf5', total_energy, object_id = 'pot'+str(k))
    nlprint(total_energy)