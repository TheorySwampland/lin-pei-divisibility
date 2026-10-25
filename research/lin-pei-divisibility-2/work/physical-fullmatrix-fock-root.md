# Full matrix Fock lift and the actual root-torus correction

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full. The physical Clifford construction extends from binary diagonal labels to every binary matrix label on an actual unimodular circle block. An explicit finite construction also retains all coefficient values on any finite binary subspace of general actual state labels. The lift can preserve energy, and can be placed inside a tensor critical grade with the selected half-phase normalization retained in the residual full-rank case.

There is also an actual root-word correction: a determinant-one torus has first jet equal to a rank-two identity modulo two and second-jet trace one. It cancels the determinant second-jet coefficient exactly. The natural exterior root action and the quadratic additive-label lift are different physical representations, however. The root correction does not itself cancel the quadratic square. The original vacuum evaluator remains present throughout.

## The actual channel

Retain the odd-\(n\) conformal-line branch with \(n\ge3\), and write

\[
P=A_n,\qquad \nu=n/12,\qquad S=\nu B,\qquad k=R/2R.
\tag{1}
\]

Here \(k\) is a coefficient ring of characteristic two; for a ramified DVR it need not be a field. Suppose \(S\) has an actual unimodular orthogonal summand \(W\) of rank \(r\), with ordered basis \(p_i\) and \(S\)-dual basis \(w_i\). The actual circle operators

\[
e_{ij}=p_i\otimes S(w_j,-)
\tag{2}
\]

give all matrix units on this summand. This is a statement about that actual block, not a saturation of the whole physical order.

The [physical channel construction](physical-clifford-channel-coherence.md) supplies integral operators

\[
c_i=n^{-1}B_{p_i}E_2,\qquad
a_i=nB_{w_i}^{\dagger}E_n
\tag{3}
\]

on \(Q_i=R\omega\oplus Rp_i\), with

\[
c_i^2=a_i^2=0,\qquad a_ic_i+c_ia_i=I.
\tag{4}
\]

Only the odd unit \(n\) is inverted. Put \(N_i=c_ia_i\), \(Z_i=I-2N_i\), and \(A_i=c_i+a_i\). Thus

\[
Z_i^2=A_i^2=I,\qquad A_iZ_i=-Z_iA_i.
\tag{5}
\]

Any number of independent copies is available in an actual tensor power of \(A\). The conformal reference is \(\omega\), not the VOA vacuum.

## The full binary matrix cocycle

First take

\[
\mathfrak l_{\mathrm{bin}}=
\{X=(x_{ij})\in\operatorname{Mat}_r(\mathbb F_2):
\operatorname{Tr}X=0\}.
\tag{6}
\]

Every such label has an actual integral circle-state representative using (2). Keep \(r\) copies of (5) for the diagonal coordinates and define

\[
\Gamma_i=Z_1\cdots Z_{i-1}A_i.
\tag{7}
\]

For a binary diagonal vector \(x\), let \(U_{\mathrm{diag}(x)}\) be the product of the \(\Gamma_i\) in descending support order. On a further independent copy for each unordered pair \(i<j\), define

\[
P_{ij}(a,b)=Z_{ij}^{\,b}A_{ij}^{\,a}.
\tag{8}
\]

Direct multiplication gives

\[
P_{ij}(a,b)P_{ij}(c,d)
=(-I)^{ad}P_{ij}(a+c,b+d).
\tag{9}
\]

The following is therefore an actual integral operator on
\(N=r(r+1)/2\) physical two-state factors:

\[
\boxed{
U_X=U_{\mathrm{diag}(X)}
\prod_{i<j}P_{ij}(x_{ij},x_{ji}).
}
\tag{10}
\]

Different unordered-pair factors commute. With \(z=-I\) on the whole tensor carrier, the exact multiplication law is

\[
\boxed{
U_XU_Y=z^{c(X,Y)}U_{X+Y},\qquad
c(X,Y)=\sum_{i<j}
\bigl(x_{ii}y_{jj}+x_{ij}y_{ji}\bigr).
}
\tag{11}
\]

This is the full [quadratic bar cocycle](selected-quadratic-bar-extension.md), not merely its diagonal restriction. Consequently

\[
\boxed{
U_X^2=z^{c_2(X)},\qquad
[U_X,U_Y]=z^{\operatorname{Tr}(XY)}
\quad(X,Y\in\mathfrak l_{\mathrm{bin}}).
}
\tag{12}
\]

In particular the two off-diagonal labels \(e_{ij},e_{ji}\) have involutory lifts with commutator \(z\). Every higher associativity relation follows from the actual multiplication (11).

For even \(r\), the block identity has

\[
U_{I_r}^{\,2}=z^{r/2}.
\tag{13}
\]

Under \(z\mapsto2\nu\in(\tfrac12R)/R\), this is \(\nu r\). It is the full selected phase only when \(W=P\). The operator \(z\) remains nontrivial over \(R\); reducing this representation modulo two would erase it.

## A finite subspace with general coefficient

