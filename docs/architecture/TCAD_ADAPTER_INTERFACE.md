# TCAD adapter interface

A vendor adapter consumes the neutral region manifest plus geometry, material,
doping, mesh and boundary-condition datasets. It must implement:
1. region/solid construction;
2. material and interface assignment;
3. contact creation and terminal ordering;
4. doping and work-function assignment;
5. mesh generation and refinement;
6. physical model activation;
7. solver setup and bias sequencing;
8. result export with units and provenance.

Adapter output must include tool name/version, input hashes, mesh statistics,
convergence status and generated deck paths. Never silently translate an
unsupported material, boundary condition or physical model.
