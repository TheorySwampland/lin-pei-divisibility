# Single EE8 inversion neighbor

This is the bounded response to the [even-form next gate](2026-10-06-arithmetic-even-defect-next.md). The [resumption](resume-2026-10-06.md), [entry](../ENTRY.md), and [fixed problem](../input/problem.md) were read. The Markdown style skill is applied. No frozen or canonical file is changed. The claims below are new derivations for review; the local existence of the even-form replacement itself belongs to the separate dyadic task.

## Scope

Assume that the proposed replacement has been constructed as an even unimodular positive definite lattice

\[
L\supset Q\perp M_1\perp\cdots\perp M_m,
\qquad M_j\cong\sqrt2E_8,
\qquad m=r/2.
\]

The gluing retains the complete \(Q=L^{\nu^4}\) and its action, with \(\bigperp_jM_j=L\cap\ker(\nu^4+1)\). The order-eight isometry \(\nu\) preserves each \(M_j\), and on each underlying \(E_8\) it consists of two negative four-cycles. Let \(g\) be the actual order-eight, type-zero lift with the prescribed fixed shift. For one chosen summand put

\[
M=M_j,\qquad R=L\cap M^\perp,
\qquad t=-1_{\mathbb QM}\oplus1_{\mathbb QR}.
\]

The conclusions established below are conditional only on this replacement and its actual lift, not on a claim that the cyclic orbifold has already been compared with a neighbor:

* There is an Ising-vector involution \(\tau\) lifting \(t\), commuting with the actual \(g\), and fixing \(V_R\), hence \(V_Q\), pointwise.
* Its own canonical involution orbifold is an even unimodular lattice VOA of the same rank. The eight zero-momentum half-oscillator states supply the missing Cartan directions.
* The restriction of \(g\) to the common fixed VOA extends to that neighbor in two ways. An Ising \(\sigma\)-involution identifies the neighbor with the original lattice VOA and carries these two actions to \(g\) and \(g\tau\).
* Consequently both transported actions have actual order eight and type zero, and their cyclic orbifold characters equal the original one. However, the eight restored Cartan directions retain their primitive-eighth eigenvalues. This single-summand Ising operation supplies no reduction of the order-eight branch.
* The obstruction covers every commuting lift of this single-summand inversion that fixes \(V_R\) pointwise: each such standard lift is the Miyamoto involution of a uniquely determined vector in the torus orbit of \(e_M\), and commutation forces that vector to be \(g\)-fixed.

## Primitive summand and reflection

The summand \(M\) is primitive in \(L\). Indeed, the original primitive-eighth lattice is the primitive anti-fixed lattice of \(\nu^4\); intersecting its rational span with \(L\) recovers exactly \(\bigperp_jM_j\), and each orthogonal direct summand is primitive there. Since \(L\) is unimodular, projection to \(\mathbb QM\) maps \(L\) onto \(M^*\). For \(M=\sqrt2E_8\),

\[
M^*=\tfrac12M,
\qquad 2\pi_M L=2M^*=M.
\tag{1}
\]

Consequently \(t(x)=x-2\pi_Mx\) preserves \(L\), and

\[
(1-t)L=M,
\qquad L^t=R,
\qquad L\cap(\mathbb QR)^\perp=M.
\tag{2}
\]

Also \(x_M^2\in\mathbb Z\) for every \(x_M\in M^*\). Thus

\[
(x,tx)=x^2-2x_M^2\in2\mathbb Z.
\tag{3}
\]

This separately checks that a standard lift of \(t\) has order two; it is not an order-four standard lift in disguise.

## Compatible actual involution

The pairing of \(M\) takes values in \(2\mathbb Z\), and its norms lie in \(4\mathbb Z\). Its sign central extension therefore admits a splitting in which the lattice group algebra has trivial cocycle. In this splitting the natural lift \(p\) of \(\nu|_M\) acts by

\[
p(e^\alpha)=e^{\nu\alpha}.
\]

