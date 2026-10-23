# A higher detector and its current descendant

**Continuation update, 2026-10-24.** The [socle-bosonization argument](socle-bosonization.md), combined with the established spectral-flow obstruction, now proves [CFT type of every standing holomorphic completion and its étale subextension](holomorphic-completion-cft.md). This supersedes the completion-vacuum gap mentioned below. The earlier calculations retain their stated scope; the new author proof has not received independent review, and Lin–Pei divisibility remains unresolved.

Research date: 2026-10-23. The entry was reread for the continuation from `516ca1c`. This note advances the first higher-weight detector problem left by the [general weight-two theorem](maximal-torus-detector.md). It gives a canonical actual current with scalar anomaly from any minimal detector, and determines why the highest multiplication commutators cannot supply a current with nonzero socle character. It also identifies the exact failure of symmetry in the direct current-anchor product. These results do not establish real spectrum or exclude every higher detector. They are author deductions, without a separate review claim.

## Minimal detector

Use the standing holomorphic hypotheses and write

\[
B=H_0,\qquad \mathfrak m=\operatorname{rad}B,
\qquad \varepsilon:B\longrightarrow\mathbb C.
\tag{1}
\]

Suppose \(B\ne\mathbb C1\). Irreducibility of the Zhu top implies that some homogeneous zero mode does not preserve \(\mathfrak m\). Let \(k\) be its least possible conformal weight. The preceding theorem gives \(k>2\). Choose

\[
v\in H_k,\qquad a\in\mathfrak m,
\qquad \varepsilon(o(v)a)\ne0.
\tag{2}
\]

Every zero mode of conformal weight less than \(k\) preserves \(\mathfrak m\). For any \(b\in B\), the actual commutator is

\[
[b_{-1},o(v)]
=\sum_{j=0}^{k-1}(-1)^j o(b_jv).
\tag{3}
\]

Every state on the right has weight less than \(k\). Consequently \([o(v),M_b]\) preserves \(\mathfrak m\), and

\[
\varepsilon o(v)(\mathfrak m^2)=0.
\tag{4}
\]

Thus a minimal detector still detects a tangent class, even though its differential order need not be two.

## A quasiprimary representative

The detector can be chosen quasiprimary:

\[
L_1v=0.
\tag{5}
\]

Here is an explicit projection, avoiding any assumption that the entire Möbius representation is semisimple. For \(v\in H_k\), \(k\geq2\), set

\[
P_kv=\sum_{j=0}^{k}
\frac{(-1)^jT^jL_1^jv}
{j!\,(2k-2)(2k-3)\cdots(2k-j-1)},
\tag{6}
\]

where the denominator for \(j=0\) is one. The relation \([L_1,T]=2L_0\) makes consecutive terms cancel after applying \(L_1\); the final term vanishes because \(L_1^{k+1}v=0\). Thus \(L_1P_kv=0\), and \(v-P_kv\in T H_{k-1}\). Since \(o(Tw)=-(\operatorname{wt}w)o(w)\), the difference of their zero modes preserves \(\mathfrak m\). Replacing \(v\) by \(P_kv\) therefore retains (2).

Skew symmetry on \(B\) gives

\[
o(v)a=(-1)^k a_{k-1}v.
\tag{7}
\]

Hence

\[
q=a_{k-1}v\in B^\times,
\qquad h=a_{k-2}v\in H_1
\tag{8}
\]

are actual VOA states. Since every weight-zero state is primary,

\[
L_1h=-kq.
\tag{9}
\]

This already gives a unit-valued current anomaly, regardless of the differential order of \(o(v)\).

## Logarithmic scalar anomaly

The unit in (9) can be removed without a semisimplicity hypothesis. Put

\[
c=q^{-1},\qquad h'=c_{-1}h,
\qquad D'=h'_0,
\qquad w=\log\!\left(\frac{c}{\varepsilon(c)}\right)\in\mathfrak m.
\tag{10}
\]

