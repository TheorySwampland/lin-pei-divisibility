# Raw Frobenius power and the vertex center

Author: Lacia, `geometry/nodal_gluing/local_structure`. Date: 2026-10-06. Scope: vertex algebras with divided translation in characteristic \(p\); no simplicity or \(C_2\)-cofiniteness assumption. The calculations below are independent deductions.

**Conclusion.** The state \(a_{-1}^p\mathbf1=a_{-1}^{p-1}a\) need not be central, including for \(p=2,3\). Restricted affine \(p\)-centers involve a correction term. The failure also occurs in a standard integral reduction of the holomorphic complex lattice VOA for \(E_8^3\).

## Current counterexample

Let \(k\) have characteristic \(p>0\), and take the two-dimensional Lie algebra

\[
\mathfrak g=kh\oplus ke,\qquad [h,e]=e.
\]

Use the universal level-zero affine vertex algebra

\[
V=U(\mathfrak g[t,t^{-1}])\otimes_{U(\mathfrak g[t])}k,
\]

where \(\mathfrak g[t]\) annihilates the vacuum. Write \(a(m)=a\otimes t^m\). PBW identifies its underlying vector space with \(U(t^{-1}\mathfrak g[t^{-1}])\), so \(e(-r)\mathbf1\ne0\) for every \(r>0\). This is the usual affine construction reduced from its integral current form; divided translation satisfies

\[
D^{(r)}a(-m)\mathbf1=\binom{m+r-1}{r}a(-m-r)\mathbf1.
\]

Set \(H=h(-1)\mathbf1\), \(E=e(-1)\mathbf1\), and \(z=H_{-1}^{p}\mathbf1=h(-1)^p\mathbf1\). Since all \(h(m)\) commute, the full normally ordered field obeys

\[
Y(z,x)=:h(x)^p:
=\sum_{m\in\mathbb Z}h(m)^p x^{-p(m+1)}.
\tag{1}
\]

This uses normal ordering and the characteristic-\(p\) multinomial identity, with no division by \(p!\). In particular,

\[
z_{p-1}E=h(0)^pE=E\ne0.
\tag{2}
\]

Thus \(z\) fails the full vertex-center condition \(z_rv=0\) for every \(r\ge0\) and every \(v\in V\). Independently, the opposite orientation is checked by

\[
e(0)z=[e(0),h(-1)^p]\mathbf1
=-(\operatorname{ad}h(-1))^p(e(0))\mathbf1
=-e(-p)\mathbf1\ne0.
\tag{3}
\]

Equations (2) and (3) remain nonzero in characteristic two.

## Exact affine criterion

For any Lie algebra \(\mathfrak g\) over \(k\), in its universal level-zero affine vertex algebra, the raw state \(a(-1)^p\mathbf1\) is central **if and only if**

\[
(\operatorname{ad}a)^p=0\quad\text{on }\mathfrak g.
\tag{4}
\]

Indeed, (1) holds with \(a\) in place of \(h\). If (4) holds, then

\[
[a(m)^p,b(r)]=(\operatorname{ad}a)^p(b)(r+pm)=0.
\]

For \(m\ge0\), the operator \(a(m)^p\) therefore commutes with all creation operators and kills the vacuum, hence vanishes on \(V\). These are precisely the nonnegative modes in (1). Conversely, the \((p-1)\)-mode on \(b(-1)\mathbf1\) equals \(((\operatorname{ad}a)^pb)(-1)\mathbf1\), and PBW gives (4).

If \(\mathfrak g\) is restricted, the corrected state

\[
a(-1)^p\mathbf1-a^{[p]}(-p)\mathbf1
=a(-1)^p\mathbf1-D^{(p-1)}\bigl(a^{[p]}(-1)\mathbf1\bigr)
\tag{5}
\]

is central. Its field coefficients are \(a(m)^p-a^{[p]}(pm)\), which commute with every current by the restricted identity. Their nonnegative-index coefficients kill the vacuum and thus all of \(V\). In the counterexample, realize \(h=\operatorname{diag}(1,0)\) and \(e=E_{12}\); then \(h^{[p]}=h\), so the correction is \(h(-p)\mathbf1\), not zero. A general vertex algebra has no automatically supplied restricted operation that removes this obstruction.

## Lattice strengthening

