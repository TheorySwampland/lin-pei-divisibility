# Charged dihedral character

Author derivation, 2026-10-27. The [entry](../ENTRY.md) was read in full. The genuine [magnetic reflection](charged-reflection-lift.md) gives exact new reflection and order-four orbifold character identities. Their complete vacuum-character content reduces to ordinary solvable permutation orbifolds, through a literal equality of fixed VOAs. In particular, the order-four projection imposes an apparent congruence modulo four which is already automatic for every formal seed admitted by [the universal permutation obstruction](universal-orbifold.md).

This is a universal calculation for the full specified complex VOA class. It uses neither unitarity, a perfect integral pairing, nor an unproved fixed-point finiteness assertion. It does not identify the positive OPE insertion in [the complete state return](charged-average-state-return.md) with a vacuum character.

## Normalization

Let \(V\) satisfy the target hypotheses, let \(c(V)=24n\), and choose an odd prime

\[
m>\max(2n,3),\qquad h=nm,\qquad \ell=\frac{m-1}{2}.
\tag{1}
\]

Write

\[
f(\tau)=\operatorname{Tr}_Vq^{L_0-n}
=\sum_{e\geq-n}c(e)q^e,\qquad d=c(0)=\dim V_n.
\tag{2}
\]

Let \(W=V^{\otimes m}\), let \(g\) be its physical \(m\)-cycle, and let \(r_0\) be a physical reflection with \(r_0gr_0=g^{-1}\). Retain

\[
U=W^{\langle g\rangle},\qquad
A=\bigoplus_{a\in\mathbb Z/m}M_a,
\qquad M_a=U_{a,0}.
\tag{3}
\]

The grading automorphism \(\gamma\) acts on \(M_a\) by \(\zeta_m^a\). The actual lift \(R\) obeys

\[
R^2=1,\qquad R\gamma R=\gamma^{-1},
\qquad R|_U=r_0.
\tag{4}
\]

Every character of \(U,A,W\), or their modules below uses the shift \(h=c(A)/24\). Define

\[
\begin{aligned}
u(\tau)&=\frac{f(\tau)^m+(m-1)f(m\tau)}m,\\
e(\tau)&=\frac{f(\tau)^m-f(m\tau)}m,\\
v_b(\tau)&=\frac1m\sum_{j=0}^{m-1}
\zeta_m^{-bj}f\left(\frac{\tau+j}{m}\right)
=\sum_{k\equiv b\ (m)}c(k)q^{k/m}.
\end{aligned}
\tag{5}
\]

Then \(\operatorname{ch}U=u\), \(\operatorname{ch}U_{0,b}=e\) for \(b\ne0\), and \(\operatorname{ch}U_{a,b}=v_{ab}\) for \(a\ne0\). In particular,

\[
\begin{aligned}
F:=\operatorname{ch}A&=u+(m-1)v_0,\\
F_{\mathrm{phys}}:=\operatorname{ch}W=f^m&=u+(m-1)e,\\
F-F_{\mathrm{phys}}&=(m-1)(v_0-e)\in2\mathbb Z((q)).
\end{aligned}
\tag{6}
\]

Since \(m>n\), the first term of \(v_0\) is \(d q^0\); this is the magnetic lowest conformal weight \(h\). The fractional exponent in (5) always includes the original vacuum shift. It has not been replaced by the unshifted seed grade.