The logarithm is a finite sum in the local algebra \(B\). Write \(D=h_0\). The mode identity \([L_1,c_{-1}]=-c_0\), skew symmetry \(c_0h=-Dc\), and the anchor identity \(D'|_B=cD|_B\) give

\[
L_1h'=cL_1h+Dc=-k1+Dc,
\qquad D'w=Dc.
\tag{11}
\]

Therefore the grading-preserving conformal deformation

\[
\widetilde\omega=\omega+\frac12T^2w
\tag{12}
\]

satisfies

\[
\boxed{\quad\widetilde L_1h'=-k1.\quad}
\tag{13}
\]

As in the preceding conformal-deformation result, it preserves \(T,L_0\), the central charge, rationality, holomorphicity and self-contragredience. In particular \(u=-h'/k\) is an actual scalar-anomalous current. Its zero mode is conformal for \(\widetilde\omega\), has trace \((k/2)\dim B\) before this final rescaling, and acts by \(k\) on the socle line before rescaling.

This calculation does not preserve the spectrum of the original \(h_0\): replacing \(h\) by \(c_{-1}h\) changes the actual current. It proves existence of the scalar anomaly, but supplies no real-spectrum conclusion for \(D'\). That remains exactly the input missing from the holomorphic Jacobi obstruction.

More generally, the same calculation scalarizes any current whose \(L_1\)-image is a unit. The special value \(-k\) in (13) comes from the quasiprimary detector relation (9).

## The highest commutator has zero character

The conformal-weight filtration gives an exact differential-order statement. Equation (3) lowers the weight of a zero-mode representative by at least one. Iterating it \(k+1\) times gives zero, so \(o(v)|_B\) is a differential operator of order at most \(k\).

More precisely, for \(a_1,\ldots,a_{k-1}\in\mathfrak m\), define

\[
K=\operatorname{ad}(a_{1,-1})\cdots
\operatorname{ad}(a_{k-1,-1})o(v).
\tag{14}
\]

All weight-zero modes commute. At this depth, only terms containing exclusively zero-index modes, or exactly one mode of index one, can survive. Thus, as operators on the entire VOA,

\[
K=h_0-q_{-1},
\tag{15}
\]

where

\[
h=a_{1,0}\cdots a_{k-1,0}v\in H_1,
\tag{16}
\]

\[
q=\sum_{i=1}^{k-1}
a_{i,1}\!\prod_{j\ne i}a_{j,0}v\in B.
\tag{17}
\]

For each summand of (17), the state to which \(a_{i,1}\) is applied belongs to \(H_2\). The completed general weight-two theorem therefore implies

\[
q\in\mathfrak m.
\tag{18}
\]

Taking the ordinary trace of the iterated commutator on \(B\) gives

\[
\operatorname{Tr}_B h_0
=\operatorname{Tr}_B M_q
=0.
\tag{19}
\]

The same conclusion holds on every \(H_n\), using the established [nilpotence of radical weight-zero modes](top-weight-zero-comparison.md#every-ordinary-trace-sees-only-the-residue-character). For a derivation of the finite Frobenius algebra \(B\), its trace is half the dimension times its scalar action on the socle. Hence

\[
h_0\operatorname{Soc}(B)=0.
\tag{20}
\]

Equivalently, \(\varepsilon(L_1h)=0\). Thus the current part at the end of the highest commutator chain has zero socle character. It cannot directly represent the forced outer-torus direction whose socle character is nonzero.

For a repeated input \(a\), (15) becomes the especially short identity

\[
\operatorname{ad}(a_{-1})^{k-1}o(v)
=(a_0^{k-1}v)_0
-(k-1)(a_1a_0^{k-2}v)_{-1}.
\tag{21}
\]

This explains why simply iterating multiplication commutators until a current appears loses the needed anomaly. The obstruction holds for arbitrary higher states \(v\), not only a minimal detector.

## The direct anchor is not symmetric

The traceful current in (8) uses a single high-index contraction instead. For fixed \(v\in H_k\), define

\[
A_v(a,b)=(a_{k-2}v)_0b.
\tag{22}
\]

It is a derivation in its second input. Skew symmetry and commuting weight-zero modes give the exact identity

\[
A_v(a,b)
=-b_0a_{k-2}v
=-a_{k-2}b_0v
=(-1)^k o(b_0v)a.
\tag{23}
\]

Consequently

\[
\boxed{\quad
A_v(a,b)-A_v(b,a)
=(-1)^k\bigl(o(b_0v)a-o(a_0v)b\bigr).
\quad}
\tag{24}
\]

The right side involves actual zero modes of weight \(k-1\). Minimality only shows that it belongs to \(\mathfrak m\) when \(a,b\in\mathfrak m\); it does not put it in \(\mathfrak m^2\), nor make it zero. Hence even the tangent anchor product need not be symmetric on the currently established hypotheses. The commutative triangular-algebra idempotent lemma in the weight-two proof cannot be applied to (22).

The first-input Leibniz defect is also explicit. Normal ordering, followed by restriction of the current zero modes to \(B\), gives

\[
A_v(ab,c)-aA_v(b,c)-bA_v(a,c)
=\sum_{i=0}^{k-3}
\bigl(b_{k-3-i}a_i v\bigr)_0c.
\tag{25}
\]

Terms involving a derivative of a weight-zero state have zero anchor on \(B\) and disappear from this formula. For \(k=2\) the sum is empty. For \(k=3\) it is the single symmetric triderivation \((b_0a_0v)_0c\), which belongs to the zero-character sector identified in (20). Equations (24)–(25) isolate the two precise properties that are automatic in weight two and are missing at higher weight.

## An odd-weight finite obstruction model

Adjointness and the tangent property alone do not exclude an odd first detector. On

\[
B=\mathbb C[x]/(x^3),\qquad \lambda=[x^2],
\tag{26}
\]

define

\[
Q1=0,\qquad Qx=-1,\qquad Qx^2=x.
\tag{27}
\]

Then \(Q^\dagger=-Q\), as a quasiprimary odd-weight zero mode would satisfy, and \(\varepsilon Q\) kills \(\mathfrak m^2\) while detecting \(x\). If \(E=M_x\), direct calculation gives

\[
\operatorname{ad}(E)^3Q=6M_{x^2}\ne0,
\qquad \operatorname{ad}(E)^4Q=0.
\tag{28}
\]

Thus its intrinsic differential order is three. This is only a finite Frobenius-algebra model of the indicated operator constraints; no realization as a VOA mode is asserted. Its role is to locate the additional information a universal argument must use.

## Remaining target

A higher minimal detector now supplies a scalar-anomalous current by (8)–(13), while its highest current descendants all have zero socle character by (14)–(20). The direct current anchors retain the lower-weight defects (24)–(25). A further proof must either control those defects enough to produce real spectrum, or compress a suitable semisimple torus derivation to a represented current with a uniform finite-state bound. Neither conclusion follows from the calculations here.
