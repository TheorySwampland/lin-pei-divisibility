# Graded commutant residue and the finite-mode obstruction

## Result

The actual case-IIb coefficient is not controlled by making its simple-current grading into an invertible operator on the critical weight space. The full critical higher-Zhu quotient explains the obstruction: it is a matrix algebra whose homogeneous pieces are rectangular Hom spaces between the actual quantum eigenspaces. Even strong grading and the invariant bilinear form do not force these eigenspaces to have equal or divisible dimensions.

The specific lattice OPE gives a sharper obstruction. Its charge-raising zero modes are nilpotent on every finite weight space, and the identity pole is absent from their degree-preserving commutator. They annihilate the exact zero-charge commutant block that contributes to the coefficient in question. The companion [mode-relation note](graded-extension-mode-relation.md) retains the nonzero-mode returns and all lower-grade contributions.

These are limitations of concrete proposed operations, not a no-go theorem for all VOA OPE arguments. No full Lin–Pei theorem or eligible counterexample is obtained. The actual outer grading and its mixed elliptic phase remain essential data.

## Actual coefficient and grading

Use the accepted [case-IIb construction](inner-neighbor-realization.md). Thus \(W\) is strongly rational and holomorphic of central charge \(24n\); \(L\) is its full integral-charge lattice; \(\delta=h/p\in L^*\setminus L\) has \(q(\delta)=R\in\mathbb Z_{>0}\); and \(J=\langle\delta+L\rangle\) is isotropic of order \(p=2\) or \(3\). The actual eligible endpoint is

\[
X=\bigoplus_{i\bmod p}\mathcal X_i,\qquad
\mathcal X_i=
\bigoplus_{a\in J^\perp}C_a\otimes V_{a+i\delta+L}.
\tag{1}
\]

Its inverse quantum symmetry \(\gamma\) acts on \(\mathcal X_i\) by \(\zeta_p^i\). Define the actual critical eigenspaces

\[
E_i=(\mathcal X_i)_n,\qquad t=\dim E_1.
\]

The preceding batch proves

\[
p=3:\quad \dim W_n\equiv t\pmod3,\qquad
p=2:\quad \dim W_n\equiv t\pmod4.
\tag{2}
\]

Accordingly the targets are \(3\mid nt\) and \(4\mid nt\). On the conformal pair \(C_J\otimes V_{L_J}\), with \(C_J=\bigoplus_{j\in J}C_j\) and \(L_J=L+\mathbb Z\delta\), the actual restriction is

\[
\gamma=\sigma_C^{-1}\otimes\sigma_L.
\tag{3}
\]

The \(\delta\)-refined twining trace retains the mixed elliptic law

\[
\Phi_b(\tau,z+\tau)
=\zeta_p^{-b}q^{-R}y^{-2R}\Phi_b(\tau,z).
\tag{4}
\]

Nothing below replaces (4) by an untwined scalar law or assumes that either grading in (3) separately extends to all of \(X\).

## What the critical higher-Zhu algebra supplies

