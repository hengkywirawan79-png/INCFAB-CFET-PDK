# OASIS export architecture

Status: specification only; no OASIS binary encoder is implemented.

Required contract: preserve cell hierarchy, placements, repetitions, layer/datatype pairs and database-unit precision; reject unsupported geometry rather than silently dropping it; deterministic output; independent-reader round-trip tests.

Implementation stages: strict in-memory cell model; OASIS header and unit declaration; cell names and geometry records; repetition and property records; validation with two independent readers.

The current JSON manifest and GDSII writer are not OASIS output.
