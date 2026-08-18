# -*- coding: utf-8 -*-

'''
@brief
    Transfer DeviceConfiguration to Script.py in QuantumATK-2018
@ver2:
    Cannot get doping_concentration Define it first!
    Used for FET including 2DFET & 1DGGAFET
@author:
    <contributor>
@date: 2025-11-16
'''
from NanoLanguage import *
import os

doping_concentration = -0.02
# Input hdf5 file path
input_hdf5 = "long-Device_n=0.02.hdf5"  # Replace with your hdf5 file path
output_dir = "output_scripts"

# Create output directory
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# Read all DeviceConfigurations
configurations = nlread(input_hdf5, DeviceConfiguration)

if not configurations:
    print("No DeviceConfiguration objects found in the file. Please check the content.")
    exit()

# Function: Generate lattice script with vectors defined explicitly
def generate_lattice_script(lattice, region_name):
    vectors = lattice.primitiveVectors()
    vector_a = vectors[0].inUnitsOf(Angstrom)
    vector_b = vectors[1].inUnitsOf(Angstrom)
    vector_c = vectors[2].inUnitsOf(Angstrom)
    
    # Helper function to format vectors
    def format_vector(vector):
        return "[{}]".format(", ".join("{:.8e}".format(v) for v in vector))
    # Define the vectors with explicit values
    script = "# Set up lattice\n"
    script += "{}_vector_a = {}*Angstrom\n".format(region_name, format_vector(vector_a))
    script += "{}_vector_b = {}*Angstrom\n".format(region_name, format_vector(vector_b))
    script += "{}_vector_c = {}*Angstrom\n".format(region_name, format_vector(vector_c))
    script += "{}_lattice = UnitCell({}_vector_a, {}_vector_b, {}_vector_c)\n".format(region_name, region_name, region_name, region_name)
    return script

# Function: Generate elements and coordinates script
def generate_elements_and_coordinates(region, region_name):
    elements = region.elements()
    element_names = [element.name() for element in elements]  # Extract element full names
    coordinates = region.cartesianCoordinates()
    
    # Helper function to format coordinates with commas
    def format_coordinates(coords):
        return "[{}]".format(", ".join("[{:.8e}, {:.8e}, {:.8e}]".format(*map(float, coord)) for coord in coords))

    # Generate the script
    script = "# {} Elements and Coordinates\n".format(region_name)
    # Ensure elements are printed without quotes by joining them as a string
    script += "{}_elements = [{}]\n".format(region_name, ", ".join(element_names))  # Elements without single quotes
    script += "{}_coordinates = {}*Angstrom\n".format(region_name, format_coordinates(coordinates))  # Use the region-specific variable name
    
    return script


# Function: Add metallic and dielectric regions to a given region
def add_metal_regions(region, config, region_name):
    script = ""
    # Metallic Regions
    if hasattr(config, "metallicRegions"):
        metallic_regions = config.metallicRegions()
        if metallic_regions:
            script += "\n# Add metallic regions for {}\n".format(region_name)
            for i, metallic_region in enumerate(metallic_regions):
                if isinstance(metallic_region, BoxRegion):
                    script += "{}_metallic_region_{} = BoxRegion(\n".format(region_name, i)
                    script += "    0.0*Volt,\n"
                    script += "    xmin = {}*Angstrom,\n".format(metallic_region.xmin().inUnitsOf(Angstrom))
                    script += "    xmax = {}*Angstrom,\n".format(metallic_region.xmax().inUnitsOf(Angstrom))
                    script += "    ymin = {}*Angstrom,\n".format(metallic_region.ymin().inUnitsOf(Angstrom))
                    script += "    ymax = {}*Angstrom,\n".format(metallic_region.ymax().inUnitsOf(Angstrom))
                    script += "    zmin = {}*Angstrom,\n".format(metallic_region.zmin().inUnitsOf(Angstrom))
                    if region_name == 'right_electrode' or region_name == 'left_electrode':
                        zmax1 = config.electrodes()[0].bravaisLattice().primitiveVectors()[2].norm().inUnitsOf(Angstrom)
                        script += "    zmax = {}*Angstrom\n".format(zmax1)
                    else:
                        script += "    zmax = {}*Angstrom\n".format(metallic_region.zmax().inUnitsOf(Angstrom))
                    script += ")\n"
                elif isinstance(metallic_region, TubeRegion):
                    script += "{}_metallic_region_{} = TubeRegion(\n".format(region_name, i)
                    script += "    0.0*Volt,\n"
                    start_point = ", ".join("{:.8e}".format(float(coord)) for coord in metallic_region.startPoint())
                    nlprint(start_point)
                    if region_name == 'right_electrode' or region_name == 'left_electrode':
                        end_point_str  = [float(coord) for coord in metallic_region.endPoint()]
                        end_point_str [-1] = config.electrodes()[0].bravaisLattice().primitiveVectors()[2].norm().inUnitsOf(Angstrom)
                        end_point= ", ".join("{:.8e}".format(coord) for coord in end_point_str) 
                    else:
                        end_point = ", ".join("{:.8e}".format(float(coord)) for coord in metallic_region.endPoint())
                        nlprint(end_point)
                    script += "    start_point = [{}]*Angstrom,\n".format(start_point)
                    script += "    end_point = [{}]*Angstrom,\n".format(end_point)
                    script += "    inner_radius = {}*Angstrom,\n".format(metallic_region.innerRadius().inUnitsOf(Angstrom))
                    script += "    thickness = {}*Angstrom\n".format(metallic_region.thickness().inUnitsOf(Angstrom))
                    script += ")\n"
            script += "{}_metallic_regions = [{}]\n".format(region_name, ", ".join(["{}_metallic_region_{}".format(region_name, i) for i in range(len(metallic_regions))]))
            script += "{}.setMetallicRegions({}_metallic_regions)\n".format(region_name, region_name)
    return script

