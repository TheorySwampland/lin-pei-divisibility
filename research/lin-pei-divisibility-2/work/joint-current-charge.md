# Joint current charge and the remaining torus direction

Research date: 2026-10-23. The entry was reread in full for the continuation from `5238d08`. This note advances the positive-area alternative in [the complex-current trace calculation](complex-current-trace.md). Full OPE nonvanishing and centered charge reflection make the actual joint charge support a finitely generated group, giving a canonical conformal torus without a CFT-type algebraicity theorem. The current space splits into a real-spectrum part, on which the anomaly vanishes, and a residual complex part of explicitly determined dimension. A surviving anomaly also produces an integral-spectrum conformal derivation that cannot be a weight-one zero mode. A separate Heisenberg argument rules out finite-index repetition of the vacuum coset sector. These are author deductions, not a general CFT-type proof or a separate review.

The continuation [finite current compression](finite-current-compression.md) shows that the forced outer torus derivation requires local zero-mode representatives of weight growing at least linearly with the tested grade. For a nondegenerate scalar-level Heisenberg space with semisimple zero modes, [the coset conformal-spectrum theorem](coset-conformal-spectrum.md) weakens finite vacuum return to algebraicity of the commutant's Zhu conformal element; this forces \(m=r=d\) and zero anomaly. [The complex-coset return calculation](complex-coset-return.md) shows why ambient holomorphicity and \(C_2\)-cofiniteness alone cannot supply coset finiteness for an arbitrary complex current projection, while identifying the actual complementary currents in that mechanism.

## Setting

Let \(H\) be simple, rational, \(C_2\)-cofinite, nonnegatively integrally graded, and its own unique irreducible ordinary module. Let \(\mathfrak t\subset H_1\) be a finite-dimensional complex vector space such that its zero modes commute and

\[
L_1x=a(x)1\qquad(x\in\mathfrak t),
\tag{1}
\]

where \(a\in\mathfrak t^*\) is linear. Write \(D_x=x_0\), and define the symmetric bilinear effective level

\[
\kappa(x,y)=\eta(x_1y),
\tag{2}
\]

using the residue character \(\eta:H_0\to\mathbb C\). No scalar state-valued OPE or simultaneous semisimplicity is required. Each finite grade has a simultaneous generalized eigenspace decomposition for the commuting \(D_x\). Write

\[
H=\bigoplus_{\lambda\in\Gamma}H[\lambda],
\qquad \lambda\in\mathfrak t^*,
\tag{3}
\]

for its nonzero joint generalized charge sectors. The decomposition respects ordinary grade, and every individual vector has finite support. The centered trace theorem applies to every linear combination \(x\in\mathfrak t\); its multivariable interpretation uses the centered joint charges \(\lambda+a/2\).

## Actual charge group

**Proposition.** The set \(\Gamma\) in (3) is a finitely generated additive group.

First, products add generalized charges:

\[
H[\lambda]_nH[\mu]\subset H[\lambda+\mu]
\qquad(n\in\mathbb Z).
\tag{4}
\]