The literature input is as follows. [Carnahan–Miyamoto, arXiv:1603.05645v2, Corollaries 5.25–5.26](https://arxiv.org/html/1603.05645v2#S5.SS5) supplies regularity for the solvable fixed algebras and twisted-module semisimplicity. [Van Ekeren–Möller–Scheithauer, arXiv:1507.08142v3, Proposition 5.5 and Theorems 5.13, 5.16](https://arxiv.org/html/1507.08142v3#S5) supplies the normalized cyclic twisted-character covariance, the type, and the positive-weight type-zero extension. Proposition 5.5 gives the \(S\)-scalar \(\lambda_{0,j}=1\) without a unitarity premise. [Evans–Gannon, arXiv:1804.11145v1, Theorem 4(a) and Corollary 2](https://arxiv.org/html/1804.11145v1#S3.SS2) gives the untwisted double for the solvable physical permutation fixed algebra and the subgroup/cocycle description of its holomorphic extensions. Only these stated VOA scopes are used.

## Reflection character

Because \(m\) is odd, \(R\) exchanges every pair \(M_a,M_{-a}\) with \(a\ne0\). Therefore only \(U\) contributes to its trace. On \(U\), average the physical \(m\)-cycle:

\[
\begin{aligned}
b(\tau)
&:=\operatorname{Tr}_A Rq^{L_0-h}
=\operatorname{Tr}_U r_0q^{L_0-h}\\
&=\frac1m\sum_{j=0}^{m-1}
\operatorname{Tr}_W(r_0g^j)q^{L_0-h}\\
&=\boxed{f(\tau)f(2\tau)^\ell}.
\end{aligned}
\tag{7}
\]

Every \(r_0g^j\) has physical cycle type \(1^1 2^\ell\), which proves the last equality. The same trace is obtained for every lifted reflection \(\gamma^jR\).

The scalar-one \(S\)-transformation gives the **actual** unique \(R\)-twisted character

\[
s(\tau):=\operatorname{ch}A(R)
=b(-1/\tau)
=\boxed{f(\tau)f(\tau/2)^\ell}.
\tag{8}
\]

Its leading coefficient is one, its leading exponent is \(-n(m+3)/4\), and hence

\[
\boxed{\rho_R=h-\frac{n(m+3)}4
=\frac{3n(m-1)}4>0.}
\tag{9}
\]

Its cyclic type is

\[
t_R=4\rho_R\pmod2=0.
\tag{10}
\]

Thus the canonical type-zero normalization has

\[
\operatorname{Tr}_{A(R)}R q^{L_0-h}=s(\tau+1)
=f(\tau)f((\tau+1)/2)^\ell.
\tag{11}
\]

The integral shift \(h\) is essential to (11). For example, the leading phase is \(e^{2\pi i(\rho_R-h)}=(-1)^{n\ell}\), rather than an independently chosen plus sign. The four \(A^R\)-module characters are

\[
\frac{F+b}{2},\quad \frac{F-b}{2},\quad
\frac{s+s(\tau+1)}2,\quad
\frac{s-s(\tau+1)}2.
\tag{12}
\]

The untwisted negative eigenspace has no weight-zero vector; both twisted eigenspaces have positive lowest weight by (9). The cyclic holomorphic extension therefore exists under the cited theorem, and

\[
\boxed{\operatorname{ch}\operatorname{Orb}_R(A)
=\frac12\bigl(F+b+s+s(\tau+1)\bigr).}
\tag{13}
\]

This already has an ordinary physical interpretation. In \(D_m=\langle g,r_0\rangle\), of order \(2m\), commuting pairs either lie entirely in \(\langle g\rangle\), or are one of \((1,r),(r,1),(r,r)\) for a reflection \(r\). The first group of terms sums to \(mF\); each of the three other kinds occurs \(m\) times. Consequently

\[
\boxed{\operatorname{ch}\operatorname{Orb}_R(A)
=\operatorname{ch}\operatorname{Orb}_{D_m}(W).}
\tag{14}
\]

Here the right side is the holomorphic extension with trivial discrete torsion, not the fixed subalgebra alone. Equation (14) is a character identity between actual constructions; no VOA isomorphism is inferred solely from it.

## Common fixed algebra

There is a stronger structural statement. Put \(\widehat D_m=\langle\gamma,R\rangle\). Then, as actual subalgebras of the common \(U\),

\[
\boxed{A^{\widehat D_m}
=(A^{\langle\gamma\rangle})^R
=U^{r_0}
=W^{D_m}.}
\tag{15}
\]

Thus the complete resolved character system is a system of modules of **the same VOA**. It does not create a new set of genus-one module characters beyond the physical dihedral permutation system.

The relabeling is explicit. For a nonzero index \(a\) modulo sign, let \(\lambda_a\) be the two-dimensional dihedral representation with cyclic eigenvalues \(\zeta_m^{\pm a}\). The physical untwisted \(\lambda_a\)-multiplicity space has character \(e\), while the physical rotation-flux module with trivial centralizer character has character \(v_0\). In the magnetic description these two characters exchange roles. For nonzero flux and charge, the magnetic cyclic constituent is the old \(U_{b,a}\), so its character is \(v_{ab}\). The two one-dimensional untwisted characters remain \((u\pm b)/2\), and the reflection-flux characters remain \((s\pm s(\tau+1))/2\).

For completeness, the magnetic dihedral anomaly is trivial, not an omitted qualification. Its restriction to \(\langle\gamma\rangle\) is zero because the electric and magnetic cyclic extensions are complementary type-zero extensions. Its restriction to \(\langle R\rangle\) is zero by (10). Restriction followed by transfer multiplies a group-cohomology class by the subgroup index. Hence its class \(\omega\) satisfies \(2\omega=m\omega=0\), and is zero because \(m\) is odd. All nonidentity twisted modules have positive lowest weight: this is (9) for reflections, while a nonzero magnetic rotation-twisted module restricts to \(\bigoplus_aU_{a,b}\) with \(b\ne0\), whose summands already have positive lowest weight in the physical cyclic construction.

The full magnetic dihedral holomorphic orbifold accordingly has the dual character identity

\[
\boxed{\operatorname{ch}\operatorname{Orb}_{\widehat D_m}(A)
=\frac12\bigl(f^m+b+s+s(\tau+1)\bigr)
=\operatorname{ch}\operatorname{Orb}_{r_0}(W).}
\tag{16}
\]

Indeed the sum over magnetic rotational commuting pairs is \(m f^m\), by cyclic orbifold inversion, and the reflection terms are the same three functions as above. Neither (14) nor (16) introduces a condition on \(d\).

## Order-four action

On \(\mathcal T=A\otimes A\), with central-charge shift \(2h\), let \(\tau\) exchange the factors and put

\[
Q=(R\otimes1)\tau,\qquad
Q^2=R\otimes R,\qquad Q^4=1.
\tag{17}
\]

The standard tensor trace gives

\[
\begin{aligned}
\operatorname{Tr}_{\mathcal T}Qq^{L_0-2h}
&=b(2\tau)=f(2\tau)f(4\tau)^\ell,\\
\operatorname{Tr}_{\mathcal T}Q^2q^{L_0-2h}
&=b(\tau)^2.
\end{aligned}
\tag{18}
\]

The first identity follows by tracing \((R\otimes1)\tau\) on equal-energy basis factors; it is independent of a bilinear-form normalization. Applying the normalized \(S\)-transformation yields

\[
\begin{aligned}
\operatorname{ch}\mathcal T(Q)
&=f(\tau/2)f(\tau/4)^\ell,\\
\operatorname{ch}\mathcal T(Q^2)&=s(\tau)^2,\\
\rho_Q=\rho_{Q^3}
&=2h-\frac{n(m+3)}8
=\boxed{\frac{3n(5m-1)}8},\\
\rho_{Q^2}&=2\rho_R=\frac{3n(m-1)}2.
\end{aligned}
\tag{19}
\]

All three weights are positive. The order-four type is

\[
t_Q=16\rho_Q\pmod4
=6n(5m-1)\pmod4=0.
\tag{20}
\]

The original interchange \(J=(R\otimes R)\tau\) is simpler: \(J=(R\otimes1)\tau(R\otimes1)\), so it is conjugate to the ordinary swap. Its twisted character is \(F(\tau/2)\), with lowest weight \(3h/2\). An order-four lift of \(J\) has not been asserted; \(Q\) is a distinct actual automorphism.

Compare \(Q\) with the physical permutation \(q_0=(r_0\otimes1)\tau\) on \(W\otimes W\). The physical cycle type is \(2^1 4^\ell\). Its two nontrivial untwisted twining functions are exactly (18), and it also has type zero. The nonzero pairs \((a,b)\in(\mathbb Z/4)^2\) form two modular orbits, distinguished by \(\gcd(a,b,4)=1\) or \(2\), with representatives \((0,1)\) and \((0,2)\). Scalar-one type-zero covariance therefore proves that **all fifteen nontrivial twisted-twining functions agree**, including their phases. Only the untwined pair differs, by \(F^2-f^{2m}\). Hence

\[
\boxed{\operatorname{ch}\operatorname{Orb}_Q(\mathcal T)
-\operatorname{ch}\operatorname{Orb}_{q_0}(W\otimes W)
=\frac{F^2-f^{2m}}4.}
\tag{21}
\]

The apparent coefficientwise congruence \(F^2\equiv f^{2m}\pmod4\) is automatic. Equation (6) makes \(F-f^m\) even, so \(F+f^m\) is also even. No congruence on \(d\) was used.

One can also see positivity and integrality of the four untwisted projections directly. Put \(F_\pm=(F\pm b)/2\), and let \(\operatorname{Sym}^2(X)=(X(\tau)^2+X(2\tau))/2\), \(\operatorname{Alt}^2(X)=(X(\tau)^2-X(2\tau))/2\) for an integral graded vector-space character \(X\). In the order \(1,i,-1,-i\), the \(Q\)-eigenspace characters are

\[
\operatorname{Sym}^2(F_+)+\operatorname{Alt}^2(F_-),
\quad F_+F_-,\quad
\operatorname{Alt}^2(F_+)+\operatorname{Sym}^2(F_-),
\quad F_+F_-.
\tag{22}
\]

The symmetric and exterior squares use the ordinary bosonic vector spaces; no fermionization is being introduced. The twisted projections coincide with the physical \(q_0\) projections just proved.

## Wreath fixed algebra

The whole two-factor symmetry has the same structural reduction. Let

\[
\Gamma=(\widehat D_m\times\widehat D_m)\rtimes\langle\tau\rangle,
\qquad
K=(D_m\times D_m)\rtimes\langle\tau\rangle\leq S_{2m}.
\tag{23}
\]

Both groups are solvable. Factoring out the two independent magnetic gradings gives the literal common fixed algebra

\[
\boxed{\mathcal T^\Gamma
=(U\otimes U)^{\langle r_0\otimes1,1\otimes r_0,\tau\rangle}
=(W\otimes W)^K.}
\tag{24}
\]

The right side has the untwisted permutation-double category supplied by the cited theorem. Every resolved \(\Gamma\)-sector is a module of this same fixed VOA. Every actual holomorphic orbifold extension of a subgroup fixed algebra in this diagram is also a holomorphic local extension of (24); the subgroup/cocycle classification therefore places its vacuum character among the physical \(K\)-permutation extension characters. No assertion about an arbitrary nonsolvable fixed point, and no assumed vanishing of a full wreath anomaly, is needed for this conclusion.

This identifies why adding the new honest automorphisms does not escape the existing formal obstruction. The formal seeds \(f=j^n+1\) already satisfy all centralizer-resolved positivity, integrality, positive-energy and extension-character tests of that physical permutation system. Equations (7)–(22) are valid formal identities for those seeds as well. They still violate \(12\mid n\operatorname{CT}f\) whenever \(12\nmid n\). This remains a statement about insufficient character constraints, not a counterexample VOA.

## Selected trace

The critical magnetic space makes the limitation concrete. Write \(H=(M_1)_h\), with \(\dim H=d\), and identify \((M_{-1})_h\) with \(H\) using \(R\). On \(\mathcal M_N=(M_1)_h\otimes(M_{-1})_h\), \(N=2h\), the selected \(J\) is the ordinary factor flip. Thus its eigenspace dimensions are \(d(d+1)/2\) and \(d(d-1)/2\), and its trace is \(d\), for every integer \(d\).

The order-four operator cycles the four distinct critical charge spaces

\[
(+,-)\longrightarrow(+,+)\longrightarrow(-,+)
\longrightarrow(-,-)\longrightarrow(+,-).
\tag{25}
\]

Each has dimension \(d^2\), and \(Q^4=1\) makes their sum a regular \(C_4\)-representation tensored with a \(d^2\)-dimensional space. Every fourth root occurs with multiplicity \(d^2\). This supplies no parity restriction on \(d\).

The actual complete selected return has strictly more input. With the original dual top bases \(x_I,y^I\), put

\[
\begin{aligned}
Z_J&=\sum_{I,a=0}^{2N-1}\binom{2N-1}{a}(Jx_I)_a y^I,\\
Z_Q&=\sum_{I,a=0}^{2N-1}\binom{2N-1}{a}(Qx_I)_a y^I.
\end{aligned}
\tag{26}
\]

These are respectively \(Z_0,Z_2\) of [the complete state return](charged-average-state-return.md). For \(r=1\otimes R\), that note proves

\[
\boxed{\frac{E_0}{m}
=\operatorname{Tr}_{B_N}\bigl(r\,o(Z_J)\bigr)
-\operatorname{Tr}_{\mathcal M_N}\bigl(r\,o(Z_Q)\bigr),
\qquad B=U\otimes U.}
\tag{27}
\]

In particular, \(Z_Q\) is an actual \(Q\)-transformed top Casimir with charge \((0,2)\), not a vacuum insertion or a neutral module endomorphism. Its zero mode changes the second charge before \(r\) returns it. All terms of \(Z_Q\) have positive weight; \(Z_J\) has vacuum component \(d\mathbf1\) plus positive-weight components. Formula (27) retains their actual coevaluation normalization and conductor.

Projection integrality concerns dimensions of eigenspaces of finite-order automorphisms. It does not make a trace containing \(o(Z_J)\) or \(o(Z_Q)\) an integer, nor does it replace those operators by their vacuum components. Modular covariance for one-point functions transports the inserted state; it does not identify such a function with the vacuum characters computed above. The common fixed algebra (24) is therefore a precise boundary for the **vacuum-character** mechanism, while (26)–(27) give the genuine remaining insertion target. A further relation must use this OPE data or its sewing, rather than anomaly type, twisted lowest weight, or dimension projection alone.

The universal Lin–Pei proposition remains unresolved by this route. The new result is the exact common fixed algebra and character comparison, together with a normalization-preserving explanation of why the honest order-four symmetry supplies no extra divisor by itself.