def add_diele_regions(region, config, region_name):
    script = ""
    # Dielectric Regions
    if hasattr(config, "dielectricRegions"):
        dielectric_regions = config.dielectricRegions()
        if dielectric_regions:
            script += "\n# Add dielectric regions for {}\n".format(region_name)
            for i, dielectric_region in enumerate(dielectric_regions):
                if isinstance(dielectric_region, BoxRegion):
                    script += "{}_dielectric_region_{} = BoxRegion(\n".format(region_name, i)
                    script += "    3.9,\n"
                    script += "    xmin = {}*Angstrom,\n".format(dielectric_region.xmin().inUnitsOf(Angstrom))
                    script += "    xmax = {}*Angstrom,\n".format(dielectric_region.xmax().inUnitsOf(Angstrom))
                    script += "    ymin = {}*Angstrom,\n".format(dielectric_region.ymin().inUnitsOf(Angstrom))
                    script += "    ymax = {}*Angstrom,\n".format(dielectric_region.ymax().inUnitsOf(Angstrom))
                    script += "    zmin = {}*Angstrom,\n".format(dielectric_region.zmin().inUnitsOf(Angstrom))
                    if region_name == 'right_electrode' or region_name == 'left_electrode':
                        zmax1 = config.electrodes()[0].bravaisLattice().primitiveVectors()[2].norm().inUnitsOf(Angstrom)
                        script += "    zmax = {}*Angstrom\n".format(zmax1)
                    else:
                        script += "    zmax = {}*Angstrom\n".format(dielectric_region.zmax().inUnitsOf(Angstrom))
                    script += ")\n"
                elif isinstance(dielectric_region, TubeRegion):
                    script += "{}_dielectric_region_{} = TubeRegion(\n".format(region_name, i)
                    script += "    3.9,\n"
                    start_point = ", ".join("{:.8e}".format(float(coord)) for coord in dielectric_region.startPoint())
                    
                    if region_name == 'right_electrode' or region_name == 'left_electrode':
                        end_point_str  = [float(coord) for coord in dielectric_region.endPoint()]
                        end_point_str [-1] = config.electrodes()[0].bravaisLattice().primitiveVectors()[2].norm().inUnitsOf(Angstrom)
                        # nlprint(end_point_str [-1] )
                        end_point= ", ".join("{:.8e}".format(coord) for coord in end_point_str) 
                    else:
                        end_point = ", ".join("{:.8e}".format(float(coord)) for coord in dielectric_region.endPoint())

                    script += "    start_point = [{}]*Angstrom,\n".format(start_point)
                    script += "    end_point = [{}]*Angstrom,\n".format(end_point)
                    script += "    inner_radius = {}*Angstrom,\n".format(dielectric_region.innerRadius().inUnitsOf(Angstrom))
                    script += "    thickness = {}*Angstrom\n".format(dielectric_region.thickness().inUnitsOf(Angstrom))
                    script += ")\n"
            script += "{}_dielectric_regions = [{}]\n".format(region_name, ", ".join(["{}_dielectric_region_{}".format(region_name, i) for i in range(len(dielectric_regions))]))
            script += "{}.setDielectricRegions({}_dielectric_regions)\n".format(region_name, region_name)

    return script


# Function: Add external potential
def add_external_potential(config):
    script = ""
    if hasattr(config, "externalPotential"):
        external_potential = config.externalPotential()
        if isinstance(external_potential, AtomicCompensationCharge):
            script += "\n# Add external potential\n"
            script += "external_potential = AtomicCompensationCharge([\n"
            script += "    ('doping', {}),\n".format(doping_concentration)
            script = script.rstrip(",\n")  # Remove trailing comma
            script += "\n])\n"
            script += "central_region.setExternalPotential(external_potential)\n"
    return script

