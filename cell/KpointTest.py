# -*- coding: utf-8 -*-
# -------------------------------------------------------------
# Bulk Configuration
# -------------------------------------------------------------
# Set up lattice
vector_a = [5.5598830923, 0.0, 0.0]*Angstrom
vector_b = [0.0, 3.21, 0.0]*Angstrom
vector_c = [0.0, 0.0, 10.0]*Angstrom

lattice = UnitCell(vector_a, vector_b, vector_c)

# Define elements
elements = [Boron, Boron, Phosphorus, Phosphorus]

# Define coordinates
fractional_coordinates = [[ 0.166666666667,  0.25          ,  0.5           ],                          [ 0.666666666667,  0.75          ,  0.5           ],                          [ 0.833333333333,  0.25          ,  0.5           ],                          [ 0.333333333333,  0.75          ,  0.5           ]]

# Set up configuration

bulk_configuration = BulkConfiguration(    
    bravais_lattice=lattice,    
    elements=elements,    
    fractional_coordinates=fractional_coordinates    
    )



# -------------------------------------------------------------
# Calculator
# -------------------------------------------------------------

# test the k value of a direction & bdir respectively 1027
k_list = numpy.arange(1,22,2)

for k in k_list:    
    k_point_sampling = MonkhorstPackGrid(        
        na=13,        
        nb=k,        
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
nlsave('BP_ktest.hdf5', bulk_configuration)    


# -------------------------------------------------------------    
# Total Energy  
# -------------------------------------------------------------    
total_energy = TotalEnergy(bulk_configuration)    
nlsave('BP_ktest.hdf5', total_energy, object_id = 'pot'+str(k))    
nlprint(total_energy)