Huang–Jing, [§2, Proposition 2.2 and Theorem 3.1](https://arxiv.org/html/2104.05223v4), identify \(h(-m)\) with the power sum \(p_m\), provide the Schur integral form, and give the Hasse-derivative state-field formula. Their §2 also gives \(h(0)e^\alpha=(h,\alpha)e^\alpha\).

Take \(L=E_8^3\), and choose adjacent simple roots \(h,\alpha\) in one \(E_8\) factor, so \((h,\alpha)=-1\). In the integral symmetric-function ring,

\[
p_1^p-p_p\in p\Lambda_{\mathbb Z},
\]

because \((\sum_i x_i)^p\equiv\sum_i x_i^p\pmod p\). Consequently, in \((V_L)_{\mathbb Z}\otimes k\),

\[
h(-1)^p\mathbf1=h(-p)\mathbf1.
\tag{6}
\]

For the two primes of interest this is visible already from Newton identities:

\[
p_1^2-p_2=2e_2,
\qquad
p_1^3-p_3=3(e_1e_2-e_3).
\]

Applying the full field of the right side of (6) gives

\[
Y(h(-p)\mathbf1,x)=\partial_x^{(p-1)}h(x),
\qquad
\bigl(h(-p)\mathbf1\bigr)_{p-1}e^\alpha
=(-1)^{p-1}(h,\alpha)e^\alpha
=-e^\alpha\ne0.
\tag{7}
\]

The last equality is in characteristic \(p\); for \(p=2\), the sign is immaterial. The group-algebra vector \(e^\alpha\) is primitive in the standard integral basis, so it survives reduction. This is a counterexample inside a reduction of a holomorphic complex VOA of central charge 24. No characteristic-\(p\) holomorphicity or rationality is asserted.

Thus a Frobenius statement in a commutative associated graded algebra, or a restricted affine \(p\)-center formula such as (5), cannot be promoted to universal centrality of raw normal \(p\)-th powers in the full vertex algebra.

## Positive lemma for a strictly rescaled model

The universal counterexample does not exclude centrality under the following extra hypotheses. Let \(R\) be any commutative ring of characteristic \(p>0\), possibly nonreduced. Let \(V_R\) be a vertex algebra with divided translation, strongly generated over \(R\) by a Virasoro state \(\omega\) and homogeneous states \(S\). Assume that

\[
s_jt=0\qquad(s,t\in S,\ j\ge0),
\tag{8}
\]

and that every \(s\in S\) is Virasoro-primary of integer weight \(h_s\), so that

\[
[L_m,s_r]=\bigl((m+1)(h_s-1)-r\bigr)s_{m+r}
\qquad(m,r\in\mathbb Z).
\tag{9}
\]

Then \(P_p(s)=s_{-1}^p\mathbf1\) belongs to the vertex center for every \(s\in S\). This includes \(p=2\).

**Proof.** The mode commutator formula and (8) give \([s_r,t_q]=0\) for every pair of generator modes. For fixed \(s,r\), equation (9) therefore gives

\[
\bigl(\operatorname{ad}s_r\bigr)^2(L_m)=0.
\]

In the associative ring \(\operatorname{End}_R(V_R)\), the characteristic-\(p\) identity

\[
[s_r^p,L_m]=\bigl(\operatorname{ad}s_r\bigr)^p(L_m)=0
\tag{10}
\]

holds because the intermediate binomial coefficients vanish. Also \(s_r^p\) commutes with every \(t_q\). No reducedness, scalar field, or division is used.

The identity \(Y(s_{-1}b,x)=:Y(s,x)Y(b,x):\), iterated using commuting self-modes, gives

\[
Y(P_p(s),x)=:Y(s,x)^p:
=\sum_{r\in\mathbb Z}s_r^p x^{-p(r+1)}.
\tag{11}
\]

For rigor, split into creation and annihilation parts before applying the characteristic-\(p\) multinomial identity. They commute here, and lower truncation makes the coefficients well-defined on each vector. Thus every nonnegative mode of \(P_p(s)\) is either zero or \(s_r^p\) with \(r\ge0\). Such an operator kills the vacuum by creation and commutes with every mode of every strong generator by (10). Moving it through each strong word proves that it vanishes on all of \(V_R\). Hence \(P_p(s)\) is central. \(\square\)

For a mixed-characteristic local model \(W_A\), this lemma applies if strict rescaling actually establishes (8), (9), and strong generation after reduction to \(R=A/pA\). If \(W_A\) is \(p\)-torsion-free, then, for the fixed chosen lift \(s\), every nonnegative mode of the actual state \(P_p(s)\in W_A\) has image in \(pW_A\). Consequently

\[
\frac1p\bigl(P_p(s)\bigr)_j:W_A\longrightarrow W_A
\qquad(j\ge0)
\tag{12}
\]

is a well-defined \(A\)-linear operator. This works even when \(p=u\pi^e\) is ramified, because the centrality was established over \(A/pA\), not merely over \(A/\pi A\). It does not yet prove independence of the model or lift, nor an arithmetic trace formula. The centrality statement is conditional on the strict-model hypotheses; it does not assert raw-power centrality for arbitrary vertex algebras or arbitrary integral models.
