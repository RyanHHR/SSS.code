# -*- coding: utf-8 -*-
device_configuration = nlread('BP_5nm0u_IV.hdf5', DeviceConfiguration)[0]       # 从IV数据结果文件读取器件参数配置
calculator = device_configuration.calculator()
metallic_regions = device_configuration.metallicRegions()
gate_voltage_list=[1.29,0.65]*Volt                                # 开状态电压与关状态电压

# 下循环两次 分别计算
for gate_voltage in gate_voltage_list:
    # Set new calculator with modified electrode voltages on the configuration
    # use the self consistent state of  the old calculation as starting input.
    new_regions = [m(value = gate_voltage) for m in metallic_regions]
    device_configuration.setMetallicRegions(new_regions)
    device_configuration.setCalculator(
        calculator(electrode_voltages=(0.65*Volt, 0*Volt)),         # 漏极偏压 源极0V
        initial_state=device_configuration)
    device_configuration.update()
    nlsave('BP-n-5-0-DOS.hdf5', device_configuration, object_id="dc %s" % gate_voltage)  # 计算结果保存
    # -------------------------------------------------------------
    # Mulliken population
    # -------------------------------------------------------------
    kpoint_grid = MonkhorstPackGrid(
    nb=13,   # 可适当增加 15
    )

    projected_local_density_of_states = ProjectedLocalDensityOfStates(
    configuration=device_configuration,
    method=LocalDeviceDensityOfStates,
    energies=numpy.linspace(-2, 2, 101)*eV,   # 1eV 对应25 个点，可适当增加
    kpoints=kpoint_grid,
    contributions=All,
    self_energy_calculator=RecursionSelfEnergy(),
    energy_zero_parameter=AverageFermiLevel,
    infinitesimal=1e-06*eV,
    )
    nlsave('BP-n-5-0-DOS.hdf5', projected_local_density_of_states, object_id="NDOS %s" % gate_voltage)  # 计算结果保存
    # ------------------------------------------------------------
