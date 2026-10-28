# The physical adjoint of the critical Ward source

Research date: 2026-10-28. The critical coefficient functional gives an explicit gauge-dependent adjoint, but its physical state transpose contains additional opposite-point stress terms. At each finite \(q\)-jet those terms have a finite integral two-marked-point realization. Their expansion in a single state fiber has unbounded conformal support; that expansion is not substituted for a finite state source.

The first nontrivial vacuum transpose coefficient is the actual pair \(-\omega_0-\omega_{-1}\). In a single conformal-degree completion it is \(-\omega-e^{-T}\omega\), but no evaluation of translation at the nonnilpotent parameter \(-1\) is needed for the two-point construction.

There is also an actual integral quadratic Ward state representing the corrected \(\Omega/H\) stress evaluation. Its zero mode is self-adjoint for the original physical form and its selected trace is \(12n\nu\). The construction retains the physical stress Gram factor \(12n\); it supplies neither an integral division by that factor nor a completed quadratic extension across the physically graded stress cell.

These are author derivations awaiting independent review. The [entry](../ENTRY.md) was reread in full. The integral Ward lift, the saturated stress summand, and the corrected operator source are accepted inputs.

## Critical coefficient pairing with the physical form retained

Let \(S\) be the original conformal seed of an eligible arithmetic representative, over a DVR \(R\) with fraction field \(K\). Set

\[
c=24n,\qquad
P(q)=\sum_{r\geq0}d_rq^r,\quad P(0)=1,
\qquad
A_n=R[q]/(q^{n+1}),
\]

\[
\ell_n(f)=[q^n](P(q)f),
\qquad
a(q)=\frac{\Theta P}{P}\in A_n,\qquad
\Theta=q\partial_q.
\tag{1}
\]

The pairing \((f,g)\mapsto\ell_n(fg)\) on \(A_n\) is perfect: in the basis \(1,q,\ldots,q^n\), its anti-diagonal is \(P(0)=1\), and entries above that anti-diagonal vanish. This identifies the coefficient dual only.

On the selected physical stress source, the corresponding pairing is

\[
\boxed{
\mathcal B_{n,P}(f\omega,g\omega)
=12n\,\ell_n(fg).
}
\tag{2}
\]

