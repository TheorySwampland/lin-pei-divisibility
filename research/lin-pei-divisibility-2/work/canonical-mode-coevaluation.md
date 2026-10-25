# Canonical coevaluation through the conformal mode

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full. The canonical coevaluation has an exact integral obstruction in the uncolored conformal channel: the selected scalar operator factors through that channel precisely when the largest Gram denominator and the pairing-value ideal have the same valuation. Keeping the actual dual color removes that obstruction and gives a canonical integral reference coefficient with rational scalar value \(nd_n/12\). The coefficient belongs to a colored bimodule; its tensor with the scalar logarithmic cycle is a cycle in the symmetric coefficient complex. A mixed projection to that complex exists, but it forgets the internal color differential and is not a native equivalence. The original old-current cycle, degree-two cofiber class, and root Tor term are retained.

## The exact uncolored obstruction

Use the established conformal-line hypotheses

\[
V_2=K\omega,\qquad n\ge3,
\qquad H=A_2=R\omega,\qquad P=A_n.
\tag{1}
\]

Write \(d_n=\operatorname{rank}_R P\), \(\nu=n/12\), and

\[
Q=j(P)\subseteq P^*,\qquad j(v)=B(v,-),
\qquad \mathcal T=P Q\subseteq\operatorname{End}_R(P),
\]
\[
B(P,P)=\gamma R,
\qquad
\delta R=\operatorname{Ann}_R(P^*/Q).
\tag{2}
\]

