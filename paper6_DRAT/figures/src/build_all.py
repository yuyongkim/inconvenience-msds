"""Rebuild every Paper 6 figure. Run from the project root:

    PYTHONIOENCODING=utf-8 python paper6_DRAT/figures/src/build_all.py
"""

import fig1_pipeline
import fig2_face_example
import fig3_fit_rates
import fig4_failure_buckets

FIGURES = [fig1_pipeline, fig2_face_example, fig3_fit_rates, fig4_failure_buckets]

if __name__ == "__main__":
    for module in FIGURES:
        module.main()
        print("built", module.__name__)