This follows from the derivation rule for each \(D_x\). If two nonzero states are chosen, at least one of their mode products is nonzero, by [Li, *Simple vertex operator algebras are nondegenerate*, Proposition 2.6](https://arxiv.org/pdf/math/0204309#page=4). Hence \(\lambda,\mu\in\Gamma\) imply \(\lambda+\mu\in\Gamma\).

The nondegenerate invariant form obeys

\[
D_x^*=-D_x-a(x)\operatorname{id}.
\tag{5}
\]

Thus the sector paired with \(H[\lambda]\) has charge \(-a-\lambda\). The same reflection follows from the evenness of the centered joint trace, grade by grade. Since the vacuum has charge zero, \(-a\in\Gamma\); addition gives \(-2a\in\Gamma\), and reflection gives \(a\in\Gamma\). Therefore

\[
-\lambda=(-a-\lambda)+a\in\Gamma.
\tag{6}
\]

Finally choose finitely many homogeneous simultaneous generalized eigenvectors lifting a basis of \(H/C_2(H)\). The difference-one spanning theorem used in the preceding note expresses every actual charge as a sum of their charges. Conversely every positive or negative integer sum occurs by (4)–(6). Consequently \(\Gamma\) is exactly their integer span. As a finitely generated subgroup of a complex vector space, it is torsion free.

This strengthens charge-semigroup information: negatives are supplied by the anomalous dual reflection, not assumed from a pre-existing lattice construction.

## Canonical charge torus

Put

\[
m=\operatorname{rank}_{\mathbb Z}\Gamma,
\qquad T_\Gamma=\operatorname{Hom}(\Gamma,\mathbb C^\times)
\cong(\mathbb C^\times)^m.
\tag{7}
\]

For \(t\in T_\Gamma\), define \(t v=t(\lambda)v\) on \(H[\lambda]\). Equation (4) makes this a vertex-algebra automorphism. It preserves the vacuum and the conformal vector: the latter has joint charge zero because the scalar anomaly in (1) implies \(D_x\omega=0\). Each finite grade is a rational representation of this torus, and the action is faithful because every \(\lambda\in\Gamma\) actually occurs. This construction does not require the image of the current zero modes to be an algebraic Lie subalgebra.

For every additive map \(\phi:\Gamma\to\mathbb C\), the operator

\[
E_\phi|_{H[\lambda]}=\phi(\lambda)\operatorname{id}
\tag{8}
\]

is an actual semisimple conformal derivation. Integer-valued \(\phi\) gives integral spectrum. The semisimple part of \(D_x\) is obtained from the evaluation homomorphism \(\phi_x(\lambda)=\lambda(x)\). Its nilpotent part commutes with the charge torus and does not affect the trace geometry.

The torus acts on the invariant form by the character \(-a\in\Gamma\):

\[
\beta(tv,tw)=t(-a)\beta(v,w),
\qquad E_\phi^*=-E_\phi-\phi(a)\operatorname{id}.
\tag{9}
\]

Here the first identity follows because a nonzero pairing requires the two joint charges to sum to \(-a\).

**Corollary.** If \(a\ne0\), there is an integral-spectrum conformal derivation of \(H\) with nonzero form character that is not a weight-one zero mode.

Indeed choose \(\phi:\Gamma\to\mathbb Z\) with \(\phi(a)\ne0\). Suppose \(E_\phi=h_0\) for some \(h\in H_1\). For a general weight-one state, skew symmetry gives

\[
h_0\omega=-\tfrac12T^2L_1h.
\tag{10}
\]

Since \(E_\phi\omega=0\), \(T^2L_1h=0\). For \(b\in H_0\), \(L_1T^2b=2Tb\), and \(\ker(T|_{H_0})=\mathbb C1\) by simplicity. Hence \(L_1h=b_01\) is scalar. Comparing the usual zero-mode adjoint formula with (9) gives \(b_0=\phi(a)\ne0\). But \(h_0\) has integral, hence real, spectrum, contradicting [the real-spectrum current theorem](background-current-jacobi.md#nonscalar-level-extension).

Thus the remaining lift problem is concrete. The canonical torus supplies the desired integral derivation; an anomalous completion would force that derivation to be outer relative to weight-one zero modes. In the extension setting, [the relative current-lift note](relative-current-lift.md) reduces such a lift to a finite system on generators of the original conformal base, but does not prove that system solvable.

## Joint asymptotic geometry

Quotient \(\mathfrak t\) by the spectral-null subspace

\[
Z=\{x:\lambda(x)=0\text{ for every }\lambda\in\Gamma\}.
\tag{11}
\]

The anomaly and effective level descend to this quotient. To see the level assertion, \(D_x\) for \(x\in Z\) has only zero eigenvalues, so its centered trace is the ordinary character after \(a(x)=0\). The Jacobi identity forces \(\kappa(x,x)=0\). Comparing the identical traces for \(x+sy\) and \(sy\) then gives \(\kappa(x,y)=0\). From now on \(\mathfrak t\) denotes the quotient and \(d=\dim_{\mathbb C}\mathfrak t\).

Let \(K\subset\mathfrak t^*\), regarded as a real vector space, be the joint asymptotic charge body obtained from the convex hulls of \(\lambda/\sqrt n\) in high ordinary grades. Its support seminorm is

\[
h(x)=\sup_{\lambda\in K}\operatorname{Re}\lambda(x).
\tag{12}
\]

The uniform joint square-root bound follows by choosing finitely many current coordinates and the same finite generalized-eigenvector generating set. Applying the scalar ellipse theorem to each \(x\) gives

\[
h(x)^2=R(x)+\operatorname{Re}\kappa(x,x),
\qquad
R(x)=\tfrac12\bigl(h(x)^2+h(ix)^2\bigr),
\qquad R(zx)=|z|^2R(x).
\tag{13}
\]

Thus \(R\) is convex, continuous and positive away from zero after (11), but it has not been shown to be a Hermitian quadratic form. The finite-grade bound supplies

\[
|\operatorname{Re}(\lambda(x)+a(x)/2)|
\leq\sqrt n\,h(x)+\sqrt{c/24}\,h(ix)
\quad(\lambda\text{ occurring in }H_n).
\tag{14}
\]

Let \(N=\ker h\). If \(x\in N\), (14) bounds \(\operatorname{Re}\lambda(x)\) uniformly over the actual charge group. Since all integer multiples of every charge occur, that real part must vanish. The converse is immediate from (12). Therefore

\[
N=\{x:\operatorname{Re}\lambda(x)=0\text{ for every }\lambda\in\Gamma\}.
\tag{15}
\]

This is where full OPE charge addition improves asymptotic geometry to an exact statement about every grade.

## Real current part and complex residual part

Define the real-spectrum space

\[
E=\{x:\lambda(x)\in\mathbb R\text{ for every }\lambda\in\Gamma\}.
\tag{16}
\]

Equations (15)–(16) give \(N=iE\), and spectral faithfulness gives \(E\cap iE=0\). The real-spectrum theorem makes \(a|_E=0\), while (13) gives

\[
\kappa(e,e)=R(e)=h(e)^2/2>0\qquad(0\ne e\in E).
\tag{17}
\]

Polarization shows that \(\kappa\) restricts to a real positive-definite form on \(E\). Consequently

\[
M=E\oplus iE,
\qquad W=M^{\perp_\kappa},
\qquad \mathfrak t=M\oplus W
\tag{18}
\]

is a direct complex decomposition, even if \(\kappa\) is degenerate on \(W\).

It also splits the asymptotic size function. Translation invariance of the support function along its kernel gives \(h(z+ie)=h(z)\) for \(e\in E\). Using (13) and \(R(iz)=R(z)\) yields

\[
\begin{aligned}
R(z+e)&=R(z)+2\operatorname{Re}\kappa(z,e)+\kappa(e,e),\\
R(z+if)&=R(z)+2\operatorname{Im}\kappa(z,f)+\kappa(f,f).
\end{aligned}
\tag{19}
\]

For \(m=e+if\in M\), let \(H_M(m,m)=\kappa(e,e)+\kappa(f,f)\), the positive Hermitian extension of \(\kappa|_E\). Equations (18)–(19) give

\[
R(m+w)=H_M(m,m)+R_W(w),
\qquad a(m+w)=a(w).
\tag{20}
\]

Every nonzero \(w\in W\) has a nondegenerate scalar charge ellipse. Otherwise the scalar degeneracy result would put all \(\lambda(w)\) on one real line; multiplying \(w\) by a phase would place it in \(E\), contradicting \(M\cap W=0\). By compactness of \(\{w:R_W(w)=1\}\), this strengthens to a uniform gap

\[
|\kappa(w,w)|\leq\sigma R_W(w)
\quad(w\in W),\qquad \sigma<1.
\tag{21}
\]

Thus the possible anomaly is confined to a complex residual part whose nonzero directions stay uniformly away from line-like charge geometry.

Let

\[
r=\dim_{\mathbb R}\operatorname{span}_{\mathbb R}\Gamma
=\dim_{\mathbb R}\operatorname{span}_{\mathbb R}K.
\tag{22}
\]

The equality follows from (15), since these two real spans have the same annihilator. Then

\[
\dim_{\mathbb R}E=2d-r,
\qquad
\boxed{\ \dim_{\mathbb C}W=r-d.\ }
\tag{23}
\]

In particular \(r=d\) forces \(W=0\) and zero anomaly. A surviving anomaly needs \(r>d\).

The ranks in this note have different meanings: \(m\) in (7) is the integer rank of the charge group and is the dimension of the charge torus; \(r\) is its real span dimension inside \(\mathfrak t^*\); \(d\) is the complex dimension of the current space after the spectral-null quotient. They must not be identified. In particular \(m\) may exceed \(2d\) through irrational integer-independent charges.

## Missing conjugate direction

The semisimple evaluation map embeds \(\mathfrak t\) as a complex subspace

\[
V\subset\operatorname{Hom}_{\mathbb Z}(\Gamma,\mathbb C)
=\operatorname{Lie}(T_\Gamma).
\tag{24}
\]

The target has its canonical real form \(\operatorname{Hom}(\Gamma,\mathbb R)\). The intersection \(V\cap\overline V\) is the image of \(M\): its real part is exactly the image of \(E\). Hence

\[
\dim_{\mathbb C}(V+\overline V)=r,
\qquad
\dim_{\mathbb C}((V+\overline V)/V)=r-d.
\tag{25}
\]

The canonical real completion of the semisimple current directions therefore needs precisely as many additional complex directions as the residual space \(W\). Those added directions are actual commuting conformal derivations by (8). Their existence is not a current-lifting theorem. The outer integral derivation in the corollary above makes this distinction concrete when \(a\ne0\).

The geometry alone cannot eliminate \(W\) or make \(R_W\) quadratic. For example on \(\mathbb C^2\),

\[
R(x)=\|x\|_2^2+\varepsilon\|x\|_4^2,
\qquad \kappa(x,x)=\delta(x_1^2+x_2^2),
\qquad \varepsilon>0,\quad0<\delta<1,
\tag{26}
\]

defines a positive convex support norm \(h=\sqrt{R+\operatorname{Re}\kappa}\). Every complex one-dimensional projection has the required ellipse law, and there are no nonzero real-spectrum directions, yet \(R\) is nonquadratic. This is a geometric example only, not a globally modular trace or a VOA realization. It isolates what the joint ellipse information still fails to supply.

## A finite coset-sector bridge

A separate OPE route would close the complex gap if enough charge sectors returned to the vacuum coset sector. State this premise explicitly rather than importing it from a CFT-type lattice theorem.

Suppose a single anomalous current has been normalized to

\[
u_0u=0,\qquad u_1u=\kappa1,\qquad \kappa\ne0,
\tag{27}
\]

and admits a semisimple Heisenberg decomposition

\[
H=\bigoplus_{\lambda\in\Gamma}F_\lambda\otimes C_\lambda,
\qquad C_0=C,
\tag{28}
\]

compatible with the conformal commutant \(C\). Use the background Heisenberg conformal vector

\[
\omega_J=\frac{u_{-1}u-aTu}{2\kappa},
\qquad h_J(\lambda)=\frac{\lambda^2+a\lambda}{2\kappa}.
\tag{29}
\]

Assume there is a finite-index subgroup \(N\subset\Gamma\) such that \(C_\beta\cong C\), preserving its conformal grading, for every \(\beta\in N\). The corresponding Fock highest vector tensored with the coset vacuum then has total conformal weight

\[
\frac{m^2\beta^2+ma\beta}{2\kappa}\in\mathbb Z_{\geq0}
\qquad(m\in\mathbb Z,\ \beta\in N).
\tag{30}
\]

The quadratic coefficient must be real and nonnegative. For \(\beta\ne0\) it is nonzero, so \(\beta^2/\kappa>0\). Thus \(N\subset\sqrt\kappa\,\mathbb R\). Finite index puts every \(\lambda\in\Gamma\) on this same real line, and the real-spectrum current theorem forces \(a=0\).

For example, the stated finite-index premise follows if the sectors \(C_\lambda\) are invertible objects satisfying \(C_\lambda\boxtimes C_\mu\cong C_{\lambda+\mu}\) in a finite tensor category, with \(C_0\) its unit. More minimally, if this group law is available, it suffices that \(\Gamma/N\) be torsion: finite generation of \(\Gamma\) then makes the quotient finite. Consequently an anomalous positive-area current satisfying (27)–(28) and the sector group law must retain non-torsion, hence infinitely many, distinct coset-sector classes.

The available [Creutzig–Kanade–Linshaw–Ridout Heisenberg-coset theorem](https://arxiv.org/pdf/1611.00305) does not prove the needed premise here. Its standing assumptions in Section 3.1, printed page 13 before (3.3), include semisimplicity and real zero-mode eigenvalues; Theorem 3.5 inherits those assumptions. The discussion on page 15 also permits an infinite charge quotient. Its real-spectrum hypotheses cannot be used to resolve the present genuinely complex case.

The two precise remaining alternatives are therefore visible: the canonical real torus direction may fail to lift to a current, and a Heisenberg decomposition may retain infinitely many coset sectors rather than a finite-index vacuum-return subgroup. Neither failure has been excluded under the full completion hypotheses.
