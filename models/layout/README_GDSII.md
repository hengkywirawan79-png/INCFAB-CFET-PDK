# INCFAB layout export

The GDSII writer emits a limited stream containing rectangular boundary elements. Example:

    from models.layout.gdsii_writer import write_gds
    from models.layout.layer_map import DEFAULT_LAYER_MAP
    rects = [{"layer":"GATE","x1":0,"y1":0,"x2":12,"y2":30}]
    write_gds("CFET_TEST", rects, DEFAULT_LAYER_MAP, path="cfet_test.gds")

Coordinates and dbu_nm use nanometres. The output is a research interchange artifact only. Validate it with an independent GDSII reader before use.
