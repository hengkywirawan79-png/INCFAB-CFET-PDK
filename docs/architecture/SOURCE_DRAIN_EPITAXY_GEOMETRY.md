# Source/drain epitaxy geometry

Represent source and drain regions independently for n- and p-tier devices.
Parameters include lateral extension, epitaxial height, facet angle, recess,
doping profile, contact interface area and tier-to-tier isolation.

Record the intended material system and strain assumptions as explicit
metadata. Do not assume n- and p-type epitaxy are geometrically or materially
symmetric.

Extraction targets:
- semiconductor volume and contact area;
- channel extension and underlap;
- junction and gate-fringe capacitance;
- access resistance and current crowding;
- stressor-induced strain distribution.

Doping and strain profiles require process-specific TCAD or measurement
calibration before they can support predictive electrical models.