A single scalar sign cannot represent every value of the central additive group \(k\). There is nevertheless an explicit actual realization retaining all coefficient values for any finite collection of labels.

Let \(L\) be a finite-dimensional \(\mathbb F_2\)-subspace of the actual trace-zero label image, with the same entrywise cocycle \(c\). Its matrices can have arbitrary entries in \(k\). Set

\[
K_0=\operatorname{span}_{\mathbb F_2}\{c(X,Y):X,Y\in L\}
\subseteq k.
\tag{14}
\]

This is finite-dimensional because \(c\) is bilinear. Take occupation registers indexed by
\(v\in L\) and \(\chi\in K_0^*=\operatorname{Hom}_{\mathbb F_2}(K_0,\mathbb F_2)\), and define

\[
\begin{aligned}
U_X|v,\chi\rangle
&=(-1)^{\chi(c(X,v))}|X+v,\chi\rangle,\\
Z(a)|v,\chi\rangle
&=(-1)^{\chi(a)}|v,\chi\rangle.
\end{aligned}
\tag{15}
\]

These are concrete finite operators made from the physical channel (3). To see this directly, choose binary bases \(f_b\) of \(L\) and \(\kappa_\beta\) of \(K_0\), and let \(c_\beta\) be the coordinate of \(c\) along \(\kappa_\beta\). The sign in (15) is the product of actual controlled signs

\[
\prod_{b,\beta}
(I-2N_bM_\beta)^{\,c_\beta(X,f_b)},
\tag{16}
\]

where \(N_b\) and \(M_\beta\) are occupation projectors in the two registers. Apply the actual bit flips for \(X\) after this diagonal operator. No roots of unity beyond the integral sign and no division by two are introduced.

Evaluation on the occupation basis proves

\[
\boxed{
U_XU_Y=Z(c(X,Y))U_{X+Y},\qquad
U_X^2=Z(c_2(X)).
}
\tag{17}
\]

The action of \(K_0\) is faithful, since the whole dual register is retained. The central normalization is the actual additive map

\[
Z(a)\longmapsto2\nu a\pmod R.
\tag{18}
\]

Thus (17) is not just a one-character pushout of the coefficient group. It covers every finite group of actual labels needed in a finite collision calculation. It does choose binary coordinates and a larger physical tensor carrier; it does not give a natural comparison from native collisions or a canonical simultaneous gluing over all such choices.

## Fixed energy and a tensor critical grade

Energy-changing lifts are not intrinsic to this realization. Choose one actual normalized pair \(p,w\) with \(S(w,p)=1\). Replace each two-state factor by the encoded sector

\[
\widetilde Q
=R(\omega\otimes p)\oplus R(p\otimes\omega)
\subseteq A^{\otimes2}.
\tag{19}
\]

Its two basis vectors both have energy \(n+2\). Define

\[
\widetilde c=c_1a_2,\qquad
\widetilde a=a_1c_2.
\tag{20}
\]

On (19), these satisfy the same equations (4). Both are actual homogeneous operators of degree zero, because their two energy changes cancel. All Pauli, Clifford, and controlled-sign operators above can therefore be formed on encoded factors and preserve total energy exactly.

For (10), the resulting rank-\(2^N\) sector has energy \(N(n+2)\) inside \(A^{\otimes2N}\). It can also be placed in a tensor critical grade. Put

\[
s=L_{-(2n-2)}\mathbf1\in A_{2n-2}.
\tag{21}
\]

This integral state is nonzero: with \(m=2n-2\), the vacuum Virasoro relation gives
\(L_mL_{-m}\mathbf1=2n(m^3-m)\mathbf1\ne0\).
Adjoin one spectator line \(Rs\) to each encoded factor. Each triple has total weight

\[
(n+2)+(2n-2)=3n.
\tag{22}
\]

Thus the same representation lies in critical grade \(3Nn\) of the actual tensor VOA \(A^{\otimes3N}\), whose central charge is \(24(3Nn)\).

