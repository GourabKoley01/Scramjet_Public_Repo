# Mixing and Flame Holding in SCRAMJET Engines

## Overview
This repository contains the documentation, technical reports, experimental image processing scripts, and visual simulation results for my B.Tech thesis investigating air-fuel mixing and jet penetration in Mach 2 scramjet combustors. The study evaluates three combustor wall configurations to identify designs that maximize mixing efficiency without significant total pressure loss.

* **Configurations Tested:** Direct Fuel Injection (DFI), Direct Transverse Ejection (DTE), and DTE with pylon ($\text{DTE}_\text{py}$).
* **Key Finding:** Achieved a **3.5× improvement** in fuel jet penetration height using the pylon configuration via induced oblique shocks.
* **Intellectual Property:** This research directly supports and extends design concepts protected under Indian Patent **Application No: 202311048961** (Novel Cavity-Based Scramjet Combustor Geometry).

---

## 🔬 Experimental Setup
Cold-flow testing was conducted to visualize shock structures and capture density gradients.

* **Facility:** Direct-connect high-enthalpy supersonic wind tunnel.
* **Flow Conditions:** Mach 2 flow with inlet pressures ranging from 90–150 psi.
* **Fuel Surrogate:** Helium ($\text{He}$).
* **Data Acquisition:** High-speed Schlieren imaging (Chronos 1.4 camera at 4539 fps).
* **Post-Processing:** Custom MATLAB image processing scripts to quantify jet penetration height. *(Scripts available in the `/code_for_measurement/` directory).*

---

## 💻 Computational Fluid Dynamics (CFD) Setup
To complement the experimental data, comprehensive 3D compressible simulations were performed.

### Mesh Generation
* **Software:** Cadence Pointwise
* **Type:** 3D Structured Hexahedral Mesh
* **Size:** 8.4M to 10.8M cells

### Solver Configuration
* **Software:** Ansys Fluent
* **Solver Type:** Density-Based, Compressible RANS
* **Flux Scheme:** AUSM (Advection Upstream Splitting Method)
* **Spatial Discretization:** Second-Order Upwind
* **Turbulence Model:** $k-\omega$ SST

### Combustion Modeling
* **Reactions:** Single-step $\text{H}_2\text{--O}_2$ reacting simulations
* **Chemistry:** Volumetric Finite-Rate / No-TCI (Turbulence-Chemistry Interaction) species transport

---

## 📊 Key Results & Conclusions
1. **Jet Penetration:** Measured penetration heights were 2.26 mm (DFI), 3.90 mm (DTE), and 8.06 mm ($\text{DTE}_\text{py}$). 
2. **Mixing Mechanism:** 3D mixing is dominantly driven by the growth of contra-rotating vortex pairs (CVP).
3. **Efficiency:** The DTE configuration demonstrated consistently stronger downstream mixing (indicated by higher $\text{H}_2/\text{H}_2\text{O}$ mass fractions) compared to baseline DFI.

---

## 📁 Repository Structure
* `/report/` - Full B.Tech thesis documentation detailing methodology, governing equations, and literature validation.
* `/results/` - Extracted post-processing data, charts, and flow visualizations (`.mp4` animations).
* `/mesh_files/` - Base mesh properties, boundary condition parameters, and Pointwise grid scripts.
* `/code_for_measurement/` - MATLAB processing scripts for high-speed Schlieren image analysis.

---

## ⚠️ Repository Notes & Disclaimers
> **File Size Constraints:** Raw Ansys Fluent `.cas` and `.dat` data files have been omitted from this repository due to GitHub's file size limitations ($>100\text{ MB}$). Full boundary condition tables, solver logs, and grid convergence parameters are comprehensively documented in the main thesis report.

>Raw 3D CAD geometries, detailed dimensional drawings, and proprietary wall-cavity coordinates have been withheld from this public repository due to confidentiality framework restrictions 
