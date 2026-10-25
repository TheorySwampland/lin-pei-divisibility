# The exterior quadratic phase as an actual energy transgression

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full. This note extends the binary diagonal calculation to arbitrary actual state labels on a normalized unimodular channel. An explicit chain in the actual finite mode category has boundary with exterior trace \(c_2(X)\). Its normalized energy defect is exactly the selected quadratic phase, and its polarization is the crossed contraction \(2\nu\operatorname{Tr}(XY)\).

The OPE comparison retains its fused face. Integral mode commutators identify the difference of the two ordered compositions with an actual fused state; they do not set that difference to zero. Actual torus cyclicity also retains the factor \(q^{2n-4}\). Pulling the construction to the original vacuum introduces the actual return coefficient \((12n)^2\). These formulas give a concrete general-label comparison and locate its remaining normalization defect. They do not cancel the selected phase.

## The actual exterior channel

Work on the odd-\(n\) conformal-line branch, with \(n\ge3\), and write

\[
P=A_n,\qquad S=\nu B|_P,\qquad \nu=n/12,\qquad \kappa=B(\omega,\omega)=12n.
\tag{1}
\]

Initially suppose \(S\) is unimodular on \(P\). The construction also works on a specified unimodular summand \(W\), with \(P\) replaced by \(W\), but its identity and characteristic trace are then those of \(W\). No full-pairing hypothesis is inferred from a proper summand. The nonunimodular calculation appears below.