The new critical normalization is \(\nu'=3N\nu\). If the full rank satisfies \(r=d\equiv2\pmod4\), then \(N=r(r+1)/2\) is odd, and

\[
2\nu'\equiv2\nu\pmod R.
\tag{23}
\]

Hence this placement retains the selected half-valued central normalization. It does not identify the carrier with the original \(P\): its rank is \(2^N\), and it is only a selected subsector of the new tensor critical space. No equality of critical indices or inference about \(r\) follows from this embedding.

## The natural exterior root action

Return to the original \(r\) channel factors and identify their occupation basis with the standard exterior basis of \(\bigwedge^\bullet W\). The actual Jordan–Wigner operators

\[
\psi_i^\dagger=Z_1\cdots Z_{i-1}c_i,\qquad
\psi_i=Z_1\cdots Z_{i-1}a_i
\tag{24}
\]

satisfy the fermionic creation and annihilation relations. For \(i\ne j\), put

\[
T_{ij}=\psi_i^\dagger\psi_j,\qquad
R_{ij}(t)=I+tT_{ij}.
\tag{25}
\]

The operator \(T_{ij}\) preserves total energy and has square zero. On exterior states, (25) is exactly the action of \(I+te_{ij}\) on every exterior power. Therefore these are actual root operators with the exact elementary relations, including

\[
[R_{ij}(s),R_{jk}(t)]=R_{ik}(st)
\quad(i,j,k\text{ distinct}).
\tag{26}
\]

The whole action \(g\mapsto\bigwedge^\bullet g\) is an honest group action on the stated actual finite sector. These operators are not asserted to be automorphisms of the entire VOA. No scalar root cocycle is hidden in (26).

This natural root action is different from (10). For example,

\[
R_{ij}(1)^2=I+2T_{ij}\ne I
\tag{27}
\]

over the characteristic-zero DVR, whereas \(U_{e_{ij}}^2=I\). The inequality holds on the actual one-occupation vector at \(j\). Reducing (27) modulo two also reduces the central sign of (12) to the identity. Consequently neither operation identifies the two representations while retaining their integral phase.

## The actual root-torus correction

Work over \(R[t]/(t^3)\), put \(u=1+t\), and abbreviate \(x(s)=I+se_{ij}\), \(y(s)=I+se_{ji}\). The exact two-by-two identity is

\[
\boxed{
x(t)y(1)x(-t/u)y(-u)
=
\begin{pmatrix}u&0\\0&u^{-1}\end{pmatrix}.
}
\tag{28}
\]

Every coefficient is integral in the truncated ring. Applying the natural exterior representation gives the same exact identity of actual operators (25). The unit return used here is the established conformal channel return (4).

Since \(u^{-1}=1-t+t^2\), the integral torus first jet is \(e_i-e_j\). Modulo two, (28) becomes

\[
g_{ij}(t)=I+t f_{ij}+t^2e_j,\qquad
f_{ij}=e_i+e_j.
\tag{29}
\]

The determinant second-jet coefficient is therefore

\[
\operatorname{Tr}(e_j)+c_2(f_{ij})=1+1=0
\quad\text{in }k.
\tag{30}
\]

This is a concrete root word producing the correction to the literal first-jet representative. Its effect is accepted as an actual change of representative; no requirement to fix a previously chosen lift is imposed.

For even \(r\), take the product of these disjoint-pair tori. Its reduction is

\[
g_W(t)=I+tI_r+t^2Y,\qquad
Y=e_2+e_4+\cdots+e_r.
\tag{31}
\]

It has determinant one, with

\[
\operatorname{Tr}Y=r/2=c_2(I_r)\quad\text{in }k.
\tag{32}
\]

The exterior action fixes its empty conformal line and its top exterior line. Thus the determinant-jet cancellation in (32) is an actual physical relation on the whole exterior carrier.

It does not give cancellation of (13). The determinant-jet coefficient is
\(\operatorname{Tr}Y+c_2(X)\), while the square in the quadratic extension is \(c_2(X)\). Changing a lift within that extension by any central element of its exponent-two coefficient group leaves its square unchanged:

\[
(Z(a)U_X)^2=U_X^2.
\tag{33}
\]

Likewise conjugation carries this square to the same central element. This statement does not depend on fixing one chosen lift. Equation (32) could contribute to cancellation only through a further native comparison that accounts for its second-jet correction and its energy normalization. It is not such a comparison by itself.

## The original vacuum evaluator

Let \(\ell=\operatorname{Alt}(p_1\otimes\cdots\otimes p_r)\) be the actual determinant state. Creation from the original tensor vacuum and opposite contraction return

\[
h_W=r!\det(B|_W),
\tag{34}
\]

as in the [actual determinant evaluator](determinant-twist-relative-order.md). Since \(B|_W=\nu^{-1}S|_W\), this scalar contains the actual factor
\(r!(12/n)^r\), up to a unit. It is not the unit in (4).

In particular, transporting the root identity (28) to the original vacuum channel does not turn its coefficient-one conformal return into a coefficient-one vacuum return. The actual vacuum Gauss relation still has diagonal factor \(I+h_Wab\), as in [the evaluator-sensitive root calculation](determinant-evaluator-steinberg.md).

For clarity, the [already constructed determinant return through the conformal reference](marked-permutation-coherence.md#an-actual-determinant-return-through-the-conformal-reference) has unit compositions between the actual determinant line and \(R\omega^{\otimes r}\), without a factorial division. The top exterior line has critical tensor weight \(rn\), so its identity has energy-weighted value \(\nu r\). The conformal reference has weight \(2r\), whose corresponding value is \(r/6\). For even \(r\), the latter is integral at two. Their difference therefore retains exactly the block selected phase:

\[
\frac{rn-2r}{12}\equiv\nu r\pmod R.
\tag{35}
\]

The determinant-one root word fixes these two lines, but does not equate their energy weights. The half-phase in (35), the actual vacuum return (34), and the quadratic square (13) are all retained.

The full matrix quadratic extension now has an explicit actual finite realization, including arbitrary finite coefficient subspaces, with an optional critical-energy placement. Native root multiplication also gives the exact determinant correction (28)–(32). These supply concrete comparison data. They do not yet provide a normalized native relation canceling the original selected phase.
