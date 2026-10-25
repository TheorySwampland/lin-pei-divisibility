# Primary-pair multiplication and the constant term

Research date: 2026-10-25. Status: an exact scalar relation from actual primary multiplication, a finite two-point trace map, and a proved nonvacuum-output bound under explicit ordinary OPE lattice hypotheses. One selected two-point CM bound remains unproved. No positivity or unitarity is assumed.

The [primary repair ideal](primary-trace-repair-ideal.md) leaves the constant \(nP(0)\) unchanged. The calculation here uses an actual product of weight-four primaries and its two-zero-mode trace. It reaches that constant through the vacuum contraction, while retaining the stress projection and the surviving nonvacuum return.

## Actual pair and Zhu trace

Let \(c=24n\), \(Z=P(j)\), and let

\[
C=\sum_i u_i\otimes v_i
\tag{1}
\]

be a symmetric tensor of actual weight-four Virasoro-primary states. It may be rational; its integral conductor will be retained when needed. Define

\[
r=\sum_i\langle u_i,v_i\rangle,\qquad
K_d=\sum_i u_i[7-d]v_i,\qquad
T_C(\tau)=\sum_i\operatorname{Tr}_V
o(u_i)o(v_i)q^{L_0-n}.
\tag{2}
\]

Thus \(K_d\) has bracket weight \(d\), and \(K_0=r\mathbf1\). A dual-basis Casimir has \(r=\dim P_4\), but its integral realization requires an integral inverse Gram tensor or an explicitly retained conductor.