Choose a basis \(p_1,\ldots,p_d\) and its \(S\)-dual basis \(w_1,\ldots,w_d\). The [actual conformal channel](physical-clifford-channel-coherence.md#integral-two-state-creation-and-annihilation) supplies integral homogeneous mode words

\[
c_i=n^{-1}B_{p_i}E_2,\qquad a_i=nB_{w_i}^{\dagger}E_n,
\]

with

\[
c_i\omega=p_i,\qquad a_i x=S(w_i,x)\omega\quad(x\in P).
\tag{2}
\]

All input projectors use the common cutoff \(2n\). Each word has the specified action and kills the other input grades through that cutoff. Their shifts are \(n-2,2-n\); only the odd unit \(n\) is inverted.

In the actual tensor vertex algebra \(A\otimes_R A\), put

\[
L=R(\omega\otimes\omega),\qquad
F=\operatorname{Alt}(P\otimes P)\cong\bigwedge^2P,\qquad
\ell_{ij}=p_i\otimes p_j-p_j\otimes p_i\quad(i<j).
\tag{3}
\]

Define actual creation and ordered annihilation words

\[
\boxed{
C_{ij}=c_i\otimes c_j-c_j\otimes c_i,\qquad
A_{ij}=a_i\otimes a_j.
}
\tag{4}
\]

They have shifts \(\Delta=2n-4\) and \(-\Delta\). Their restrictions satisfy

\[
C_{ij}(\omega\otimes\omega)=\ell_{ij},\qquad
A_{ij}\ell_{kl}=\delta_{ik}\delta_{jl}(\omega\otimes\omega)
\quad(i<j,\ k<l).
\tag{5}
\]

The reversed Kronecker product cannot occur when both pairs are increasing. Consequently

\[
A_{ij}C_{kl}=\delta_{(i,j),(k,l)}e_L,\qquad
\Pi_F=\sum_{i<j}C_{ij}A_{ij},\qquad
\Pi_F^2=\Pi_F.
\tag{6}
\]

The projection \(\Pi_F\) has image \(F\), is the identity there, and vanishes outside bidegree \((n,n)\) through the cutoff. It uses ordered rows and is not asserted to be the exchange-equivariant projection \((1-\sigma)/2\). No such division is performed. The projector \(e_L=E_2\otimes E_2\) has image exactly \(L\), since \(V_2=K\omega\).

These are actual finite submodules and mode words. Their balanced products are compressible to integral state zero modes. The corner \(L\oplus F\) is closed under the displayed words, with unit \(e_L+\Pi_F\), rather than the identity on every tensor grade.

## Arbitrary actual state labels

Let \(a\) be an actual integral state, allowing inhomogeneous states, and let \(X=o_n(a)|_P\). Apply the [linear common-cutoff filter](selected-exterior-comparison.md#an-integral-energy-filter-for-actual-states) to obtain an actual state \(\alpha_a\) whose only field block through cutoff \(2n\) is its grade-\(n\) diagonal block \(X\). The filter is linear in \(a\).

The tensor state

\[
s_a=\alpha_a\otimes\alpha_a
\tag{7}
\]

has action \(X\otimes X\) on bidegree \((n,n)\), and zero action on the other bidegrees through total grade \(2n\). Its restriction to \(F\) is \(\bigwedge^2X\). Define

\[
X^{[2]}=\Pi_Fo(s_a)\Pi_F,\qquad
\operatorname{Tr}X^{[2]}=c_2(X).
\tag{8}
\]

This actual corner operator acts as \(\bigwedge^2X\) on \(F\) and vanishes on its complementary corner.

The state family is quadratic on actual labels. If \(b\) has critical operator \(Y\), its polarization is the actual invariant mixed state

\[
s_{a+b}-s_a-s_b
=\alpha_a\otimes\alpha_b+\alpha_b\otimes\alpha_a.
\tag{9}
\]

Its action on \(F\) is \(M(X,Y)=(X\otimes Y+Y\otimes X)|_F\), and the characteristic addition identity gives

\[
\boxed{
\operatorname{Tr}_F M(X,Y)
=\operatorname{Tr}X\operatorname{Tr}Y-\operatorname{Tr}(XY).
}
\tag{10}
\]

These constructions include off-diagonal entries and arbitrary coefficients in \(R\). They are not restricted to binary matrices, diagonal labels, or a residue field. Different filtered representatives with the same critical operator give the same displayed finite actions.

## An explicit mode-bar transgression

Use the Hochschild bar of the actual two-object mode category with objects \(L,F\), with convention

\[
b(u[v])=uv-vu.
\tag{11}
\]

The finite chain

\[
\boxed{
\mathscr H_2(a)=\sum_{i<j}C_{ij}[A_{ij}X^{[2]}]
}
\tag{12}
\]

has boundary

\[
\boxed{
b\mathscr H_2(a)=X^{[2]}-c_2(X)e_L.
}
\tag{13}
\]

The first composition sum is \(\Pi_FX^{[2]}=X^{[2]}\). Each reverse composition is the corresponding diagonal matrix entry on the one-dimensional source; their sum is \(c_2(X)e_L\). The same proof works for every endomorphism of \(F\), so polarizing (12) gives the chain with target \(M(X,Y)\) and source coefficient (10).

Let \(H=L_0\otimes1+1\otimes L_0\). Its values on the two objects are \(4\) and \(2n\). The original energy functional on this actual corner is

\[
\tau_H(Z)=\frac1{12}\operatorname{Tr}(HZ)\pmod R.
\tag{14}
\]

It vanishes on the whole source corner because \(4/12=1/3\in R\). It therefore defines a relative degree-zero cochain after that corner is set to zero. It is not generally a closed relative trace. On the explicit chain,

\[
\begin{aligned}
\tau_H(b\mathscr H_2(a))
&=\frac{2n-4}{12}c_2(X)\pmod R\\
&=\boxed{2\nu c_2(X)\pmod R.}
\end{aligned}
\tag{15}
\]

The difference is \(-c_2(X)/3\in R\), so this value lies in \(\mathsf T_2=(\tfrac12R)/R\) for every supplied dyadic DVR.

If \(\operatorname{Tr}X,\operatorname{Tr}Y\in2R\), equations (10) and (15) give

\[
\boxed{
\tau_H\bigl(b(\mathscr H_2(a+b)-\mathscr H_2(a)-\mathscr H_2(b))\bigr)
=2\nu\operatorname{Tr}(XY)\pmod R.
}
\tag{16}
\]

The trace-product term is integral after multiplication by \(2\nu\), and the sign is immaterial in \(\mathsf T_2\). Thus (15)–(16) recover the full quadratic function and crossed contraction of the [quadratic bar class](selected-quadratic-bar-extension.md) on general actual state labels. They do not by themselves construct an ordered central-extension cocycle or identify that additive bar with this Hochschild bar.

For \(T=\mathcal K_n^\circ\) and even \(d\), the established characteristic congruence gives

\[
c_2(T)=\binom d2\pmod2,\qquad
\boxed{\tau_H(b\mathscr H_2(T))=2\nu c_2(T)=\nu d\pmod R.}
\tag{17}
\]

Under the full normalized-unimodularity premise, the relative mode-bar class of \(T^{[2]}\) therefore has a displayed boundary. Its selected energy evaluation fails to descend across that boundary unless the desired value is already zero. This concerns one selected cochain and chain; it does not require trivializing the whole quadratic extension.

## The fused OPE face is retained

Equation (13) is a mode-bar boundary. It does not say that its operator is zero in the actual native collision presentation. A native commutator relation has a third, fused face.

Expand each term into ordinary mode words. For \(U=A_1\cdots A_s\) and \(V=B_1\cdots B_t\),

\[
[U,V]
=\sum_{i,j}A_1\cdots A_{i-1}B_1\cdots B_{j-1}
[A_i,B_j]B_{j+1}\cdots B_tA_{i+1}\cdots A_s.
\tag{18}
\]

For individual modes, the integral OPE commutator formula is

\[
[u_p,v_q]
=\sum_{j\ge0}\binom pj(u_jv)_{p+q-j}.
\tag{19}
\]

The sum is finite by truncation, and the binomial coefficients are integers also for negative \(p\). Equations (18)–(19) express every commutator in (13) by actual fused states \(u_jv\), with the remaining modes retained. Their total shifts are zero. Finite ordinary-word compression supplies an actual integral fused representative \(\rho_a\) with

\[
\boxed{o(\rho_a)=X^{[2]}-c_2(X)e_L}
\quad\text{through the common cutoff.}
\tag{20}
\]

The elementary collision relation underlying (19) equates the difference of the two ordered products to its fused product. Summing those relations compares (12) with the fused face (20); it does not discard that face. Its normalized energy trace is (15), including polarization (16).

The local kernel can be specified directly. With the third input at the origin, take \(z^p w^q\) for the insertions \(u\) at \(z\) and \(v\) at \(w\). The difference of the two radial-order residues has collision residue

\[
\operatorname{Res}_w\operatorname{Res}_x
(w+x)^p w^qY(Y(u,x)v,w)
=\sum_{j\ge0}\binom pj(u_jv)_{p+q-j},
\qquad x=z-w.
\]

Only the finite singular OPE contributes. Thus the fused face in (19) is supplied by this actual rational kernel, including negative mode indices, rather than by an abstract declaration that products agree. Expanding (18) inserts that elementary collision relation into each remaining finite mode word.

This is a comparison at the finite mode and fused OPE level. It does not assert a map from every chain of the global native collision complex to this mode bar, or that \(\rho_a\) is a permitted old-source boundary. Such an additional relation must be proved in the native presentation. Declaring every operator commutator zero would already discard the energy defect (15).

## Torus cyclicity records the energy difference

Put \(R_{ij}=A_{ij}X^{[2]}\). The shifts of \(C_{ij},R_{ij}\) are \(\Delta,-\Delta\), with \(\Delta=2n-4\). Rectangular trace cyclicity on finite weight spaces gives

\[
\operatorname{Tr}(q^H C_{ij}R_{ij})
=q^\Delta\operatorname{Tr}(q^H R_{ij}C_{ij}).
\tag{21}
\]

This is an identity of formal graded traces of the actual homogeneous modes: the coefficient equality is the ordinary trace equality for maps between grades \(h\) and \(h+\Delta\). No perfect invariant form or convergence is required. Hence

\[
\boxed{
\operatorname{Tr}\left(q^H\sum_{i<j}[C_{ij},R_{ij}]\right)
=(q^{2n-4}-1)
\operatorname{Tr}\left(q^H\sum_{i<j}R_{ij}C_{ij}\right).
}
\tag{22}
\]

Through grade \(2n\), the input projectors give

\[
\boxed{
\operatorname{Tr}\left(q^H\sum_{i<j}[C_{ij},R_{ij}]\right)
=c_2(X)(q^{2n}-q^4)+O(q^{2n+1}).
}
\tag{23}
\]

These are actual global homogeneous mode operators. Their finite state compression (20) is used only through the stated cutoff, so no claim about its higher-grade action is needed.

After applying \(q\partial_q/12\), the critical coefficient is \(2\nu c_2(X)\), whereas the old coefficient is \(-c_2(X)/3\in R\). This is the graded form of (15). Ordinary torus cyclicity cannot therefore be substituted for closure of \(\tau_H\): cyclic rotation changes the energy, and the factor in (22) carries precisely the selected half-phase.

## Returning through the original vacuum

Retain the original vacuum line \(L_{\rm vac}=R(\mathbf1\otimes\mathbf1)\). With input projectors, define

\[
J=(L_{-2}E_0)\otimes(L_{-2}E_0),\qquad
K=(L_2E_2)\otimes(L_2E_2).
\tag{24}
\]

They map \(L_{\rm vac}\) to \(L\) and back. The original Virasoro contraction gives

\[
\boxed{
KJ=\kappa^2e_{\rm vac},\qquad JK=\kappa^2e_L,\qquad \kappa=12n.
}
\tag{25}
\]

The genuine vacuum-based chain

\[
\mathscr H_{2,\rm vac}(a)
=\sum_{i<j}(C_{ij}J)[KA_{ij}X^{[2]}]
\tag{26}
\]

therefore has boundary

\[
\boxed{
b\mathscr H_{2,\rm vac}(a)
=\kappa^2\bigl(X^{[2]}-c_2(X)e_{\rm vac}\bigr).
}
\tag{27}
\]

Its energy period is \(\kappa^2 2\nu c_2(X)\in R\). The source now has energy zero; the disappearance of the phase is accounted for by the actual nonunit coefficient \(\kappa^2\), not by a unit comparison cancelling (15).

This contraction also lies visibly in the original same-lattice row system. On \(P\otimes P\), equation (2) gives

\[
\boxed{
KA_{ij}
=n^4\bigl(B(w_i,-)\otimes B(w_j,-)\bigr)
\quad\text{with output in }L_{\rm vac}.
}
\tag{28}
\]

Its coefficient is \(\kappa^2\nu^2=n^4\). Thus the reverse map is an odd-unit multiple of the actual ordered opposite contraction by the lattice states \(w_i\otimes w_j\). No new dual vacuum is supplied, and the determinant-state evaluator \(d!\det B_P\) is untouched.

A separate factor appears if both legs must be alternating. Set

\[
A^-_{ij}=a_i\otimes a_j-a_j\otimes a_i.
\]

Then

\[
\boxed{A^-_{ij}C_{kl}=2\delta_{(i,j),(k,l)}e_L.}
\tag{29}
\]

The corresponding chain has twice the boundary (13), and its half-valued detector is zero. This is the factor retained in the [alternating quotient-dual comparison](selected-exterior-comparison.md#the-actual-alternating-module-and-its-quotient-dual). The ordered row is a valid actual operation in the full tensor VOA, but is not silently identified with the alternating same-lattice opposite row or an equivariant dual-state sewing map.

## The normalized-pairing conductor

For a general nondegenerate integral normalized form \(S\), define

\[
\mathfrak a_S=\{\mu\in R:\mu P^*\subseteq j_S(P)\}.
\tag{30}
\]

Choose a generator \(\mu\) of this nonzero ideal and integral \(w_i\in P\) with \(S(w_i,p_j)=\mu\delta_{ij}\). The same actual words now satisfy

\[
A_{ij}C_{kl}=\mu^2\delta_{(i,j),(k,l)}e_L,\qquad
\sum_{i<j}C_{ij}A_{ij}|_F=\mu^2I_F.
\tag{31}
\]

Use the actual operator \(\bigwedge^2X\) on the invariant sector \(F\), supplied by (7), without dividing the sum in (31) to create a projection. In the two-object category of these restricted physical maps, the calculation becomes

\[
\boxed{
b\mathscr H_{2,\mu}(a)
=\mu^2\bigl(\bigwedge^2X-c_2(X)e_L\bigr),\qquad
\tau_H(b\mathscr H_{2,\mu}(a))
=\mu^2 2\nu c_2(X)\pmod R.
}
\tag{32}
\]

A supported integral projection onto \(F\) in the full physical order is not inferred from (31). The objects and displayed maps remain actual invariant finite sectors. If \(\mu\in2R\), the detector is already zero for every label. For a ramified DVR and a smaller nonunit generator, the exact factor \(\mu^2\) must be retained; the maximal ideal is not identified with \(2R\).

Returning through the original vacuum introduces the further factor \(\kappa^2\). This states how far the construction extends without adding a perfectness assumption.

## The remaining selected relation

The comparison supplies actual state families for \(c_2(X)\) and its crossed polarization, a finite explicit mode-bar chain, its fused OPE face, the torus energy factor, and the original vacuum return. It requires neither fixing a chosen central lift nor trivializing the surrounding quadratic extension.

On a full unimodular normalized channel, the selected relative mode-bar boundary exists with coefficient one. Its normalized energy defect is \(\nu d\), and the native fused face has the same value. Returning to the original vacuum changes the coefficient to \((12n)^2\); using alternating same-lattice rows adds the separate factor two. Neither operation furnishes cancellation with the required normalization.

A successful native relation must control the fused state (20), or compensate the energy factor (22), while retaining the original coefficient of the selected state. The present calculation specifies these terms rather than hiding them in an auxiliary carrier. No additional native null-homotopy or Lin–Pei divisibility conclusion is proved here.