The actual [conformal mode channel](full-dyadic-channel.md#the-entire-critical-pairing-channel), including its full-field localization, has arrows

\[
B_p:H\longrightarrow P,
\qquad B_v^\dagger:P\longrightarrow H,
\]
\[
B_p\omega=np,
\qquad
B_pB_v^\dagger=\nu pB(v,-).
\tag{3}
\]

Consequently the exact image of finite sums of these specified returning products is \(\nu\mathcal T\). This statement concerns this channel; additional actual mode channels may enlarge the factorization ideal.

The normalized selected operator is

\[
s=\nu\gamma1_P,
\qquad
\frac{\operatorname{Tr}_P(s)}\gamma=\nu d_n.
\tag{4}
\]

Suppose its integrality premise is satisfied, as in the existing selected-state calculation. Then

\[
\boxed{
s\in\nu\mathcal T
\quad\Longleftrightarrow\quad
\gamma P^*\subseteq Q
\quad\Longleftrightarrow\quad
\delta\mid\gamma.
}
\tag{5}
\]

Indeed, choose a basis \(p_i\) of \(P\), with ordinary dual basis \(p^i\). The embedding \(P\otimes Q\to\operatorname{End}_R(P)\) identifies its elements with matrices whose rows lie in \(Q\). The rows of \(\gamma1_P\) are exactly \(\gamma p^i\). Cancellation of the nonzero rational number \(\nu\) proves the first equivalence, and (2) proves the second.

The Gram Smith form gives \(\gamma\mid\delta\), so (5) is equivalent to

\[
\boxed{\delta/\gamma\in R^\times.}
\tag{6}
\]

This is not a perfect-pairing condition: both \(\delta\) and \(\gamma\) may be nonunits with equal valuation. It is the exact condition for the canonically normalized identity to lie in this particular physical return channel.

If only an allowed multiple \(\lambda\omega\) is used, retain that factor: the corresponding criterion is \(\lambda s\in\nu\mathcal T\) if and only if \(\delta\mid\lambda\gamma\). A nonunit \(\lambda\) can clear the row obstruction, but its selected period is then \(\lambda\nu d_n\); cancelling \(\lambda\) is not justified by this membership statement.

Choose \(v_i\in P\) with \(B(v_i,-)=\delta p^i\). The canonical actual sum is therefore

\[
\boxed{
\sum_i B_{p_i}B_{v_i}^\dagger
=\nu\delta1_P
=\frac\delta\gamma s.
}
\tag{7}
\]

The sum is basis independent, and its normalized trace is \((\delta/\gamma)\nu d_n\). A direct sum of reference copies packages (7) as an actual uniform isogeny: for \(H^{\oplus d_n}\), set

\[
\alpha(h_1,\ldots,h_{d_n})=\sum_iB_{p_i}h_i,
\qquad
\beta(x)=(B_{v_i}^\dagger x)_i.
\]

Then

\[
\alpha\beta=\nu\delta1_P,
\qquad
\beta\alpha=\nu\delta1_{H^{\oplus d_n}}.
\tag{8}
\]

Finite direct sums are operations in the coefficient category, not extra VOA vacuum states.

In contrast, multiplying one minimal-pair return by \(d_n\) only matches the scalar trace. If \(d_n>1\), its generic rank is one, while the nonzero operator (4) has rank \(d_n\). Hence that scalar amplification is not the canonical coevaluation operator. Equations (5)–(8) make the distinction exact before taking any trace.

## The dual color gives the canonical return

The [cotangent vertex algebra](cotangent-cyclic-tensor.md#integral-extension-and-pairing)

\[
W=A\oplus\epsilon U,\qquad U=A^\#,\qquad\epsilon^2=0
\tag{9}
\]

is an actual integral vertex algebra with perfect cross-color pairing. Its grade-two dual is

\[
U_2=R\omega^\vee,
\qquad
\omega^\vee=\frac{\omega}{12n},
\qquad B(\omega^\vee,\omega)=1.
\tag{10}
\]

The finite word \(B_p\) in (3) is linear in its state label \(p\): the [explicit formula](full-dyadic-channel.md#the-entire-critical-pairing-channel) has one mode of \(p\), followed by fixed ordinary conformal words. Replace that one label by \(\epsilon w\), with \(w\in U_n\), to obtain a genuine integral dual-label word

\[
\widehat B_w:H\longrightarrow\epsilon U_n,
\qquad
\widehat B_w\omega=n\epsilon w.
\tag{11}
\]

This uses the actual mixed product and integral skew symmetry in (9), not a saturated row added to the uncolored category. Its cotangent adjoint is an actual opposite-coordinate word

\[
\widehat B_w^\dagger:P\longrightarrow\epsilon U_2.
\]

Pair its output with \(\omega\). Equations (10)–(11) give the exact formula

\[
\boxed{
\widehat B_w^\dagger x
=n B(w,x)\epsilon\omega^\vee.
}
\tag{12}
\]

The ordinary word \(B_p\) also acts on \(U\). Write that action as \(B_p^U\). Since it is the same generic operator,

\[
\boxed{B_p^U\omega^\vee=p/12\in U_n.}
\tag{13}
\]

Its integrality is also consistent with the already established conclusion \(B(P,P)\subseteq12R\). Thus (12) and (13) give actual integral colored products

\[
\boxed{
B_p^U\widehat B_w^\dagger
=\nu\,\epsilon pB(w,-):P\longrightarrow\epsilon U_n,
}
\tag{14}
\]
\[
\boxed{
\widehat B_w^\dagger B_p(\omega)
=n^2 B(w,p)\epsilon\omega^\vee.
}
\tag{15}
\]

Let \(p_i\in P\), \(w_i\in U_n=P^*\) be the canonical dual bases. Summing (14)–(15) yields

\[
\boxed{
\sum_i B_{p_i}^U\widehat B_{w_i}^\dagger
=\nu\epsilon\iota_P,
\qquad
\sum_i\widehat B_{w_i}^\dagger B_{p_i}(\omega)
=n^2d_n\epsilon\omega^\vee,
}
\tag{16}
\]

where \(\iota_P:P\hookrightarrow U_n\) is the given inclusion. Both sums are independent of the chosen dual bases because the word construction is bilinear. No \(\delta\), \(\gamma\), division by \(d_n\), or rank square occurs.

The two sides are colored off-diagonal morphisms. They are not endomorphisms of the original \(P\) or \(H\). On the full cotangent grade \(A_r\oplus\epsilon U_r\), their ordinary trace and supertrace are zero. Closing this color by the full cotangent coevaluation therefore does not give the selected normalization.

There is a useful exact relation with (7): multiplying each \(w_i\) by \(\delta\) places it in \(P\), and converts the colored canonical return into the uncolored one. Trying to use \(\gamma\) instead is integral exactly under (5). Thus the colored construction removes the Gram loss by changing the target color, not by dividing the uncolored physical row lattice.

## The canonical reference coefficient

Define the rank-one symmetric reference bimodule

\[
N_{\rm ref}=\operatorname{Hom}_R(H,\epsilon U_2),
\qquad
e_{\rm ref}(\omega)=\epsilon\omega^\vee.
\tag{17}
\]

The allowed conformal scalar \(\lambda\), with \(\lambda\omega\in I\), remains explicit. The canonical return in (16) gives

\[
\boxed{
r_{\rm col}
=\lambda\sum_i\widehat B_{w_i}^\dagger B_{p_i}
=\lambda n^2d_n e_{\rm ref}\in N_{\rm ref}.
}
\tag{18}
\]

There is a specified rational coefficient functional

\[
\tau_{\rm ref}(c e_{\rm ref})=\frac{c}{12n}\in K.
\tag{19}
\]

It comes from the generic identification \(\omega^\vee=\omega/(12n)\); it is not the ordinary cotangent trace. It has the canonical selected value

\[
\boxed{
\tau_{\rm ref}(r_{\rm col})
=\lambda\frac{nd_n}{12},
\qquad
\tau_{\rm ref}(r_{\rm col})\bmod R=\mu.
}
\tag{20}
\]

Let \(S\) be the nodal scalar ring from [finite mode curvature](finite-mode-curvature.md#the-exact-branch-transition-and-source-logarithm), and let \(g=1+(t-1)\zeta\). In the symmetric coefficient mixed complex

\[
N_{\rm ref}\otimes_R CC^-_\bullet(S/R),
\tag{21}
\]

the actual scalar logarithmic cycle gives a genuine integral cycle

\[
\boxed{r_{\rm col}\otimes\chi(g).}
\tag{22}
\]

Its leading rational coefficient period is \(\lambda nd_n/12\,d\log g\). Equation (22) is a concrete canonical replacement for a scalar-amplified minimal-pair reference. It is a statement in the precise coefficient complex (21). It does not claim that the same expression is closed in the one-color sector of the negative cyclic complex of the square-zero algebra \(S\ltimes(N_{\rm ref}\otimes S)\).

## The mixed projection and its lost color differential

Put \(N=N_{\rm ref}\otimes_R S\), with equal left and right scalar actions, and \(E=S\ltimes N\). The Hochschild cyclic module has a direct summand with exactly one \(N\)-entry. On its unnormalized chains define

\[
\pi_k(a_0\otimes\cdots\otimes a_k)
=r\otimes(s_0\otimes\cdots\otimes s_k)
\tag{23}
\]

when the unique colored entry is \(a_j=r\otimes s_j\in N\), all other entries are \(a_i=s_i\in S\), and extend linearly. This is independent of the tensor expression by the defining \(R\)-balance of \(N=N_{\rm ref}\otimes_R S\).

Multiplication by a neighboring scalar simply multiplies its \(S\)-factor, so every face commutes with \(\pi\). Cyclic permutation moves the unique colored factor without changing the external \(r\), and insertion of the scalar unit is also compatible. Thus

\[
\boxed{
\pi b=b\pi,\qquad \pi B=B\pi.
}
\tag{24}
\]

Scalar degeneracies map to degeneracies, so (23) descends to normalized mixed complexes and then to negative cyclic complexes. This supplies an actual mixed projection to (21).

It also identifies what that projection forgets. For a constant reference coefficient \(r\),

\[
\boxed{\pi\bigl(1[r]\bigr)=r\otimes1[1]=0.}
\tag{25}
\]

Thus the internal differential of the color, represented by \(B(r)=1[r]\), is killed. The degree-zero class \(r\) maps to the constant external coefficient \(r\otimes1\), whose Connes differential is zero in (21). The leading-coefficient insertion into the one-color bar is a Hochschild section of \(\pi\), but its failure to commute with \(B\) is already (25).

For the logarithmic form this distinction has the familiar leading differential

\[
d(r\,d\log g)=dr\wedge d\log g,
\tag{26}
\]

where \(dr\) is an internal color differential in the square-zero algebra and is externalized to zero by (23). Consequently a lift of (22) to an actual one-color negative cyclic cycle needs a fill for that extra Connes term. Equations (23)–(25) do not supply such a fill and do not identify the source with the native current/collision complex. In particular, externalizing the color is a meaningful operation on mixed complexes, not an equivalence established by scalar trace matching.

## The old source still has its state and degree

The prescribed old cycle is

\[
\Omega(v_n)=-[E_d;\epsilon(T+n)\bar v_n],
\qquad
v_n=\frac{\lambda f_{2,n+1}(t,Q)}dL_{-n}\mathbf1\in U_n,
\qquad d\bar v_n=0.
\tag{27}
\]

Its underlying canonical state is the same ordered coevaluation \(\sum_i p_i\otimes\epsilon w_i\) used in (16). The global scalar-extraction homotopy takes that coevaluation to the descendant in (27), with all other old-current faces retained. Equation (16) instead takes it to actual mode-return maps. These are two specified operations on the same free lift; their agreement as global current/collision chains remains an additional homotopy, not a consequence of their scalar values.

The old label has the exact energy-mode identity

\[
\boxed{
\mathsf J_s((T+n)v)=s\,\mathsf J_s(v)
\qquad(v\text{ homogeneous of weight }n).
}
\tag{28}
\]

Indeed, \((Tv)_j=-jv_{j-1}\), so its weight-adjusted mode with energy shift \(s\), together with the \(nv\) summand, has coefficient \(-(n-s)+n=s\). In particular, the equal-grade block is zero. A source comparison obtained only by applying zero modes therefore kills the old label; it does not recover the colored reference coefficient (18). The current kernel, off-grade modes and source resolution are substantive data.

There is also no strict nonzero \(R\)-linear map from the original torsion selected carrier into the free module (17). The construction (11)–(18) is on its free integral lift. Passing to the actual source must retain

\[
\widetilde T=A_n\otimes U_n,
\qquad N_C=A_n\otimes C_n,
\qquad T=\widetilde T/N_C
\tag{29}
\]

and its degree-two lift relation. For the actual primitive \(h\) with \(dh=jq\), the [original cofiber class](normalized-cyclic-cofiber.md#a-cofiber-retaining-the-selected-value-and-lift-period) remains

\[
\boxed{\Gamma_{\widetilde t}=(-h(\widetilde t),\widetilde t)
\in Z_2\operatorname{Cone}(f).}
\tag{30}
\]

The degree-one logarithmic coefficient cycle (22) does not by itself specify a map out of (30), its degree shift, or the image of the lift-period classes \(h(N_C)\).

Finally the original scalar-current denominator is still \(d\), unrelated to \(\delta\) or \(\gamma\). The [root transport calculation](root-transport-resolution.md#torsion-does-not-make-the-comparison-flat) retains

\[
0\longrightarrow M[d]
\longrightarrow dR\otimes_R M
\longrightarrow M
\longrightarrow M/dM
\longrightarrow0.
\tag{31}
\]

The first map sends \(\bar v\in M[d]\) to \(d\otimes\bar v\). Thus the selected coefficient in (27) can be nonzero in the allowed scalar-label tensor even though its image in the unrestricted ambient tensor is zero. Neither the canonical colored return nor the projection (23) removes this root Tor term.

The new attachment target is therefore precise: retain the ordered dual color and its actual mode-return coefficient (18), compare the global old-current homotopy with that colored path on the free resolution (29), and account for the color differential lost by (23), the degree-two source period (30), and the root kernel (31). The uncolored minimal-pair gauge alone cannot supply that comparison when (6) fails.