Dong–Li–Mason, [arXiv:q-alg/9612010v2, Proposition 3.4 and Theorem 4.10](https://arxiv.org/html/q-alg/9612010), show that \(X_n\) is a simple module for the finite-dimensional semisimple algebra \(A_n(X)\). The zero-mode action therefore has image

\[
A_n(X)\longrightarrow\operatorname{End}_{\mathbb C}(X_n)
\quad\text{equal to }\operatorname{End}_{\mathbb C}(X_n).
\tag{5}
\]

This is the finite-dimensional simple-module form of the density theorem. The construction is natural under the actual automorphism \(\gamma\). Averaging a preimage in (5) over its cyclic action gives

\[
\operatorname{im}A_n(X)^{(a)}
=\bigoplus_{i\bmod p}\operatorname{Hom}(E_i,E_{i+a}),
\tag{6}
\]

where the superscript records the \(\zeta_p^a\) eigenvalue of the induced algebra automorphism. In degree zero, the image of the fixed VOA \(X^\gamma=W^g\) is exactly

\[
\bigoplus_i\operatorname{End}(E_i).
\tag{7}
\]

Thus actual OPE zero modes do generate every required rectangular map after passage to the critical quotient. This does not produce a distinguished invertible grading shift.

A homogeneous element \(S\) of degree one can be invertible on \(X_n\) only if

\[
S:E_i\longrightarrow E_{i+1}
\]

is an isomorphism for every \(i\). Equivalently, all \(\dim E_i\) must already be equal. Conversely, if the dimensions agree, choosing isomorphisms gives such a matrix in the quotient. Therefore existence of an invertible homogeneous critical operator is equivalent to an additional dimension statement, not a consequence of (5)–(7) or simple-current fusion.

Even such equality would not generally finish the target. It would give \(\dim X_n=pt\). Divisibility of the total dimension by twelve then yields only \(4\mid t\) for \(p=3\), and \(2\mid t\) for \(p=2\). It does not supply \(3\mid t\), or \(4\mid t\) in the odd-\(n\) involution case. A grading shift alone therefore also loses one factor of the same prime.

Even strong grading does not repair this inference. If every \(E_i\ne0\), the Hom spaces in (6) multiply onto all subsequent Hom spaces: rank-one maps factor through a nonzero intermediate eigenspace. Hence the matrix algebra is strongly graded even when the dimensions are unequal. Its rectangular blocks implement Morita equivalence; they need not contain invertible matrices. Categorical invertibility of a simple current likewise concerns fusion, rather than the dimension-preserving functor which takes a module to one fixed conformal grade.

### Bilinear form and arithmetic limitation

The actual invariant symmetric bilinear form pairs \(E_i\) with \(E_{-i}\). For \(p=3\) this supplies \(\dim E_1=\dim E_2\), already used in (2). For \(p=2\) it supplies a nondegenerate symmetric form on each critical eigenspace. Neither assertion forces the requested divisor.

This can be stated sharply at the level of the structural package just used. Take a finite-dimensional graded vector space with dimensions

\[
p=3:\quad(\dim E_0,\dim E_1,\dim E_2)=(22,1,1),
\]

or

\[
p=2:\quad(\dim E_0,\dim E_1)=(22,2).
\]

Its endomorphism algebra has the full grading (6), is semisimple and strongly graded, and admits the required symmetric pairing and transpose anti-involution. The graded vector space has total dimension \(24\). A central conformal operator can act as the integer \(n\) on the block. Nevertheless, when \(n\) is prime to the relevant modulus, \(3\nmid n\dim E_1\) in the first model and \(4\nmid n\dim E_1\) in the second.

These are finite-dimensional algebra models only. They are not VOAs, modular character candidates, or claims that all the remaining VOA identities can be realized. They show exactly that graded semisimplicity, the bilinear pairing, and divisibility of the total dimension do not by themselves imply the target. The missing information must survive passage from the full VOA and its cross-grade products to this otherwise unrestricted critical matrix quotient.

## The residue projector is not extension-linear

The actual commutant extension also identifies precisely why a simple-current evaluation cannot be used as a trace on a selected orbit component. For an irreducible induced \(C_J\)-module, its restriction to \(C\) is

\[
M_{\bar a}\downarrow_C=\bigoplus_{j\in J}C_{a+j}.
\]

The projections onto the separate summands are \(C\)-module maps, but they are not \(C_J\)-module maps. Multiplication by a nonzero extension field in \(C_\delta\) uses the actual simple-current intertwiner and changes the summand from \(C_{a+j}\) to \(C_{a+j+\delta}\). Thus a projector selecting one summand does not commute with the extension action.

The same failure is visible directly on the actual endpoint \(X\). Let \(P_1\) project to the full quantum sector \(\mathcal X_1\). Choose a nonzero \(v\in C_{-\delta+L}\otimes\mathbf1\), which lies in quantum degree one. Then

\[
P_1Y(v,z)\mathbf1=Y(v,z)\mathbf1\ne0,
\qquad
Y(v,z)P_1\mathbf1=0.
\tag{7a}
\]

Here the nonzero series follows from the VOA vacuum axiom. Hence \(P_1\) is not linear over the actual commutant extension. The grading automorphism itself intertwines an extension action with its conjugate action, rather than being an endomorphism of a fixed extension module.

Consequently an extension-linear isomorphism or categorical evaluation on an induced orbit does not automatically restrict to the coefficient selected by \(P_1\). The required operation must retain this equivariant distinction. Formula (4) is its genus-one manifestation: the quantum grade changes under lattice translation, and an additional root of unity remains.

This obstruction concerns an existing, eligible simple-current extension and its actual state-field map. It does not rely on an unrealized algebra object. Restricting to a single conformal grade can make individual extension modes vanish, but does not convert the full projector in (7a) into an extension-module morphism.

## The zero-charge block missed by lattice zero modes

In the nontrivial sector \(\mathcal X_i\), the summand with \(a=-i\delta+L\) contains the actual subspace

\[
K_{i,n}=(C_{-i\delta+L})_n\otimes\mathbf1_{V_{L_J}}
\subset E_i.
\tag{8}
\]

Here \(\mathbf1_{V_{L_J}}\) is the genuine lattice vacuum. For any homogeneous positive-weight \(v\in V_{L_J}\),

\[
o(v)\mathbf1=v_{\mathrm{wt}(v)-1}\mathbf1=0.
\tag{9}
\]

Consequently every positive-weight lattice zero mode, and every product of such zero modes, vanishes on (8). The lattice zero-mode algebra sees this subspace only as copies of its vacuum representation. Its multiplicity is an actual commutant coefficient, and is not fixed by the lattice zero-mode relations.

The assertion is about degree-preserving lattice modes. Nonzero modes can leave (8), and a later mode can return. Those returns are not discarded: they are precisely why the companion note keeps the full mode identities and lower-grade terms. Their inclusion does not make (9) false or create an invertible lattice zero mode.

## Charge translation is nilpotent

For \(e=e^\delta\in V_{L_J}\), the zero mode \(E=o(e)\) preserves total conformal weight and shifts inherited Heisenberg momentum by \(\delta\). On the finite-dimensional space \(X_n\) only finitely many momenta occur. Therefore \(E\) is nilpotent.

The accepted nonnegative commutant weights sharpen this to an explicit bound. If \(E^m\) acts nontrivially between momentum spaces \(\lambda\) and \(\lambda+m\delta\) in \(X_n\), then

\[
q(\lambda)\le n,\qquad q(\lambda+m\delta)\le n.
\]

The triangle inequality for the positive-definite lattice norm gives

\[
m^2R\le4n.
\tag{10}
\]

Thus \(E^m=0\) whenever \(m>2\sqrt{n/R}\), and \(E=0\) whenever \(R>4n\). The same endpoint bound applies to any degree-preserving mixed field mode carrying lattice charge \(\delta\).

This obstruction also respects the actual automorphism. Replacing \(\delta\) by \(\delta+\ell\), \(\ell\in L\), leaves \(\exp(2\pi i\delta_0)\), \(J\), \(X\), and its quantum sector labeling unchanged. The norm of such a representative can be arbitrarily large. Therefore the desired arithmetic cannot depend on treating the zero mode of a chosen exponential representative as an invertible shift. A special choice of short representative, if available, still has to satisfy the exact nilpotence relation.

## The OPE identity pole does not yield a zero-mode unit

The companion [mode calculation](graded-extension-mode-relation.md) proves, for \(e=e^\delta\), \(f=e^{-\delta}\), both of weight \(R>0\),

\[
[o(e),o(f)]
=\sum_{j=0}^{R-1}\binom{R-1}{j}o(e_jf).
\tag{11}
\]

The identity pole of their OPE is \(e_{2R-1}f\), so it is absent from (11). Its binomial coefficient vanishes. The same observation applies to any paired commutant fields of the same positive integral weight \(d\): a nonzero fusion-to-vacuum coefficient occurs at the identity pole \(2d-1\), beyond the zero-mode commutator range \(0\le j\le d-1\).

Thus a nonzero categorical evaluation or a nonzero vacuum OPE coefficient cannot be replaced by a Weyl relation on the critical space. The actual degree-preserving commutator contains the other OPE states, while products using nonzero modes contain additional grade-changing returns. The companion note states those relations rather than dropping them.

### Complete return relation

The scalar pole can be reached by modes that leave the conformal grade, but the resulting exact relation includes the other OPE terms. Let \(u,v\) have the same positive integral weight \(d\) and opposite quantum degrees \(1,-1\). For \(r>0\), put

\[
A_r=u_{d+r-1},\qquad B_r=v_{d-r-1},
\]

so \(A_r\) lowers conformal weight by \(r\) and \(B_r\) raises it. The actual mode commutator is

\[
Q_r=[A_r,B_r]
=\sum_{j=0}^{2d-1}
\binom{d+r-1}{j}o(u_jv).
\tag{12}
\]

Writing \(E_i(m)=(\mathcal X_i)_m\), define

\[
a_{r,i}(m)=\operatorname{Tr}_{E_i(m)}(B_rA_r),
\qquad
q_{r,i}(m)=\operatorname{Tr}_{E_i(m)}Q_r.
\]

Cyclicity between the two finite spaces, followed by the lower-weight cutoff, gives the exact finite recurrence

\[
\boxed{
a_{r,i}(n)=
\sum_{s=1}^{\lfloor n/r\rfloor}
q_{r,i+s}(n-sr).
}
\tag{13}
\]

If \(u_{2d-1}v=\varepsilon\mathbf1\), its contribution to the right side is

\[
\varepsilon\binom{d+r-1}{2d-1}
\sum_{s=1}^{\lfloor n/r\rfloor}
\dim E_{i+s}(n-sr).
\]

All the nonvacuum \(o(u_jv)\) terms from (12) remain as well. The identity coefficient first becomes nonzero for \(r\ge d\); these modes necessarily compare different conformal grades. Reversing their order puts the critical identity term next to a trace through a higher grade rather than producing a closed scalar relation on \(E_i(n)\). Equations (12)–(13) are an actual OPE relation, but do not by themselves eliminate the unknown sector traces or give the desired divisor of \(nt\).

The companion note also computes a mixed field on (8). If a lattice-charge-\(\delta\) field is formed from a commutant field of weight \(d_C\) and \(e^\delta\), its degree-preserving action on a commutant vector of weight \(n\) with lattice vacuum has commutant outputs of weights \(n-R-s\), \(s\ge0\). Thus it vanishes there when \(R>n\); otherwise it requires specific lower-weight commutant modes. The ordinary simple-current fusion rule specifies the target module, but does not specify these ranks or traces.

## Precise remaining input

The actual coefficient \(t\) is still present in (1)–(4), including the zero-charge commutant contribution (8). The calculations close the proposed shortcut from simple-current invertibility to an invertible critical grading shift, and explain why a bare vacuum OPE contraction does not supply the desired integer trace.

They do not exclude a further relation involving specific commutant OPE coefficients, the complete cross-grade recurrence, or the graded Jacobi law (4). Such a relation would need information not contained in the matrix grading (6), and must control the actual commutant multiplicities left free by (9). No such relation proving \(3\mid nt\) or \(4\mid nt\), and no eligible residue-changing counterexample, is established in this note.
