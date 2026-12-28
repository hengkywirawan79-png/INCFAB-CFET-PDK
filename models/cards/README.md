# CFET model cards

Model cards are JSON parameter instances validated against
`schemas/unified_device_model.schema.json`. Keep one file per device, polarity,
geometry and process corner. Values must carry provenance; assumed values must
never be presented as measured or calibrated.

A model card is a parameter package, not a guarantee that every parameter is
consumed by every model implementation. Check the model-version compatibility
matrix before simulation.