def add_DC_and_tag(config):
    script = ""
    if hasattr(config, "electrodes"):
        electrodes = config.electrodes()
        all_elements = []
        for electrode in electrodes:
            elements = electrode.elements()
            # element_ids = [element.atomicNumber() for element in elements]
            element_id1 = list(range(len(elements)))
            element_id2 = list(range(len(config.elements()) - len(elements), len(config.elements())))
            all_elements.extend(element_id1 + element_id2)
            #equivalent_electrode_lengths = electrode.primitiveVectors[2].norm()
            equivalent_electrode_lengths = electrode.bravaisLattice().primitiveVectors()[2].norm().inUnitsOf(Angstrom)
            #nlprint(equivalent_electrode_lengths)
            break
    
        #  DeviceConfiguration 
        #electrode = config.electrodes()  # 
        script += "\n# Define DeviceConfiguration\n"
        script += "device_configuration = DeviceConfiguration(\n"
        script += "    central_region,\n"
        script += "    [left_electrode, right_electrode],\n"
        script += "    equivalent_electrode_lengths=[{}, {}]*Angstrom,\n".format(
            equivalent_electrode_lengths, equivalent_electrode_lengths
        )
        script += ")\n"

        script += "\n# Add tags\n"
        script += "device_configuration.addTags('doping', {})\n".format(all_elements)


    return script




# Process DeviceConfiguration
for i, config in enumerate(configurations):
    try:
        central_region = config.centralRegion()
        left_electrode = config.electrodes()[0]  # Assuming the first electrode is left
        right_electrode = config.electrodes()[1]  # Assuming the second electrode is right
        # config_id = config.id().replace(" ", "_")
        # script = "# Device Configuration {}\n".format(config_id)
        script = "# Device Configuration {}\n".format(i + 1)

        # Left Electrode
        script += "\n# Left Electrode Lattice\n"
        script += generate_lattice_script(left_electrode.bravaisLattice(), "left_electrode")
        
        script += "\n# Left Electrode Elements and Coordinates\n"
        script += generate_elements_and_coordinates(left_electrode, "left_electrode")
        
        script += "\n# Define BulkConfiguration for Central Region\n"
        script += "left_electrode = BulkConfiguration(\n"
        script += "    bravais_lattice=left_electrode_lattice,\n"
        script += "    elements=left_electrode_elements,\n"
        script += "    cartesian_coordinates=left_electrode_coordinates\n"
        script += ")\n" 

        script += "\n# Add regions for Left Electrode\n"
        script += add_diele_regions(left_electrode, config, "left_electrode")
        


        # Right Electrode
        script += "\n# Right Electrode Lattice\n"
        script += generate_lattice_script(right_electrode.bravaisLattice(), "right_electrode")
       
        script += "\n# Right Electrode Elements and Coordinates\n"
        script += generate_elements_and_coordinates(right_electrode, "right_electrode")

        script += "\n# Define BulkConfiguration for Central Region\n"
        script += "right_electrode = BulkConfiguration(\n"
        script += "    bravais_lattice=right_electrode_lattice,\n"
        script += "    elements=right_electrode_elements,\n"
        script += "    cartesian_coordinates=right_electrode_coordinates\n"
        script += ")\n" 

        script += "\n# Add regions for Right Electrode\n"
        script += add_diele_regions(right_electrode, config, "right_electrode")
       


        # Central Region
        script += "\n# Central Region Lattice\n"
        script += generate_lattice_script(central_region.bravaisLattice(), "central_region")
        
        script += "\n# Central Region Elements and Coordinates\n"
        script += generate_elements_and_coordinates(central_region, "central_region")                             

        script += "\n# Define BulkConfiguration for Central Region\n"
        script += "central_region = BulkConfiguration(\n"
        script += "    bravais_lattice=central_region_lattice,\n"
        script += "    elements=central_region_elements,\n"
        script += "    cartesian_coordinates=central_region_coordinates\n"
        script += ")\n" 

        script += "\n# Add regions for Central Region\n"
        script += add_diele_regions(central_region, config, "central_region")
        script += add_metal_regions(central_region, config, "central_region")
 
  


        # Add external potential & Device Configuration
        script += "\n# External Potential\n"
        script += add_external_potential(config)

        script += add_DC_and_tag(config)

        script += "\n# Save the script to a file\n"
        script_path = os.path.join(output_dir, "device_config_{}.py".format(i + 1))
        # script_path = os.path.join(output_dir, "{}.py".format(config_id))
        with open(script_path, "w") as script_file:
            script_file.write(script)

    except Exception as e:
        print("Error processing DeviceConfiguration {}: {}".format(i + 1, e))
        # print("Error processing DeviceConfiguration {}: {}".format(config.id(), e))
