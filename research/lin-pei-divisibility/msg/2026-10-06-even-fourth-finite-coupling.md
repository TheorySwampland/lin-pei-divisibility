# Finite coupling in the even fourth residue

This is a bounded continuation of the [ordinary-lattice residue](../work/order-eight-even-fourth-residue.md) and the [companion theta reduction](root-even-companion-theta-2026-10-06.md). It determines the exact finite quadratic coupling and extracts its remaining coefficient parity. It does not prove cancellation.

Write \(P=P_F\), so \(F=2P\), and put

\[
k=r/4,\qquad n=m+k.
\]

Here \(P\) is even unimodular of rank \(2r\), \(r>0\) is divisible by eight, \(k\) is even, and \(m,n>0\) are odd. The lattice \(J=A+2A^*\) is even unimodular of rank \(24m\), with \(A\subset J\) of index \(2^{2r}\). The isometry on \(P\) is an involution \(\sigma\); the isometry \(\iota\) on \(J\) has square \(-1\).

## Finite quadratic space

For an even unimodular lattice \(X\), its reduction \(X/2X\) carries

\[
b_X(\bar x,\bar y)=B(x,y)\bmod2,\qquad
q_X(\bar x)=B(x,x)/2\bmod2.
\]

Set

\[
W=P/2P,\qquad V=J/2J,\qquad H=A/2J.
\]

The quotient \(J/A\) has exponent two, so these definitions are valid. Duality gives

\[
2A^*=\{x\in J:\bar x\in H^\perp\}.
\]

Thus \(J=A+2A^*\) is exactly \(V=H+H^\perp\). It follows that \(H\) is nondegenerate, and

\[
\boxed{V=H\perp E,\qquad E=H^\perp,\qquad \dim E=2r.}
\tag{1}
\]

Inclusion induces a canonical identification \(E\cong J/A\).

The actual graph glue gives a linear isomorphism \(f:W\to E\), with

\[
\boxed{
Q=\{(x,y)\in P\perp J:
\bar y=f(\bar x)+h\text{ for some }h\in H\}.
}
\tag{2}
\]

The graph is an isometry of the finite quadratic spaces, not merely a linear identification. To see the factors precisely, put \(M=P\perp J\) and \(C=Q/2M\). Then

\[
C=H\perp\operatorname{graph}(f),\qquad
Q^*=\{z/2:z\in M,\ \bar z\in C^\perp\}.
\tag{3}
\]

The exponent-two condition on \(Q^*/Q\) is equivalent to \(C^\perp\subset C\). Since the graph has half the dimension of \(W\perp E\), this says exactly that \(f\) preserves the polar form. In that case \(C^\perp=\operatorname{graph}(f)\).

The actual discriminant has even type: the primitive complement is \(\sqrt2C_0\) with \(C_0\) even unimodular, so all dual norms are integral, and its discriminant anti-isometry transfers this property to \(Q\). For \(z/2\in Q^*\), the required integrality is \(B(z,z)/4\in\mathbb Z\). By (3), this is equivalent to

\[
q_P(a)+q_J(f(a))=0\qquad(a\in W).
\]

Consequently

\[
\boxed{f:(W,q_P)\xrightarrow{\sim}(E,q_J|_E)
\text{ is a quadratic isometry}.}
\tag{4}
\]

No minus sign remains over \(\mathbb F_2\). Exact invariance under the isometry is

\[
f\bar\sigma=\bar\iota|_E f.
\tag{5}
\]

The subspaces \(H,E\) are \(\iota\)-stable. The fourvolution also gives \(b_J(v,\bar\iota v)=0\), because \(B(y,\iota y)=0\) over the lattice. This recovers \(b_P(a,\bar\sigma a)=0\), consistently with the even switched form.

These conclusions do not assert that an arbitrary abstract choice of \(f\) extends to an actual order-eight even unimodular lattice. They describe the coupling of the actual lattice under discussion.

## Exact theta contraction

Define the coset theta series

\[
\theta_a(\tau)=\sum_{x\in a+2P}q^{x^2/2},
\qquad
\Gamma_a(\tau)=\sum_{\substack{y\in J\\
\bar y\in f(a)+H}}q^{y^2/2}
\qquad(a\in W).
\]

