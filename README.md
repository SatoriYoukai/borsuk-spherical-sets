# Orthogonality graphs and Borsuk partitions

Siyuan Li

## A height criterion for compact five-colourings of orthogonality graphs

[Paper](heights.pdf) · [LaTeX source](heights.tex)

Let $V$ be a compact set of unit vectors in $\mathbb{R}^5$ with
pairwise nonnegative inner products. Suppose that a linear height
is positive on $V$ and takes only finitely many values at the
endpoints of orthogonal pairs. **Five compact sets cover $V$ with
a uniform positive inner product bound within each set.** The sets
may overlap. Theorem 1 only needs local constancy at the two ends
of each pair minimising the sum of squared heights among orthogonal
pairs, relative to the set of endpoints of all orthogonal pairs.

* The proof in Sections 1–4 uses both appendices. Appendix A proves
  the local recolouring lemma. Appendix B gives a criterion using
  three orthogonal supporting directions without a height assumption.
  Section 1 uses it to rule out an orthogonal triple in a counterexample.
* Section 5 gives a uniform version and an example with edges between
  two infinite levels.
* Section 6 gives a sufficient condition for strict five-part
  Borsuk partitions in four dimensions. It requires a lift by
  one coordinate that gives nonnegative inner products and
  sends diameter pairs to orthogonal pairs, with a condition on
  the normalised height. The section includes an example on
  three concentric spheres with explicit restrictions on distances between layers,
  and a set of twelve points for which the lift is impossible about
  every origin.

This paper has a self-contained proof and uses no computer calculation.
The Borsuk number for general bounded sets in four dimensions remains
open.

## Orthogonality in five dimensions and Borsuk partitions of subsets of the three-sphere

The [earlier paper](main.pdf) proves two results.

* A finite family of nonzero vectors in $\mathbb{R}^5$ with pairwise
  nonnegative inner products can be coloured with five colours so that
  vectors of the same colour have strictly positive inner product.
* Every subset of a sphere in $\mathbb{R}^4$ of positive Euclidean
  diameter $D$ can be partitioned into at most five sets of diameter
  at most $\tau D$ for an absolute $\tau<1$. Four parts suffice when
  the diametral angle is at most a right angle.

The five coordinate vectors require five colours, and the vertices of a
regular four-simplex require five parts. The proof gives no numerical value for
$\tau$. The spherical result requires the points to lie on a common
sphere. The Borsuk number of general bounded sets in four dimensions
is not determined here.

### Application and proof

[Proposition 4](main.pdf#page=5) gives chromatic number five for the
graph of main diagonals of every negatively self-polar four-polytope.
This answers the four-dimensional case of
[Jensen's Question 9.4 in arXiv:1902.00784v1](https://arxiv.org/pdf/1902.00784v1#page=32).
The lower bound appears in
[Theorem 8.2 of the same preprint](https://arxiv.org/pdf/1902.00784v1#page=27).
Jensen introduces the question by discussing Lovász's work on
polytopes whose vertices are equidistant from the origin. Our upper
bound follows directly from the orthogonality theorem and requires
no common distance from the origin.

For a finite subset of the unit sphere with minimum inner product
$-c\le0$, adjoining the coordinate $\sqrt c$ turns diameter pairs
into orthogonal pairs. The first theorem then gives the required
partition. For infinite sets, excluding diameter pairs alone gives
no strict bound on the supremum of distances within a class.
Sections 4–6 and Appendix A address this issue through compact
covers and the geometry at points of accumulation.

The [LaTeX source](main.tex) credits earlier work, including
[Sager611's orthogonality notes](https://github.com/Sager611/riemann/blob/7d89de15eadea4cfb0a88fac1f34c129c05e8390/Borsuk/notes/p20_nonobtuse.md),
[edge projections](https://github.com/Sager611/riemann/blob/7d89de15eadea4cfb0a88fac1f34c129c05e8390/Borsuk/agents/sph/notes/edgeplane.md)
and [the three-contact argument](https://github.com/Sager611/riemann/blob/7d89de15eadea4cfb0a88fac1f34c129c05e8390/Borsuk/agents/borsukhalf4/CLOSED.md).
No claim of priority is made.

## Verification

In the earlier paper the orthogonality proof and the obtuse-angle argument require no
calculation by computer. For nonobtuse angles, [Appendix B](cover3d.tex)
uses an [integer certificate and verifier](verify.py) for an auxiliary
three-dimensional covering bound. The same appendix and verifier are
shared with the author's manuscript on approximate reflection symmetry
in four dimensions.

To check that auxiliary bound and rebuild both PDFs with Python 3 and
Tectonic, run the following in a POSIX shell.

~~~sh
python -IBS verify.py
SOURCE_DATE_EPOCH=1798267566 tectonic main.tex
SOURCE_DATE_EPOCH=1798698900 tectonic heights.tex
~~~

The verifier needs only the Python standard library. It checks 16
and 18 faces in the two cases and reports the largest squared distances
for each colour, with witness indices. The respective maxima over the
four colours are $928433566353$ and $928808304603$, both below
$963750^2$ at scale $10^6$. The timestamps are fixed build parameters. Different versions of
Tectonic or its TeX bundle can change the output bytes. The file
[SHA256SUMS](SHA256SUMS) lists the supplied files.

## Disclosure

Siyuan Li set the research goals and acceptance criteria. OpenAI
Codex with GPT models developed the arguments, wrote the manuscripts
and verification code, and conducted the internal reviews. There
has been no independent human verification.