[Dong–Mason, equation (3.7)](https://arxiv.org/html/math/0201318#S3), recalls Zhu's two-point trace identity and its Bernoulli normalization. In the normalization \(E_{2k}=1+O(q)\), it gives

\[
\boxed{
T_C
=F_{K_8}+\frac{E_2}{12}F_{K_6}
-\frac{E_4}{720}F_{K_4}
+\frac{E_6}{30240}F_{K_2}
-\frac{E_8}{1209600}rZ.
}
\tag{3}
\]

At \(\tau=i\), modular forms of weights two and six vanish, while \(E_8=E_4^2\). Therefore, with

\[
D_C=\frac{F_{K_8}(i)-T_C(i)}{E_4(i)^2},
\tag{4}
\]

the actual pair supplies

\[
rP(1728)
=1209600D_C-1680\frac{F_{K_4}(i)}{E_4(i)}.
\tag{5}
\]

Neither surviving return has been dropped. In particular, the two-zero-mode trace is not replaced by a product of one-point traces.

## Stress projection and scalar relation

The primary commutator gives, for \(m>0\),

\[
L[m]K_d=(d+3m-4)K_{d-m}.
\tag{6}
\]

Symmetry of \(C\), together with skew symmetry, gives \(K_1=0\) and \(K_3=\tfrac12L[-1]K_2\). In particular,

\[
L[2]K_2=4r\mathbf1,\qquad
L[4]K_4=12r\mathbf1,\qquad
L[2]^2K_4=24r\mathbf1.
\tag{7}
\]

Put \(u_0=60n+11\), \(w=\widetilde\omega\), and \(a=L[-2]^2\mathbf1-\tfrac35L[-4]\mathbf1\). The vacuum Virasoro projection determined by (7) is

\[
\begin{aligned}
\Pi_{\mathrm{Vir}}K_2&=\frac r{3n}w,\\
\Pi_{\mathrm{Vir}}K_4
&=\frac r{10n}L[-4]\mathbf1
+\frac{7r}{2nu_0}a.
\end{aligned}
\tag{8}
\]

For example, \(\langle K_4,a\rangle=84r/5\), while
\(\langle a,a\rangle=c(5c+22)/10\), giving the second coefficient. The \(L[-4]\mathbf1\) trace is zero.

Define the genuine nonvacuum return

\[
H_C=
\frac{F_{K_4-\Pi_{\mathrm{Vir}}K_4}(i)}{E_4(i)}.
\tag{9}
\]

The accepted stress identity is

\[
\frac{F_a(i)}{E_4(i)}
=\frac{nP(1728)+51840P'(1728)}{60}.
\tag{10}
\]

Substituting (8)–(10) into (5) yields

\[
\boxed{
nr(60n+109)P(1728)
=1209600\,nu_0D_C
-5080320\,rP'(1728)
-1680\,nu_0H_C.
}
\tag{11}
\]

The factor \(60n+109\) is a unit at two and three. Equation (11) is an actual scalar multiplication relation, rather than a correction supported in the ideal \((j)\).

The relevant coefficient valuations are

\[
\begin{array}{c|ccc}
&1209600&5080320&1680\\ \hline
v_2&8&8&4\\
v_3&3&4&1.
\end{array}
\tag{12}
\]

Consequently, if \(r\) is a local unit, the following selected bounds suffice:

\[
\begin{array}{c|cc}
&D_C&H_C\\ \hline
v_2&\ge-6-v_2(n)&\ge-2-v_2(n)\\
v_3&\ge-2-v_3(n)&\ge-v_3(n).
\end{array}
\tag{13}
\]

They imply \(4\mid nP(1728)\) at two and \(3\mid nP(1728)\) at three. These are the same selected congruences with \(P(0)\), since \(1728\) is divisible by both moduli. The bounds in (13) are not inferred merely from rational modularity or a nondegenerate characteristic-zero pairing.

## The nonvacuum bound from ordinary OPE

One of the two bounds can be proved from explicit integral multiplication data. Suppose an ordinary graded OPE lattice \(\Lambda\) contains \(\omega\), has primitive vacuum, and contains the pair tensor \(C\) integrally. Its modes preserve \(\Lambda\); creation consequently supplies the integral divided translation \(T^{(2)}=L_{-1}^2/2\). Write \(K_d^{\mathrm{ord}}\) for the products defined with ordinary modes.

The state

\[
U=K_2^{\mathrm{ord}}-\frac r{3n}\omega
\tag{14}
\]

is an actual primary of weight two. Set

\[
b_U=L_{-2}U-\frac35T^{(2)}U,\qquad
\alpha=\frac{7r}{2n(60n+11)},\qquad
\beta=\frac{21}{2(30n+11)}.
\tag{15}
\]

An explicit weight-four primary is

\[
P_C=
K_4^{\mathrm{ord}}
-\frac3{10}T^{(2)}K_2^{\mathrm{ord}}
-\alpha q_{\mathrm{ord}}-\beta b_U,
\qquad
q_{\mathrm{ord}}=L_{-2}^2\mathbf1-\frac35L_{-4}\mathbf1.
\tag{16}
\]

To check primarity, the first subtraction cancels the \(L_1\) image. Its \(L_2\) image leaves \(21K_2/5\); the \(q\) and \(b_U\) subtractions cancel the vacuum and primary parts of this remaining image. The higher positive images vanish by (6)–(7).

At two, (14) gives \(U\in n^{-1}\Lambda\), and (16) gives \(2nP_C\in\Lambda\). At three, \(U\in(3n)^{-1}\Lambda\) and \(nP_C\in\Lambda\): the factor three in \(\beta\) cancels the possible extra third in \(U\). No division of an ordinary translation by two has been assumed; \(T^{(2)}\) is already integral by creation.

Both \(U\) and \(P_C\) are genuine ordinary primaries, hence fixed by the ordinary-to-bracket coordinate isomorphism. Write

\[
F_U=(Dj)R_U(j),\qquad F_{P_C}=E_4S_C(j).
\tag{17}
\]

Integral traces and the unit leading coefficients of \(Dj,E_4,j\) give the coefficientwise bounds

\[
\begin{array}{c|cc}
&R_U&S_C\\ \hline
v_2&\ge-v_2(n)&\ge-1-v_2(n)\\
v_3&\ge-1-v_3(n)&\ge-v_3(n).
\end{array}
\tag{18}
\]

The translation term in (16) has zero trace, and the primary descendant has the CM factor \(864\). Therefore

\[
H_C=\frac{21\cdot864}{2(30n+11)}R_U(1728)+S_C(1728).
\tag{19}
\]

Equations (18)–(19) prove

\[
\boxed{
v_2(H_C)\ge-1-v_2(n),\qquad
v_3(H_C)\ge-v_3(n).
}
\tag{20}
\]

These meet the \(H_C\) requirements in (13). Under these actual OPE hypotheses, only the selected bound on the coupled pair trace \(D_C\) remains.

The conductor matters. If merely \(p^sC\) is integral, linearity worsens (20) by \(s\). The dyadic requirement in (13) still allows \(s=1\). For example, symmetrizing one integral primary pair by \(\tfrac12(u\otimes v+v\otimes u)\) has at most this conductor and retains contraction \(\langle u,v\rangle\). No corresponding spare third is supplied by (20). Rational coevaluation tensors with larger conductors need output bounds beyond this lemma.

This distinction also prevents overstating novelty at three. A unit pairing in integral grade four already lies within the earlier [holomorphic Casimir unit-pair criterion](primary-sewing-relation.md#the-holomorphic-casimir-transports-the-pairing). The new result here is the exact two-zero-mode/nonvacuum-return relation, its explicit projection, and its weaker selected output conditions for rational tensors. It does not establish a universal unit contraction or a perfect primary lattice.

## Finite two-point trace map

The remaining quantity is not an unspecified all-genus integrality assertion. Define the completed actual pair trace

\[
\mathcal M_C
=F_{K_8}-T_C+\frac{E_2}{12}F_{K_6}.
\tag{21}
\]

Equation (3) expresses it as

\[
\mathcal M_C
=\frac{E_4}{720}F_{K_4}
-\frac{E_6}{30240}F_{K_2}
+\frac{E_8}{1209600}rP(j).
\tag{22}
\]

Thus \(\mathcal M_C\) is modular of weight eight, and

\[
\mathcal D_C(j)=\frac{\mathcal M_C}{E_4^2}
\tag{23}
\]

is a polynomial of degree at most \(n\). The elliptic zero of \(E_4^2\) has the order required for every weight-eight modular form, so the quotient has no interior pole. At the selected CM point,

\[
D_C=\mathcal D_C(1728).
\tag{24}
\]

Consequently, actual OPE traces and the two-zero-mode traces on grades \(0,\ldots,n\) determine this output. Similarly, the polynomial defining \(H_C\) has degree at most \(n-1\), since its state has zero vacuum Virasoro projection. This supplies finite VOA-dependent maps on the primary-pair tensor, rather than a freely chosen scalar modular correction.

The subtraction in (21) is essential. The ordinary two-zero-mode trace alone is not asserted to be a modular form of weight eight. Its completed value retains the \(K_6\) term away from the CM point.

## Exact bracket conductor

The output bound on \(D_C\) does not follow from ordinary zero-mode integrality. The finite coordinate change already displays substantial denominators. The actual vacuum contraction of the primary pair on the cylinder is

\[
r(2\sinh(z/2))^{-8}
=r\left(
z^{-8}-\frac{z^{-6}}3+\frac{7z^{-4}}{120}
-\frac{z^{-2}}{140}+\frac{2497}{3628800}
+O(z^2)\right).
\tag{25}
\]

Therefore the ordinary vacuum components of the bracket returns are

\[
\begin{array}{c|cccc}
&K_2&K_4&K_6&K_8\\ \hline
\text{vacuum coefficient}
&-r/3&7r/120&-r/140&2497r/3628800.
\end{array}
\tag{26}
\]

For unit \(r\), \(K_4\) has unavoidable vacuum denominator \(2^3\) at two and \(3\) at three; \(K_8\) has denominator \(2^8\) and \(3^4\). A primitive ordinary vacuum cannot absorb these coefficients in a graded integral state lattice.

The full finite coordinate expansion makes a weaker output bound automatic for integral \(C\). The coefficients of \(u[-1]v\), in ordinary modes \(u_m v\) for \(m=-1,\ldots,7\), are

\[
1,\ \frac72,\ \frac{53}{12},\ \frac{55}{24},\
\frac{251}{720},\ -\frac3{160},\ \frac{271}{60480},\
-\frac{191}{120960},\ \frac{2497}{3628800}.
\tag{27}
\]

They have denominator valuations at most eight and four at the two primes. The ordinary coefficients in \(F_{K_6}/12\) have bounds four and two, respectively. Since \(T_C\) has integral Fourier coefficients, (21), followed by division by the unit-leading series \(E_4^2\) and \(j\), gives coefficientwise

\[
v_2(\mathcal D_C)\ge-8,\qquad
v_3(\mathcal D_C)\ge-4.
\tag{28}
\]

This is weaker than the selected bound in (13) on the nontrivial branches. At \(j=1728\), the nonconstant terms of a polynomial satisfying (28) already have valuations at least \(-2\) and \(-1\). The remaining improvement is therefore a finite arithmetic constraint on the constant coefficient of this actual completed pair trace, not on an arbitrary modular correction.

These are state-level conductor costs. They neither prove nor disprove a better bound for the coupled CM difference \(F_{K_8}-T_C\). Such a bound would require an actual cancellation between the multiplication return and the two-zero-mode trace. It cannot be obtained by separately declaring the bracket return integral, or by identifying the ordinary and bracket lattices.

Equation (11) reaches the selected constant through genuine multiplication. Equation (20) controls its nonvacuum weight-four return under explicit ordinary OPE hypotheses. The unresolved finite input is the remaining improvement in (13) for \(D_C\), with the contraction and any conductor of the actual tensor retained.
