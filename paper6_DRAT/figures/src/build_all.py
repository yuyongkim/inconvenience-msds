"""Rebuild every Paper 6 figure. Run from the project root:

    PYTHONIOENCODING=utf-8 python paper6_DRAT/figures/src/build_all.py
"""

import fig_face_example
import fig_failure_buckets
import fig_fit_rates
import fig_pipeline
import fig_policy
import fig_term_lengths

FIGURES = [fig_policy, fig_pipeline, fig_face_example, fig_term_lengths, fig_fit_rates, fig_failure_buckets]

if __name__ == "__main__":
    for module in FIGURES:
        module.main()
        print("built", module.__name__)
