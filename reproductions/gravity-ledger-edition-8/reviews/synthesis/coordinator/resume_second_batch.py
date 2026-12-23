from pathlib import Path

BASE = Path('.scratch/synthesis-integration/repo/results/zero-citation')

def replace(name, old, new, count=1):
    path = BASE / name
    text = path.read_text()
    found = text.count(old)
    assert found == count, (name, old[:140], found, count)
    path.write_text(text.replace(old, new))

# Resume after the D1 dependency sentence; handle the two generator variants separately.
replace('build_single_paper.py',
'''The explicit moving wall only computes a two-parameter matrix family; it supplies neither set of physical premises. $\\square$''',
'''The explicit moving wall only computes a two-parameter matrix family; it supplies neither set of physical premises. This is a dependency statement about the present manuscript, not a model-theoretic independence theorem. $\\square$''')
replace('build_single_paper.py',
'''The explicit moving wall in Part II only computes a two-parameter matrix family; it supplies neither set of physical premises. $\\square$''',
'''The explicit moving wall in Part II only computes a two-parameter matrix family; it supplies neither set of physical premises. This is a dependency statement about the present manuscript, not a model-theoretic independence theorem. $\\square$''')

# L-P7: retain a precise residual dependency disclosure in both modes.
residual = '''The manuscript is citation-free, but citation-free is not by itself a proof that every standard mathematical ingredient has been derived. Proposition R.37 still uses nonnegative two-dimensional integration and polar change of variables for the Gaussian integral, and Lemma 1.4 still uses general planar contour-deformation and winding facts. These are mathematical library dependencies, distinct from the explicitly registered physical premises. They must either be proved internally or explicitly delimited as standard-mathematics premises before the manuscript is described as strictly self-contained.'''
replace('D1-paper-skeleton-paper_part.md',
'''These are the remaining elementary proof-completion tasks; no citation may replace them.''',
'''These are the remaining elementary proof-completion tasks; no citation may replace them.

''' + residual)
replace('build_single_paper.py',
'''The finite proofs use only the hypotheses
printed with their statements; no literature citation is used to fill a step.''',
residual)

# The subtitle and local scope language must match that disclosure.
replace('build_single_paper.py',
'''## A self-contained derivation without literature citations''',
'''## A citation-free derivation with explicit mathematical and physical premises''', count=2)
replace('build_single_paper.py',
'''## Fully expanded edition — a self-contained derivation without literature citations''',
'''## Fully expanded edition — a citation-free derivation with explicit mathematical and physical premises''')
replace('D5-offset-entropy-paper_part.md',
'''No unproved external mathematical theorem is needed in this section.''',
'''No literature citation is used in this section. The residual standard contour/deformation toolkit is registered as a mathematical dependency in Part 0, not as a physical premise.''')

# H2: clarify the screen comparison and conditional scale conversions in Appendix B.
replace('build_single_paper.py',
'''From the repository root, the suite is reproduced by:''',
'''The screen script's comparison column uses only the separately stipulated
function-to-function comparison $R(X)=X/(1-e^{-\\sqrt X})$; it is neither a
galaxy data set nor a derived empirical law. Its $a_0$ value is a stipulated
physical input and its printed $\\hbar$ is truncated. The resulting scale
conversions are conditional numerical substitutions, not exact physical predictions.

From the repository root, the suite is reproduced by:''')