The fiber product gives the exact identity

\[
\boxed{\Theta_Q=\sum_{a\in W}\theta_a\Gamma_a,\qquad
\Theta_J=\sum_{a\in W}\Gamma_a.}
\tag{6}
\]

Equivalently, for \(v\in W\), put

\[
\Theta_P[v]=\sum_{x\in P}(-1)^{b_P(v,\bar x)}q^{x^2/2},
\qquad
\Theta_J[f(v)]=\sum_{y\in J}(-1)^{b_J(f(v),\bar y)}q^{y^2/2}.
\]

Finite Fourier inversion, using the polar isometry in (4), gives

\[
\boxed{
\Theta_Q=2^{-2r}\sum_{v\in W}
\Theta_P[v]\Theta_J[f(v)].
}
\tag{7}
\]

Ordinary scalar theta series keep only the sums of these components. They do not recover this contraction.

The dual identity is also exact. From (3),

\[
Q^*=\{(x/2,y/2):x\in P,\ y\in J,\ \bar y=f(\bar x)\in E\}.
\]

If \(\vartheta_{J,b}\) denotes the theta series of \(b+2J\), then

\[
\boxed{
\Theta_{Q^*}(\tau)
=\sum_{a\in W}\theta_a(\tau/4)
\vartheta_{J,f(a)}(\tau/4).
}
\tag{8}
\]

The \(a=0\) term is \(\Theta_P(\tau)\Theta_J(\tau)\). The pure \(A\)-space slice has \(x=0\) and contributes \(\Theta_J\), so

\[
\Theta_{Q^*}-\Theta_J
=(\Theta_P-1)\Theta_J+
\sum_{a\ne0}\theta_a(\tau/4)\vartheta_{J,f(a)}(\tau/4).
\tag{9}
\]

Thus the [dual-theta gate](2026-10-06-arithmetic-even-dual-theta-gate.md) retains a full finite coset contraction as well; it does not become a product of two ordinary lattice theta series.

## Integral orbit normalization

Let \(I=\ker(\bar\sigma-1)\subset W\), and choose a set \(\mathcal R\) of representatives of the two-element \(\bar\sigma\)-orbits in \(W\setminus I\). Define

\[
p_a=\frac{\theta_a-\delta_{a,0}}2
\qquad(a\in W).
\]

These series are integral by antipodal pairing, and \(p_{\bar\sigma a}=p_a\).

For \(a\in I\), the corresponding \(J/A\) coset is invariant under \(\iota\). Every nonzero vector has a four-element \(\iota\)-orbit, so

\[
u_a=\frac{\Gamma_a-\delta_{a,0}}4\in\mathbb Z[[q]]
\qquad(a\in I).
\]

For \(a\in\mathcal R\), put

\[
v_a=\frac{\Gamma_a}{2}\in\mathbb Z[[q]].
\]

This uses antipodal pairing within a single exponent-two coset. The isometry identifies its theta series with the other member of its \(\bar\sigma\)-orbit.

Set

\[
\mathcal B=\sum_{a\in I}u_a+\sum_{a\in\mathcal R}v_a
=\frac{\Theta_J-1}{4},
\]

\[
\mathcal C_f=\sum_{a\in I}p_au_a+
\sum_{a\in\mathcal R}p_av_a.
\]

Expanding (6) yields exact integral identities

\[
\boxed{
\Theta_J=1+4\mathcal B,\qquad
\Theta_Q=1+2p_0+4u_0+8\mathcal C_f.
}
\tag{10}
\]

In the nonfixed case the factor is \(2(2p_a)(2v_a)=8p_av_a\), not four. Also

\[
p_0=\frac{\Theta_P(4\tau)-1}{2},\qquad
u_0=\frac{\Theta_A-1}{4}.
\]

The quantities \(u_0\) and \(\mathcal B\) are independent of the isomorphism \(f\); the remaining finite coupling is \(\mathcal C_f\).

## Exact remaining bit

Let

\[
\phi(q)=\prod_{\ell\ge1}(1-q^\ell),\qquad
\Phi_t(q)=\phi(q)^{-24t},
\]