The given restriction \(g|_{V_M}\) differs from \(p\) by a finite torus character. Its fixed shift contributes nothing on \(M\), since the shift lies in \(K\otimes\mathbb Q\subset Q\otimes\mathbb Q\subset R\otimes\mathbb Q\). Since \(1-\nu\) is invertible on \(M\otimes\mathbb Q\), a rational torus conjugation \(T_s=\exp(2\pi i s_0)\), with \(s\in M\otimes\mathbb Q\), makes

\[
g_1=T_sgT_s^{-1},
\qquad g_1|_{V_M}=p.
\tag{4}
\]

This is the usual finite-character extension followed by inversion of \(1-\nu\). It changes neither actual order nor type and is pointwise the identity on \(V_R\), including \(V_Q\). One may instead conjugate the Ising vector back at the end, so the construction supplies an involution for the original actual \(g\), not merely for an unrelated lift.

In the chosen splitting the standard EE8 Ising vector is

\[
e_M=\frac1{16}\omega_M+
\frac1{32}\sum_{\substack{\alpha\in M\\\alpha^2=4}}e^\alpha.
\tag{5}
\]

The lift \(p\) fixes (5), because it permutes its roots. Lam–Yamada–Yamauchi give (5) as equation (3.12), its Weyl-group invariance in Remark 3.6, and the identity \(\tau_{e_M}|_{V_M}=\theta_M\) in Lemma 4.1; see [their primary preprint, printed pages 11–14](https://arxiv.org/pdf/math/0403010). Here \(\theta_M\) lifts inversion.

Because \(V_R\) commutes with \(V_M\), every state of \(V_R\) lies in the Ising vacuum sector and \(\tau_{e_M}\) fixes it. Thus \(\tau_{e_M}\) acts as \(-1\) on the Heisenberg space of \(M\), as \(+1\) on that of \(R\), and preserves the full lattice Cartan. It therefore lifts \(t\), even when \(L\) has roots. This direct argument avoids importing a rootless-lattice hypothesis from a centralizer theorem. The same proof is explicit in the Leech setting in [Lam–Shimakura, Proposition 4.12, printed page 12](https://arxiv.org/pdf/0810.5395); its use here is an inference from the restriction argument, not a quotation of a theorem stated for all rootful lattices.

Equivariance of Miyamoto involutions gives \(a\tau_ea^{-1}=\tau_{ae}\); see [Lam–Yamauchi, Proposition 2.5, printed page 8](https://arxiv.org/pdf/1604.04989). Therefore \(g_1\) commutes with \(\tau_{e_M}\). Set

\[
e=T_s^{-1}e_M,
\qquad \tau=\tau_e=T_s^{-1}\tau_{e_M}T_s.
\tag{6}
\]

Then \([g,\tau]=1\), \(\tau|_{V_R}=1\), and \(\tau\) has actual order two and lattice image \(t\). In particular \(\tau|_{V_Q}=1\). This verifies the phase gate that mere commutation of \(\nu\) and \(t\) would not establish.

The construction works simultaneously on the orthogonal summands: normalize by a sum of torus vectors supported on the separate \(M_j\), take their mutually commuting Ising involutions, and conjugate back. It does not by itself prove that their product is the specified \(g^4\) on the glue sectors. Agreement on \(V_Q\) and \(V_{\oplus_jM_j}\) alone leaves a finite character of the overlattice quotient.

## Twisted space

Since \(\tau\) fixes \(V_R\) pointwise, it is a standard lift of \(t\). The lattice twisted-module construction has unshifted momenta \(R^*=\pi_RL\), oscillator vacuum weight \(8/16=1/2\), and defect

\[
D_\tau^2
=\left|\frac{L\cap(\mathbb QR)^\perp}{(1-t)L}\right|
=|M/M|=1.
\tag{7}
\]

The formula used is [van Ekeren–Möller–Scheithauer, Theorem 7.6, printed pages 29–30](https://www2.mathematik.tu-darmstadt.de/~scheithauer/papers/orbifolds.pdf). Its vector-space description gives, in the current case, one ground line for each momentum and weight

\[
\frac12+\frac{p^2}{2}+N,
\qquad p\in R^*,
\quad N\in\tfrac12\mathbb Z_{\ge0},
\tag{8}
\]

with integer oscillator modes along \(R\) and half-integer modes along \(M\). The global minimum is \(1/2\); hence \(\tau\) has type zero and positive twisted conformal weight. The canonical holomorphic involution orbifold is

\[
W=V_L^\tau\oplus V_L(\tau)_{\mathbb Z}.
\tag{9}
\]

At zero \(R\)-momentum, its twisted weight-one space is exactly

\[
U=\{a(-\tfrac12)v_0:a\in\mathbb C\otimes M\},
\qquad\dim U=8,
\tag{10}
\]

where \(v_0\) spans the zero-momentum twisted vacuum of weight \(1/2\). These are actual states in the selected integral sector. Additional weight-one states at nonzero \(R^*\)-momentum are possible; nothing here discards them.

## Full Cartan and lattice conclusion

Let \(H_R=(\mathbb C\otimes R)(-1)\mathbf1\subset W_1\). Its adjoint action on \(W_1\) is diagonal by momentum, so it is toral. The zero-momentum part of \((V_L^\tau)_1\) is precisely \(H_R\): the original \(M\)-oscillators are odd under \(\tau\), and \(M\) has no norm-two vectors. Equations (8)–(10) consequently give the exact centralizer

\[
C_{W_1}(H_R)=H_R\oplus U.
\tag{11}
\]

The bracket of two states in \(U\) has even orbifold degree and zero \(R\)-momentum, hence lands in \(H_R\). For \(a,b\in U\) and \(h\in H_R\), invariance of the nondegenerate form gives

\[
([a,b],h)=(a,[b,h])=0.
\]

The form on \(H_R\) is nondegenerate, so \([U,U]=0\). Thus (11) is abelian. Strong rationality makes \(W_1\) reductive. An abelian centralizer of a toral subalgebra in a reductive Lie algebra is a Cartan subalgebra. This Cartan has dimension

\[
\operatorname{rk}R+8=\operatorname{rk}L=c.
\]

The rank bound and lattice characterization in [Dong–Mason, Theorems 1–3 and Corollary 4, printed page 2](https://arxiv.org/pdf/math/0201318) now imply

\[
W\cong V_{L'}
\]

for a positive definite even unimodular lattice \(L'\) of the same rank. This proof uses a toral centralizer, not the insufficient assertion that eight linearly independent commuting vectors automatically form a Cartan. No identification of \(L'\) with a particular neighbor lattice is asserted at this stage.

## Transported action and scalar

Put \(A=V_L^\tau\) and \(T=V_L(\tau)_{\mathbb Z}\), so \(W=A\oplus T\) is a simple-current extension of order two. Since \(g\) commutes with \(\tau\), uniqueness of the \(\tau\)-twisted module gives an intertwiner implementing \(g\) on it. It preserves integral weights. Its restriction to \(T\) extends \(g|_A\) to an automorphism \(\widetilde g\) of \(W\) after one scalar rescaling: the one-dimensional intertwining space for \(T\times T\to A\) fixes the square of the scalar. There are two choices, differing by the orbifold dual involution \(\delta\), which is \(+1\) on \(A\) and \(-1\) on \(T\). The general lifting statement and its kernel are [Shimakura, Corollary 2.2](https://arxiv.org/html/math/0610671#S2).

In particular

\[
\widetilde g^8\in\{1,\delta\},
\qquad \widetilde g^{16}=1.
\tag{12}
\]

The zero-momentum twisted ground line is invariant. If the corresponding scalar is \(\mu\), twisted-operator covariance gives

\[
\widetilde g\bigl(a(-\tfrac12)v_0\bigr)
=\mu(\nu a)(-\tfrac12)v_0.
\tag{13}
\]

Thus \(H_R\oplus U\) is \(\widetilde g\)-stable, its action on \(H_R\) is \(\nu|_R\), and on \(U\) its characteristic polynomial is

\[
\det(X-\widetilde g|_U)=(X^4+\mu^4)^2.
\tag{14}
\]

The neighbor is a lattice VOA with this Cartan. Conjugate the Cartan to the standard lattice Cartan by an inner VOA automorphism. An automorphism preserving the standard Cartan permutes its momentum lattice, so its characteristic polynomial on the full Cartan is integral; compare [Dong–Nagatomo, the proof of Theorem 2.1](https://arxiv.org/html/math/9808088#S2.SS4). Dividing by the integral characteristic polynomial on \(H_R\) proves that (14) has rational coefficients. Equation (12) first gives \(\mu^{16}=1\). The coefficient \(2\mu^4\) in (14) is rational, so

\[
\mu^4\in\{1,-1\},
\qquad\mu^8=1.
\tag{15}
\]

It follows that \(\widetilde g^8\) is the identity on \(U\), whereas \(\delta\) is minus the identity there. By (12), \(\widetilde g^8=1\) on \(W\). In the even-form branch, the unaltered \(R\) contains other \(EE_8\) summands with primitive-eighth action, so \(\widetilde g\) has exact order eight. This rules out order doubling for this single-summand neighbor, without yet deciding its type.

The two options in (15) have distinct consequences:

* If \(\mu^4=1\), the new Cartan retains \((X^4+1)^2\), so this operation removes no primitive-eighth direction.
* If \(\mu^4=-1\), the new Cartan has \((X^4-1)^2\), namely eigenvalues \(1,-1,i,-i\), each twice.

Replacing \(\widetilde g\) by \(\delta\widetilde g\) changes \(\mu\) to \(-\mu\), so it does not change this fourth-power alternative. Choosing the other lift is not a way to force the desired alternative.

## Local sigma swap

The subsequent primary-source check resolves the alternative in (15) for the Ising involution. Work first in the normalization (4), with \(e=e_M\). The Ising vector has sigma type on \(V_M^+\), and \(\sigma_e\) does not stabilize the isomorphism class of its module \(V_M^-\).

Here is a deduction from two exact primary statements. [Lam–Sakuma–Yamauchi, section 6.2, printed page 23](https://arxiv.org/pdf/math/0507371), compute

\[
\sigma_{e_M}(\varphi_\alpha e_M)=w^+(\alpha)
\tag{16}
\]

for a root \(\alpha\) of \(E_8\). This takes an EE8-type Ising vector, whose exponential support spans \(M\), to an A1-type Ising vector supported on one root line. A lattice lift preserves these two types. Therefore \(\sigma_{e_M}\) is outside the subgroup \(O(\widehat M)/\langle\theta_M\rangle\). [Shimakura, Theorem 3.19(1)–(2), printed page 23](https://arxiv.org/pdf/math/0311141), identifies this subgroup with the stabilizer of \([V_M^-]\). Hence

\[
V_M^-\circ\sigma_{e_M}\not\cong V_M^-.
\tag{17}
\]

For completeness, the image in (17) is of twisted integral type. The same source's Proposition 4.7 lists the orbit as \([0]^-\), the nonzero untwisted norm-two coset modules \([\lambda]^\pm\), and the integral twisted modules \([\chi]^-\). The natural Weyl group fixes \(e_M\), so it commutes with \(\sigma_{e_M}\) and fixes the image class in (17). No nonzero class in \(M^*/M\cong E_8/2E_8\) is Weyl-fixed: invariance under each root reflection forces every root pairing even, and the roots span the unimodular \(E_8\). Thus that class would have to be zero. This excludes all nonzero untwisted alternatives. In particular the local image has lowest weight one and top dimension eight, since conjugation preserves the character.

The sigma in this argument is specifically the Ising involution \(\sigma_{e_M}\). Shimakura also denotes an FLM extra automorphism by \(\sigma\) in section 2.3; that other automorphism sends \([0]^-\) to an untwisted class and must not be substituted into (17).

## Global extension swap

Return to the actual \(g\) and \(e\) in (6), and put \(B=V_L^-\), the odd \(\tau\)-eigenspace. The Ising involution

\[
\sigma=\sigma_e\in\operatorname{Aut}(A)
\]

fixes \(V_R\) pointwise and commutes with \(g|_A\), because \(g(e)=e\). It restricts to the torus-conjugate of the local sigma used in (17).

The \(A\)-module \(B\circ\sigma\) is irreducible, non-vacuum, and integrally graded. It is not isomorphic to \(B\). Otherwise, restricting an isomorphism to the zero \(R\)-momentum subspace annihilated by all positive \(R\)-Heisenberg modes would yield an isomorphism

\[
V_M^-\circ\sigma_e\cong V_M^-.
\]

Indeed that Heisenberg-highest, zero-momentum subspace of \(B\) is exactly \(V_M^-\), by primitivity of \(M\). Since \(\sigma\) fixes \(V_R\), the restriction is legitimate. It contradicts (17).

The type-zero involution fixed VOA \(A\) has exactly four irreducible modules: \(A\), \(B\), the integral twisted constituent \(T\), and the half-integral twisted constituent. The first is fixed under every automorphism, the last cannot be the image of an integral module, and (17) excludes the second. Consequently

\[
B\circ\sigma\cong T.
\tag{18}
\]

Uniqueness of the order-two simple-current extension now gives a VOA isomorphism

\[
F:W=A\oplus T\xrightarrow{\sim}V_L=A\oplus B,
\qquad F|_A=\sigma,
\quad F(T)=B.
\tag{19}
\]

One can see the final uniqueness directly: after an \(A\)-module identification the only product needing adjustment is the nonzero one-dimensional intertwining operator on the odd part squared; rescaling that part by a square root matches the two products. Thus (19) does not import unverified rationality or irreducibility hypotheses for a global Ising commutant. Those extra hypotheses occur in some general self-duality theorems, but the four-module argument here avoids them.

## Actual cyclic comparison and failed reduction

Because \(\sigma\) commutes with \(g|_A\), the transported automorphism satisfies

\[
F\widetilde gF^{-1}\in\{g,g\tau\}.
\tag{20}
\]

These are precisely the two extensions of \(g|_A\) to \(A\oplus B\). Both have exact order eight: \((g\tau)^4=g^4\ne1\) and \((g\tau)^8=1\). The supervisor's observation now completes the type and character comparison on the original seed, rather than leaving a missing passage to the neighbor:

* For odd \(a\), the isometry of \((g\tau)^a\) changes \(\nu^a\) to \(-\nu^a\) on this \(M\), preserving its two copies of the complete primitive-eighth eigenvalue set. Its fixed lattice is still \(K\).
* Its actual action on \(V_K\) equals that of \(g^a\), because \(\tau\) fixes \(V_R\supset V_K\). The fixed momentum coset, its phase, and oscillator energy therefore agree. In particular \(g\tau\) has the same type zero as \(g\).
* Even powers of \(g\tau\) equal the corresponding powers of \(g\). Hence all ordinary twining characters agree. The canonical type-zero modular covariance then matches all trace pairs, because each pair modulo eight is modularly equivalent to an untwisted pair with the same gcd.

Thus

\[
\operatorname{ch}V_L^{\operatorname{orb}(g)}
=\operatorname{ch}V_L^{\operatorname{orb}(g\tau)}
=\operatorname{ch}W^{\operatorname{orb}(\widetilde g)}.
\tag{21}
\]

Crucially, this valid comparison does not improve the lattice action. The isomorphism \(F\) fixes \(H_R\) pointwise, preserves momentum and weight, and maps the odd extension part \(T\) to \(B\). Its restriction therefore maps the eight-dimensional \(U\) exactly onto the original \(M\)-Cartan \(H_M\). By (20), its transported action there has the eigenvalues of \(\nu|_M\) or \(-\nu|_M\), which have the same polynomial. Thus the formerly unresolved scalar in (15) satisfies

\[
\boxed{\mu^4=1,\qquad
\det(X-\widetilde g|_U)=(X^4+1)^2.}
\tag{22}
\]

The neighbor is the original lattice VOA in a different extension presentation, with a corresponding Cartan identified by \(F\). There is no primitive-eighth rank reduction. Equation (21) cannot transfer a new divisor from a covered order-four case, because no such covered case has been reached.

## Every commuting standard lift

The preceding conclusion does not depend on selecting the specially normalized standard lift in (6). Fix the splitting on \(M\) and its standard Ising vector \(e_M\), and write \(\tau_0=\tau_{e_M}\) on the full \(V_L\). Every other lift \(\tau'\) of \(t\) that fixes \(V_R\) pointwise differs from \(\tau_0\) by a torus character trivial on \(R\). The exact sequence of free abelian groups

\[
0\longrightarrow R\longrightarrow L
\xrightarrow{\pi_M}M^*\longrightarrow0
\]

shows that this character is \(T_v\) for some \(v\in M\otimes\mathbb C\). Thus

\[
\tau'=T_v\tau_0
=T_{v/2}\tau_0T_{v/2}^{-1}
=\tau_{e_{v/2}},
\qquad e_s=T_se_M.
\tag{23}
\]

The map from this torus orbit of Ising vectors to their involutions on the full \(V_L\) is injective. Indeed,

\[
\begin{aligned}
\tau_{e_s}=\tau_{e_t}
&\Longleftrightarrow T_{2(s-t)}=1\text{ on }V_L\\
&\Longleftrightarrow2(s-t)\in L^*\cap(\mathbb C\otimes M)=M\\
&\Longleftrightarrow s-t\in M/2=M^*\\
&\Longleftrightarrow e_s=e_t.
\end{aligned}
\tag{24}
\]

Unimodularity and primitivity justify the second line. Complex coefficients cause no extra period: integrality of the pairings with a full-rank real lattice forces the imaginary part to vanish. For the final equivalence the norm-four roots in (5) generate \(M\), so the stabilizer of \(e_M\) in the \(M\)-torus has exactly the period \(M^*\).

Every lattice lift stabilizing \(M\) preserves this torus orbit: its restriction to \(V_M\) differs by a torus character from the natural Weyl lift, and \(O(M)=W(E_8)\) fixes \(e_M\) in that natural action. Therefore if \([g,\tau']=1\), equivariance and (24) force

\[
\tau_{g(e_{v/2})}=g\tau'g^{-1}=\tau'
\quad\Longrightarrow\quad g(e_{v/2})=e_{v/2}.
\tag{25}
\]

The sigma swap and (19)–(22) then apply to \(\tau'\). This proves that no commuting standard inversion lift on one primitive \(EE_8\) summand can produce the hoped-for loss of its primitive-eighth action by this construction. The injectivity in (24) uses the action on the full glued \(V_L\); it would be false if one retained only the restricted involution on \(V_M\).

Nonstandard inversion lifts with a nontrivial phase on \(V_R\) are outside this conclusion. They need not have zero fixed-momentum shift or the eight states (10), so the displayed lattice-neighbor argument does not automatically apply to them.

## Review status

The primary-source reviewer independently confirmed the EE8 vector, inversion restriction, Weyl invariance, Miyamoto equivariance, and local sigma swap, including the rootlessness qualification and the distinction from the FLM extra automorphism. A separate lemma reviewer passed the Cartan and order-eight arguments, the global extension swap, and the identification \(F(U)=H_M\). That reviewer and a further independent algebra reviewer both passed the torus argument (23)–(25), with the explicit qualification that its injectivity concerns the full glued VOA. The supervising extension reviewer independently checked the local source statements, global swap, forced sign \(\mu^4=1\), and the standard-lift strengthening. The author then reread the complete saved derivation. New-claim review status: **PASS**. This message is not a canonical or frozen theorem, and the even-form divisibility branch remains open.