# H3: include all late supplements in the local proof recaps.
replace('D2-operators-tangent-paper_part.md',
'''- Idempotency, commutation, spectral range separation, and rank/trace of the finite Riesz integral; fixed-contour continuity, Lipschitz estimates, inherited regularity, differentiation, analyticity, and constancy of the enclosed count.''',
'''- Idempotency, commutation, spectral range separation, and rank/trace of the finite Riesz integral; fixed-contour continuity, Lipschitz estimates, inherited regularity, differentiation, analyticity, and constancy of the enclosed count.
- Nilpotent block functional traces, with matrix dimension distinguished from nilpotence order (Lemma 1.5A).''')
replace('D3-reciprocity-wall-source-paper_part.md',
'''6. The general selected first source derivative, its full-spectrum determinant specialization, and the uniform resolvent expansion used to justify differentiation.''',
'''6. The general selected first source derivative, its full-spectrum determinant specialization, the uniform resolvent expansion used to justify differentiation, and the geometry/selected-record scale corollary (Proposition R.26A).''')
replace('D3-reciprocity-wall-source-paper_part.md',
'''10. The algebraic completion of the square for the separately assumed quadratic energy.''',
'''10. The algebraic completion of the square for the separately assumed quadratic energy.
11. The finite Gaussian normalization (Proposition R.37) and the eliminated-hidden-block and zero-time memory identities (Proposition R.38).''')
replace('D4-stress-baselines-paper_part.md',
'''7. Exact count volume when constant diagonal density is supplied; area upper bounds when the boundary-row bound, exponential locality, or finite range is supplied; and the conditional intermediate-eigenvalue criterion for logarithmic upper and lower bounds.''',
'''7. Exact count volume when constant diagonal density is supplied; area upper bounds when the boundary-row bound, exponential locality, or finite range is supplied; and the conditional intermediate-eigenvalue criterion for logarithmic upper and lower bounds.
8. The determinant phase-wrap statement and its $d\\ge3$ root-of-unity example (Proposition 4.12A).''')
replace('D5-offset-entropy-paper_part.md',
'''6. Quantum relative-entropy nonnegativity from the scalar logarithm inequality and spectral overlaps: Lemma 3 and Theorem 3.''',
'''6. Quantum relative-entropy nonnegativity and its equality case from the scalar logarithm inequality and spectral overlaps: Lemma 3 and Theorem 3.''')
replace('D5-offset-entropy-paper_part.md',
'''8. The same-reference no-go, the explicit different-reference derivative, and the diagonal quadratic expansion: Theorem 5 and Propositions 2–3.''',
'''8. The same-reference no-go, the explicit different-reference derivative, and the diagonal quadratic expansion: Theorem 5 and Propositions 2–3.
9. The general regional Schur identity and its exact balanced specialization (Theorem 0.1A).''')
replace('D1-paper-skeleton-paper_part.md',
'''6. The explicit moving wall, its fixed-contour records, finite-step excess, distinct proxy boundary, and record/geometry independence.''',
'''6. The explicit moving wall, its fixed-contour records, finite-step excess, distinct proxy boundary, record/geometry independence, and the compatible-transport scale corollary.''')

# H4: register response-implementation premises without disturbing simplified DRIVE removal.
response_entry = '''**RESPONSE-IMPLEMENTATION:** realizable calibrated probes are required only for operational tomography; Proposition R.38 separately stipulates its exact retained/hidden equations and any physical memory realization. The polarization, variation-of-constants, and zero-time identities are proved independently of those realizations.'''
replace('D1-paper-skeleton-paper_part.md',
'''8. **GAUSSIAN-REGION:** the physical state and region split. The Schur identity additionally needs the displayed determinant balance; the offset inequality itself does not.
9. **DRIVE:**''',
'''8. **GAUSSIAN-REGION:** the physical state and region split. The Schur identity additionally needs the displayed determinant balance; the offset inequality itself does not.
9. ''' + response_entry + '''
10. **DRIVE:**''')
replace('D1-paper-skeleton-paper_part.md',
'''10. **DATA:** every numerical input''',
'''11. **DATA:** every numerical input''')
replace('D3-reciprocity-wall-source-paper_part.md',
'''5. **Physical energy interpretation:** the quadratic energy, physical inner product and units, source calibration, spatial Green kernel, meaning of $r$, and force identification in Proposition R.36 are additional assumptions. None is derived from matrix response theory.''',
'''5. **Physical energy interpretation:** the quadratic energy, physical inner product and units, source calibration, spatial Green kernel, meaning of $r$, and force identification in Proposition R.36 are additional assumptions. None is derived from matrix response theory.
6. ''' + response_entry)
replace('build_single_paper.py',
'''        "9. **DRIVE:** any retained driven two-band model, conjugate arm, phase matching, and laboratory realization.\\n10. **DATA:**",
        "9. **DATA:**",''',
'''        "10. **DRIVE:** any retained driven two-band model, conjugate arm, phase matching, and laboratory realization.\\n11. **DATA:**",
        "10. **DATA:**",''')

print('second-batch source edits applied')
