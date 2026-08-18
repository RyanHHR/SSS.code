# QuantumATK 第一性原理 FET 模拟脚本集

基于 **QuantumATK-2018**（`atkpython` / `NanoLanguage`）的**第一性原理计算**脚本集合，专门服务于半导体纳米器件的 **FET 模拟计算**，覆盖器件结构构建、掺杂控制、电荷分析、光谱与输运计算等工作流。所有脚本以 `atkpython` 解释器运行。

## 功能概览

本仓库针对不同维度与构型的场效应晶体管（FET）提供一套完整的建模与后处理脚本：

- **器件构建**：从原胞（`unitcell.hdf5`）出发，构建 1D 栅极全包围（GAA）、2D、2D 双栅异质结等 FET 器件，支持扫描栅长 `Lg`、欠叠长 `UL` 等几何参数。
- **掺杂控制**：批量构建不同掺杂浓度（p 型 / n 型）的器件，用于掺杂对性能影响的扫描。
- **电荷分析**：在不同栅压下计算 Mulliken 布局电荷，并自动批量后处理输出。
- **光谱与输运**：计算偏压下的局域态密度（LDDOS）与透射谱 / 电流（SC）。
- **辅助工具**：将已保存的 `DeviceConfiguration` 转换为可直接运行的 `Script.py`，便于批量数据分析。

## 环境与依赖

- **QuantumATK-2018**（`atkpython`），脚本使用 `NanoLanguage` 模块（`nlread`、`DeviceConfiguration` 等）。
- Python 3，以及 `numpy`、`math` 标准库。
- 多数脚本需在目标目录放置对应的外部结构数据文件（如 `unitcell.hdf5`、`unitcell-armchair.hdf5`、`long-Device_n=0.02.hdf5` 等），脚本运行时按硬编码文件名读取。

> 注意：脚本之间相互独立、互不引用，可单独运行；具体输入/输出文件名以各脚本头部的 `@brief` 说明及代码中硬编码的路径为准。

## 目录结构

```
.
├── device_build/       # FET 器件结构构建（含掺杂变体）
│   ├── 1DGGAFET_DeviceBuild.py        # 1D 栅极全包围(GAA) FET，扫描 Lg / UL
│   ├── 1DGGAFET_DeviceDopingBuild.py  # 1D GAA FET，批量掺杂浓度
│   ├── 2DFET_DeviceBuild.py           # 2D FET，扫描 Lg / UL
│   ├── 2DFET_DeviceDopingBuild.py     # 2D 双栅 FET，批量掺杂浓度
│   └── 2DHetjFET_DeviceBuild.py       # 2D 双栅异质结(Hetj)电极 FET
├── charge/             # Mulliken 电荷计算与后处理
│   ├── MullikenCharge_Cal.py          # 不同栅压下计算 Mulliken 电荷
│   ├── MullikenCharge_Post.py         # 读取 NC 文件，打印原子电荷
│   └── MullikenCharge_Post_v3.1.py    # 自动批量处理当前目录所有 hdf5
├── spectrum/           # 光谱与输运计算
│   └── PLDOS_SpectrumCurrent_Cal.py   # LDDOS 与透射谱/电流(SC)
├── tools/              # 辅助工具
│   └── GenerScript_from_DC.py         # DeviceConfiguration → Script.py 转换
└── cell/               # 材料原胞与测试模板
    ├── CellBand.py                    # Si 纳米线原胞能带结构模板
    └── KpointTest.py                  # K 点收敛性测试用原胞
```

## 典型工作流

1. **构建器件**：在 `device_build/` 中选择对应构型的构建脚本，运行前将原胞文件（`unitcell.hdf5` 等）置于脚本所在目录，按需修改参数后运行，输出器件结构 `.hdf5`。
2. **掺杂扫描（可选）**：使用 `*_DeviceDopingBuild.py` 批量生成不同掺杂浓度的器件。
3. **物性计算**：
   - 电荷：用 `charge/MullikenCharge_Cal.py` 在不同栅压下计算 Mulliken 电荷。
   - 光谱/输运：用 `spectrum/PLDOS_SpectrumCurrent_Cal.py` 计算 LDDOS 与透射谱/电流。
4. **后处理**：用 `charge/MullikenCharge_Post*.py` 读取结果文件、批量提取原子电荷，或先用 `tools/GenerScript_from_DC.py` 将结果 `.hdf5` 转为可编辑的 `Script.py`。

## 运行方式

QuantumATK 提供的 `atkpython` 即可运行本仓库脚本，例如：

```bash
cd device_build
atkpython 2DFET_DeviceBuild.py
```

## 说明

- 各脚本头部以 `@ver` / `@date` 记录版本演进信息，供追溯参考。
- `.hdf5`、`.nc` 等仿真数据文件体积较大，已被 `.gitignore` 排除，不入库。

## Contributors

- **Haoran Hu**（NJUPT）— 器件构建、掺杂控制、电荷分析与光谱/输运脚本维护与扩展
- **Yuting Guo (gyt)**（NJUPT）— 器件构建与 Mulliken 电荷分析的初始版本贡献
