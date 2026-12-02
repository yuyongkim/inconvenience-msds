"""Figure numbers, in order of first citation in the manuscript. The only place they are set.

style.save() names each output Fig<N>_<name>_<version>; the manuscript captions,
alt texts and citations must use the same numbers (tools/format_check.py counts them).
v1-v6 used four figures numbered pipeline 1, face_example 2, fit_rates 3, failure_buckets 4.
"""

FIGURE_NUMBER = {
    "policy": 1,
    "pipeline": 2,
    "face_example": 3,
    "term_lengths": 4,
    "fit_rates": 5,
    "failure_buckets": 6,
}