More generally it is \(\ell_n(B(u(q),v(q)))\) on a finite state source and its physical dual. Thus the stress Gram map over \(A_n\) is still multiplication by \(12n\), after the perfect coefficient pairing is used. It is the actual conformal summand of [the saturated Gram cone](selected-conformal-saturation.md#an-actual-integral-direct-summand-of-the-gram-cone), not a replacement of physical \(B\) by coefficient duality.

The pairing (2) should also not be confused with the two-zero-mode form \(\operatorname{Tr}_{V_n}\rho_n(a)\rho_n(b)\). The latter is the separate actual evaluator in the corrected \(\Omega/H\) construction. Their comparison retains the Gram factor.

## The exact scalar adjoint and its gauge

Coefficient extraction gives

\[
\ell_n((\Theta f)g)+\ell_n(f\Theta g)
+\ell_n(afg)=n\ell_n(fg).
\]

Consequently

\[
\boxed{\Theta^\dagger=n-\Theta-a(q)}
\tag{3}
\]

for the pairing (1), and the same formula holds after tensoring with the unchanged physical stress factor \(12n\). Multiplication by an element of \(A_n\) is self-adjoint.

The \(P\)-gauge is essential. On normalized scalar outputs, the raw Ward operator acts as \(\Theta+a\), because

\[
P^{-1}\Theta(Pf)=(\Theta+a)f.
\]

Its adjoint for (1) is therefore

\[
(\Theta+a)^\dagger=n-\Theta.
\tag{4}
\]

On raw scalar outputs \(F=Pf\), the same pairing is
\([q^n](FG/P)\), and the adjoint of the raw \(\Theta\) is \(n-\Theta+a\). These formulas are conjugate descriptions of the same coefficient operation. The normalized gauge is integral because \(P\) is a unit, but it is not homogeneous in physical \(q\)-degree; its conjugating term cannot be omitted.

Equations (3)–(4) give the scalar transpose of finite Ore relations. They do not yet give a transpose on the original state-current source.

## The actual Ward transpose on states

The accepted [integral logarithmic Ward lift](cofinite-selected-evaluation.md#an-integral-logarithmic-ward-operator) is

\[
\nabla_{\mathrm{raw}}=\Theta_{\mathrm{coeff}}+\mathcal A(q),
\]

\[
\mathcal A(q)=L_{-2}+2L_{-1}+L_0
-\sum_{j\geq0}\kappa_j(q)L_{j-1},
\tag{5}
\]

\[
\kappa_j(q)=
\sum_{r\geq1}
\left(\binom{r+1}{j}-\binom{1-r}{j}\right)
\frac{q^r}{1-q^r}.
\tag{6}
\]

The sum in (5) is finite on each state. Physical invariant-form adjunction gives \(L_m^\star=L_{-m}\), hence the state transpose is

\[
\boxed{
\mathcal A(q)^\star
=L_2+2L_1+L_0
-\sum_{j\geq0}\kappa_j(q)L_{1-j}.
}
\tag{7}
\]

For finite state vectors, the coefficient Green identity is therefore

\[
\boxed{
\nabla_{\mathrm{raw}}^\dagger
=n-\Theta_{\mathrm{coeff}}-a(q)+\mathcal A(q)^\star.
}
\tag{8}
\]

For the normalized source connection
\(\nabla_{\mathrm{norm}}=\nabla_{\mathrm{raw}}-a(q)\), the corresponding expression is
\(n-\Theta_{\mathrm{coeff}}+\mathcal A(q)^\star-2a(q)\).
These are physical source formulas; replacing \(\mathcal A^\star\) by the scalar \(a(q)\) would require an additional evaluator comparison.

Formula (7) is well-defined as an algebraic functional on finite state support, but need not preserve the restricted state module. For every \(j>3\),

\[
[q^2]\kappa_j=-(-1)^j,
\]

so \([q^2]\mathcal A^\star\mathbf1\) contains infinitely many nonzero \(L_{1-j}\mathbf1\) of distinct conformal weights. The obstruction appears at a fixed \(q\)-coefficient. Truncating the resulting state sum by weight would change the physical transpose.

This is not a reason to discard the adjoint. It identifies the opposite-point source that must be retained.

## A finite integral two-point realization

The Ward vector coefficient at the identity \(z=x-1\) is

\[
v(z,q)=(1+z)\zeta(1+z,q)
=z^{-1}+2+z-\sum_{j\geq0}\kappa_j(q)z^j.
\tag{9}
\]

Under the sphere inversion \(w=z^{-1}\), define

\[
v^\vee(w,q)=w^2v(w^{-1},q).
\tag{10}
\]

The associated geometric vector field has the usual inversion sign; the plus sign in (10) is the invariant-form adjoint convention, with the opposite residue orientation at infinity retained below. The coordinate inversion is Möbius, so it introduces no Schwarzian scalar.

For every \(m>0\),

\[
\boxed{
[q^m]v^\vee(w,q)=
-\sum_{r\mid m}
\left[
w^{1-r}(w+1)^{r+1}
-w^{r+1}(w+1)^{1-r}
\right].
}
\tag{11}
\]

The constant term is \(w^3+2w^2+w\). Thus every finite \(q\)-jet is an integral rational vector coefficient with poles only at \(0,-1,\infty\). At the two finite points its pole order is at most \(m-1\). Its local Laurent coefficients are integers, and the two points remain disjoint over either relevant DVR.

Expand (10) at infinity. The coefficient of \(w^{-1}\) in \(v^\vee(w)Y(\omega,w)\,dw\) is exactly (7); because the residue at infinity is minus this coefficient, the actual residue relation is

\[
\boxed{
\mathcal A^\star
=-\operatorname{Res}_{\infty}
\bigl(v^\vee Y(\omega,w)\,dw\bigr)
=\operatorname{Res}_{0}
\bigl(v^\vee Y(\omega,w)\,dw\bigr)
+\operatorname{Res}_{-1}
\bigl(v^\vee Y(\omega,w)\,dw\bigr).
}
\tag{12}
\]

The last equality is interpreted on the actual sphere current source with all three points and opposite orientations retained. For matrix elements with finite state support it is also the ordinary residue theorem for the corresponding rational differential. It is not the substitution of an infinite translated state into a one-point zero-mode trace.

Each finite local action in (12) is an integral Virasoro current action. Its polar part has finitely many creation modes, and its regular part has only finitely many nonzero modes on a fixed input state. For a \(q^N\)-jet and input weight at most \(h\), these local outputs have weight at most \(h+N\). Thus (12) supplies a finite source on two marked state fibers, despite the unbounded one-fiber expansion of (7).

## The explicit endpoint stress jets

For \(r\geq2\), define the finite divided-translation polynomial

\[
\mathcal F_r(T)\omega
=\sum_{a=0}^{r-2}\binom{r+1}{a+3}T^{[a]}\omega.
\tag{13}
\]

The \(r\)-summand of (11), applied to vacuum insertions, has the actual local polar outputs

\[
\boxed{
-\mathcal F_r(T)\omega\quad\text{at }w=0,
\qquad
-\mathcal F_r(-T)\omega\quad\text{at }w=-1.
}
\tag{14}
\]

Indeed the polar coefficient at zero is
\(-\binom{r+1}{a+3}w^{-a-1}\); at \(y=w+1=0\) it is
\((-1)^{a+1}\binom{r+1}{a+3}y^{-a-1}\).
Both create \(T^{[a]}\omega=L_{-a-2}\mathbf1\) in their own local state fiber. Only weights through \(r\) occur.

At \(q^2\), the \(r=1\) term has no polar vacuum action, and \(r=2\) gives

\[
\boxed{[q^2]\mathcal A^\star\mathbf1
\quad\longleftrightarrow\quad
-\omega_0-\omega_{-1}.}
\tag{15}
\]

If one formally brings the second state back to the first fiber, (14) becomes

\[
-\mathcal F_r(T)\omega
-e^{-T}\mathcal F_r(-T)\omega,
\tag{16}
\]

using the binomial identity

\[
\binom{1-r}{a+3}
=-(-1)^a
\sum_{k=0}^{\min(a,r-2)}
\binom ak\binom{r+1}{k+3}.
\]

For \(r=2\), (16) is \(-\omega-e^{-T}\omega\). Formula (16) is only the conformal-degree completion of the finite two-point source (14). The actual construction keeps the second marked fiber, whose local coordinate is \(w+1\); it does not assume that \(e^{-T}\) at parameter \(-1\) acts on the finite state module.

The source retains the Virasoro central term in the full Ward derivation, namely \(12n\,\mathbf1\otimes f\,\partial^{[3]}v\). Neither (12) nor the Möbius coordinate change cancels that term by itself.

## An actual quadratic Ward state for the corrected stress evaluation

There is a finite one-state formula complementary to the adjoint source. Write

\[
S_k(q)=\sum_{r\geq1}\sigma_k(r)q^r,
\qquad U=L_{-2}^2\mathbf1,
\]

and define

\[
\Xi_H(q)=
\left(2\nabla_{\mathrm{raw}}^2
+\nabla_{\mathrm{raw}}-24nS_1(q)\right)\mathbf1.
\tag{17}
\]

Since \(\nabla_{\mathrm{raw}}\mathbf1=\omega\), formula (5) gives the exact integral state

\[
\boxed{
\Xi_H
=2U+4T\omega+(5-8S_1)\omega
-8n(S_3+2S_1)\mathbf1.
}
\tag{18}
\]

Only weights zero through four occur. This is a quadratic operation on the original Ward source; it is not defined by assigning a numerical eigenvalue to a new symbol.

Its zero mode is

\[
o(\Xi_H)=
2L_0^2+(1-8S_1)L_0
+4\sum_{m\geq1}L_{-m}L_m
-8n(S_3+2S_1)I.
\tag{19}
\]

The sum is finite on every grade, every term preserves the seed, and

\[
\boxed{o(\Xi_H)^\star=o(\Xi_H)}
\tag{20}
\]

for the original physical invariant form. In particular this adjoint assertion does not replace a physical state by a coefficient dual.

The accepted raw Ward evaluator intertwines \(\nabla_{\mathrm{raw}}\) with \(\Theta\), so

\[
\boxed{
\mathsf Z(\Xi_H;q)
=\left(2\Theta^2+\Theta-24nS_1\right)P(q).
}
\tag{21}
\]

The same equality follows directly from (19) by the Virasoro commutator:
the trace of its \(4\sum L_{-m}L_m\) term cancels the displayed \(S_1L_0\) correction and leaves the stated lower-grade vacuum term.

Let

\[
\Sigma_n=\sum_{r=1}^n\sigma_1(r)d_{n-r},
\qquad
\nu=\frac{(2n+1)D}{12}-2\Sigma_n.
\]

Then

\[
\boxed{
[q^n]\mathsf Z(\Xi_H;q)
=n(2n+1)D-24n\Sigma_n
=12n\nu
=\operatorname{str}\Omega_n(\omega,\omega).
}
\tag{22}
\]

Thus the quadratic Ward state and the [finite corrected two-insertion operator](trace-form-characteristic.md#a-finite-integral-operator-valued-realization) have an exact selected scalar comparison with the same physical normalization. No equality of their individual mode returns is asserted after dropping terms.

In the normalized gauge,

\[
\pi(\Xi_H)
=2\Theta a+2a^2+a-24nS_1,
\qquad
\ell_n(\pi(\Xi_H))=12n\nu.
\tag{23}
\]

All of these quantities are integral before the division by \(12n\). The selected source \(\Xi_H\) itself reduces to \(\omega\) modulo two. No assertion that \(\Xi_H/(12n)\) is an integral state is made.

## The remaining one-marked comparison

Equations (3), (8), and (12) give three compatible levels of the adjoint calculation: the actual critical coefficient transpose with its \(P\)-gauge; the physical state transpose with \(B\) unchanged; and a finite two-marked-point stress-current realization of that transpose. Equations (18)–(22) supply a finite integral quadratic Ward state and its corrected \(\Omega\) evaluation.

To use these formulas on the original one-marked finite differential carrier, one still needs an integral propagation or relative-current chain map that removes the added point in (12), while preserving the opposite residue orientation, every endpoint stress jet in (14), the \(P\)-gauge, and the physical Gram differential \(12n\). The bounded dual insertion and the physically graded stress cell must be carried through that map; generic rank-one vacuum coinvariants alone do not establish this compatibility.

The scalar adjoint closure of a two-sided Ore relation is therefore not yet its physical quadratic extension. The finite endpoint formula identifies exactly what the missing extension has to transport. No marked quadratic nullhomotopy or integrality of the selected divided value \(\nu\) is proved here.

For a comparison that also uses the involution \(q\mapsto-q\), both actual vacuum normalizations must be transported. Their product is \(P(q)P(-q)\), with logarithmic derivative \(a(q)+a(-q)\). The corresponding scalar adjoint must use that product gauge, while the state transpose still carries the physical factor \(12n\) and the added stress endpoint in (14). The twisted coefficient pairing alone does not identify this state-level opposite-point operation.