\[
\mathscr R=
\operatorname{CT}\left[
E_2\Delta^{-n}\bigl(\Theta_Q+\Delta^k\Theta_J\bigr)
\right].
\]

This is the [companion residue](root-even-companion-theta-2026-10-06.md) modulo sixteen. Its two theta summands have different weights; the expression is a congruence of formal series, not a homogeneous modular-form identity.

The constant contributions in (10) vanish exactly:

\[
\operatorname{CT}(E_2\Delta^{-n})
=\operatorname{CT}(E_2\Delta^{-m})=0,
\]

by differentiating \(\Delta^{-n}\) and \(\Delta^{-m}\). Retaining \(E_2\) here is essential.

The contribution of \(2p_0\) vanishes modulo sixteen. Indeed \(p_0\) has support in \(4\mathbb Z_{>0}\), and \(n\) is odd. If \(\Phi_n=\sum a_jq^j\), logarithmic differentiation gives

\[
j a_j=24n\sum_{\ell=1}^j\sigma_1(\ell)a_{j-\ell}.
\]

Thus \(8\mid a_j\) when \(j\) is odd. Since \(E_2-1\) has coefficients divisible by twenty-four, the same eight-divisibility holds for the odd coefficients of \(E_2\Phi_n\). The prefactor two proves the assertion.

In the remaining terms, the prefactors four and eight allow removal of \(E_2\) modulo sixteen. Put

\[
\mathscr A=
[q^n]\Phi_nu_0+[q^m]\Phi_m\mathcal B.
\]

Then

\[
\boxed{
\mathscr R\equiv
4\mathscr A+8[q^n]\Phi_n\mathcal C_f\pmod{16}.
}
\tag{11}
\]

The already proved actual-lattice residue is divisible by eight, because both ordinary lattice constants are divisible by twenty-four. Therefore \(\mathscr A\) is even, and the exact remaining bit is

\[
\boxed{
\frac{\mathscr R}{8}\equiv
\frac{\mathscr A}{2}
+[q^n]\phi(q^8)^{-3n}\mathcal C_f
\pmod2.
}
\tag{12}
\]

For computing the baseline modulo four one may use

\[
\mathscr A\equiv
[q^n]\phi(q^4)^{-6n}u_0+
[q^m]\phi(q^4)^{-6m}\mathcal B
\pmod4.
\tag{13}
\]

The product congruences used are \(\Phi_t\equiv\phi(q^4)^{-6t}\pmod4\) and \(\Phi_t\equiv\phi(q^8)^{-3t}\pmod2\). Only finitely many coefficients up to the displayed critical degrees enter (12)–(13).

For two actual admissible couplings \(f,f'\) with the same \(P,J,A\) and actions, the baseline is unchanged. Their residue difference is consequently the explicit finite-vector parity

\[
\boxed{
\frac{\mathscr R_f-\mathscr R_{f'}}8
\equiv[q^n]\phi(q^8)^{-3n}
(\mathcal C_f-\mathcal C_{f'})\pmod2.
}
\tag{14}
\]

No claim that arbitrary finite isometries are actual admissible couplings is needed for this comparison.

## Bounded conclusion

The actual coupling is an equivariant quadratic isometry, and (12) is its precise finite-data gate. The quadratic support restrictions and orbit factors above do not identify \(\mathcal C_f\) with the baseline term or prove that their sum vanishes.

The separate [scalar deformation audit](2026-10-06-kernel-even-residue-scalar-review.md) already shows that scalar modularity, cusp integrality and the companion congruence do not force cancellation. The present calculation identifies the additional information that a successful proof would have to use: relations among the normalized coset theta coefficients in \(\mathcal C_f\). No vector-valued deformation, actual lattice counterexample, or cancellation theorem is asserted here.

No theta inventory or lattice sampling was run. This attempt stops at the exact gate (12).

## Review

The glue_review agent independently derived and checked (1)–(5), including the dual-norm factor deciding the quadratic refinement. It separately checked the exact dual theta scaling (8)–(9), the orbit normalization, every division in (10)–(13), and the formal product congruences. The beta_modular agent independently derived and reviewed the Fourier pairing (7). The author independently checked the full derivation. The final whole-file review passed after restoring a missing plus sign in the display (12); no other correction was required.
