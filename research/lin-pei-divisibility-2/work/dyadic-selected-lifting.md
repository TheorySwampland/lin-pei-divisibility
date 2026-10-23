# Selected dyadic lifting and divided defect

Research date: 2026-10-23. The [entry](../ENTRY.md) was reread in full. This note applies the [characteristic-four deformation](dyadic-square-deformation.md) to the actual selected vacuum cocycle, with the full original-row correction module and its completed conformal support retained.

There are three new concrete conclusions. The full doubling obstruction has an explicit midpoint contribution, and the selected secondary cochain has a finite binary matrix whose trace is exactly the original selected residual, including its nonvacuum pairing. Separately, an actual integral half-divided coordinate commutator has normalized critical trace equal to the negative of the full quarter-phase. Finally, the second divided Tate operator detects a nonzero obstruction to its natural fixed-vacuum eigenlift, even with the full completed correction module. None of these results proves ordinary global-current invariance or the selected arithmetic cancellation.

Continuation: the [ordinary dyadic Ward obstruction](ordinary-dyadic-ward-obstruction.md) now proves \(\beta_{I_4}\ne0\) for odd \(n\) in the conformal-line branch, using an actual weight-four current. Its finite witness appears at sewing cutoffs at least four and excludes the full completed ordinary invariant lift. This is not a Lin–Pei counterexample or an identification with the critical rank phase; the lifting and finite-pairing equations below retain their stated conditional scope.

The subsequent [selected characteristic calculation](selected-relative-characteristic.md) subtracts the divided defect's vacuum scalar. The resulting actual relative operator kills the vacuum, while its first two exterior traces modulo two retain both bits of the original critical quarter-phase. This supplies a smaller selected target without proving its vanishing or changing the conditional Ward equations below.

## The full correction module and its doubling obstruction

Work over a DVR \(R\) above two, assume the conformal-line branch and odd \(n\), and retain

\[
A\subseteq L=L^\#\subseteq U=A^\#,
\quad \nu=n/12,
\quad I_4=A\cap4U,
\quad I_2=A\cap2U.
\tag{1}
\]

Write \(\mathscr D=U/A\), \(H=L/A\), and

\[
K_4=\nu I_4/A,\qquad K_2=2\nu I_2/A,
\qquad
H_4=(\nu I_4+L)/A,\qquad
H_2=(2\nu I_2+L)/A.
\tag{2}
\]

Here \(H_4\) is the actual original-row module \(H_I\). Since \(4\nu\) is a unit, these modules have the intrinsic descriptions

\[
K_4=\mathscr D[4],\qquad K_2=\mathscr D[2],
\qquad H_4=H+K_4,\qquad H_2=H+K_2.
\tag{3}
\]

In particular, the unbounded exponent of \(H\) does not enlarge the kernel of doubling:

\[
\boxed{
0\longrightarrow K_2\longrightarrow H_4
\xrightarrow{\ 2\ }H_2
\xrightarrow{\ \Theta\ }C\longrightarrow0,
\qquad C=H_2/(2H_4).
}
\tag{4}
\]

Both \(K_2\) and \(C\) are killed by two. The cokernel is explicit:

\[
C=\frac{2\nu I_2+L}{2\nu I_4+2L+A}.
\tag{5}
\]

It fits into a second exact sequence

\[
\boxed{
0\longrightarrow J\longrightarrow C\longrightarrow T_H\longrightarrow0,
\quad
J=\frac{I_2}{I_4+2A},
\quad
T_H=\frac{H}{2H+H[2]}.
}
\tag{6}
\]

Indeed, \(K_2\cap2H_4=2K_4\), as proved in the square-deformation note, and \(H\cap K_2=H[2]\). Quotienting \(H_2=H+K_2\) first by \(2H_4\) and then by the image of \(K_2\) gives exactly (6). Thus the full obstruction consists of the known middle linking module and the specified midpoint quotient, rather than just \(J\).

There is a practical decoder. For \(h_2=2\nu a+l+A\), its image in \(T_H\) is the class of \(l+A\). If this is zero, write that midpoint class as \(2(l_0+A)+t\), with \(t\in H[2]\subseteq K_2\), and represent \(t=2\nu d+A\). The remaining class in \(J\) is \([a+d]\). Changing these choices changes the representative by \(I_4+2A\).

All these statements extend to the algebraic product completion in conformal weight and to the sewing coefficient modules used for the selected current. Products preserve these exact sequences, and coordinatewise preimages show that \(2\widehat H_4=\widehat{2H_4}\). No uniform exponent for the completed midpoint module is assumed. The residue operators act by their actual transposes on this completion; no finite-support substitution for an invariant correction is made.

## The actual selected source

Let \(\mathfrak g_4\) be the actual operator Lie algebra of global currents with labels in \(I_4\), acting contragrediently by \(\sigma(J)=-\rho(J)^\dagger\). Put

\[
v_\nu=\nu\mathbf1+A,
\qquad
c_4(J)=\sigma(J)v_\nu,
\qquad c_2=2c_4.
\tag{7}
\]

The actual source \(c_4\) has values in \(\widehat K_4\subseteq\widehat H_4\): an \(I_4\)-labelled current applied to the vacuum gives a completed \(I_4\)-state, including the integral positive-coordinate transforms in its adjoint. Solutions are nevertheless allowed in all of \(\widehat H_4\).

For \(P=A_n\), the original row condition is \(P\subseteq(I_4)_n\). The [selected adjoint calculation](torsion-vacuum-ward.md#the-actual-adjoint-creation-term) gives, since \(n\) is odd,

\[
[Q^n]c_4(J_n(p))=-\nu e^{-T}e^{-L_1}p,
\qquad p\in P.
\tag{8}
\]

Each fixed output grade in this formula is a finite divided-coordinate sum. Its doubled coefficient has zero image in both stages of (6): it has no midpoint part, and its \(J\)-representative is \(-e^{-T}e^{-L_1}p\in\widehat I_4\). Therefore the nonzero middle class \([u_2]\) found previously is not itself a nonzero value of the selected forcing. Any doubling obstruction concerns a primitive for this forcing.

The full invariant problem has the following exact stages, with all modules completed as above:

\[
\begin{array}{ll}
\text{First:}&[c_2]=0\text{ in }H^1(\mathfrak g_4,\widehat H_2).\\[2pt]
\text{Then:}&[\Theta(h_2)]=0\text{ in }
\widehat C^{\mathfrak g_4}/\Theta(\widehat H_2^{\mathfrak g_4}),
\quad dh_2=c_2.
\end{array}
\tag{9}
\]

The second condition is independent of the chosen half-primitive. If it holds, choose one in \(\widehat M=2\widehat H_4\), lift it to \(h_4\in\widehat H_4\), and set

\[
b=c_4-dh_4\in Z^1(\mathfrak g_4,\widehat K_2).
\tag{10}
\]

The remaining class is the well-defined coset

\[
\boxed{
[b]\in
H^1(\mathfrak g_4,\widehat K_2)
\big/\partial(\widehat M^{\mathfrak g_4}),
}
\tag{11}
\]

where \(\partial\) is the connecting map for \(0\to\widehat K_2\to\widehat H_4\xrightarrow{2}\widehat M\to0\). Changing a lift of the same half-primitive changes \(b\) by a \(K_2\)-coboundary; changing the divisible half-primitive changes it by the displayed connecting image. After (9), vanishing of (11) is equivalent to vanishing of the original class in \(H^1(\mathfrak g_4,\widehat H_4)\). No stage of (9) is assumed to hold.

One can also describe exactly how the midpoint part can repair the smaller problem:

\[
0\longrightarrow K_4\longrightarrow H_4
\longrightarrow H/H[4]\longrightarrow0.
\tag{12}
\]

The actual class \([c_4]\in H^1(\mathfrak g_4,\widehat K_4)\) vanishes after enlargement to \(\widehat H_4\) precisely when it is in the connecting image of \((\widehat{H/H[4]})^{\mathfrak g_4}\). Thus ignoring completed midpoint invariants would impose an additional hypothesis.

## The selected secondary row is an actual binary matrix

Suppose the first two stages in (9) have supplied a candidate \(h_4\) and residual \(b\) as in (10). The original selected test uses the insertion \(\iota_n\), whose adjoint is

\[
\iota_n^\dagger=(-1)^ne^T.
\]

Accordingly the correct row extractor is

\[
\Lambda_n=\operatorname{pr}_n e^T.
\tag{13}
\]

It uses only input conformal weights at most \(n\), so it is defined on every completed vector. No conjugation of a completed vector by \(e^{L_1}\), and no inverse of a finite-cut coordinate transform, is needed. The finite creation identity gives

\[
\Lambda_n[Q^n]c_4(J_n(p))=-\nu p.
\tag{14}
\]

Since \((I_2)_n=(I_4)_n=P\), the residual defines a genuine finite matrix

\[
\boxed{
B_b(p)=(2\nu)^{-1}
\Lambda_n[Q^n]b(J_n(p))
\in P/2P,
\qquad
B_b\in\operatorname{End}_{R/2R}(P/2P).
}
\tag{15}
\]

Here multiplication by \((2\nu)^{-1}\) means the canonical identification \((K_2)_n=2\nu P/P\simeq P/2P\). Similarly, because \(dh_4=c_4-b\) has values in \(K_4\), put

\[
T_h=\nu^{-1}\Lambda_n[Q^n]dh_4(J_n(-))
\in\operatorname{End}_{R/4R}(P/4P).
\tag{16}
\]

Then the exact relation between these two actual rows is

\[
\boxed{
T_h\equiv-I\pmod2,
\qquad B_b=-\frac{I+T_h}{2}\pmod2.
}
\tag{17}
\]

Division in (17) is entrywise on an even matrix modulo four, not division of an arbitrary endomorphism of a torsion module.

Let \(d_n=\operatorname{rank}_R P\). Pairing (15) with the canonical coevaluation using the original insertion gives

\[
\boxed{
\langle z_n,b\rangle
=(-1)^n2\nu\operatorname{Tr}(B_b)
=\nu d_n+F_n(h_4)\pmod R,
}
\tag{18}
\]

where the exact nonvacuum functional is the one already present in the original Ward boundary:

\[
F_n(h_4)
=B(\overline{\widetilde S_n},h_{4,n})
-B(\overline{\widetilde G_n^+},h_{4,0}).
\tag{19}
\]

Indeed, the adjoint insertion converts the selected coevaluation to \((-1)^n\operatorname{Tr}(\Lambda_n b)\), proving the first equality. Equations (14)–(17), or direct pairing with the complete boundary, give the second. In particular, (18) is the actual original selected evaluation, not a trace after changing its test carrier.

Only weights at most \(4n\) of \(h_{4,n}\) and at most \(2n-1\) of \(h_{4,0}\) occur in (19). These bounds make the evaluation finite; they do not permit replacing a solution of the global current equations by its finite conformal truncation. Higher components can still be needed for those equations.

The right side of (18) is killed by two because the half-equation is satisfied. Its remaining value is exactly the binary trace in (15). It is not automatically a scalar on the cohomology quotient (11): changing \(h_4\) by a \(K_2\)-valued cochain changes it by the actual nonvacuum coboundary pairing. A precise finite test for this issue follows from

\[
(K_2)^\vee=\mathscr D/2\mathscr D
=U/(A+2U).
\tag{20}
\]

The selected boundary in this secondary carrier is

\[
\eta_2=\widetilde S_n-Q^n\widetilde G_n^+
\quad\bmod A+2U.
\tag{21}
\]

The vacuum term disappears because \(\mathbf1\in A\). Perfect finite linking shows that the selected evaluation kills every \(K_2\)-coboundary exactly when \(\eta_2=0\) in the indicated finite sewing and weight carrier. Neither this vanishing nor a primitive in (9) has been established. Thus the matrix formula retains the closure condition instead of declaring the selected chain a cycle.

## An actual divided commutator carries the full quarter-phase

There is an unconditional selected trace calculation on the free lattice \(A_n\). Write

\[
X=Q_{-2,2}=\frac{L_{-2}^2-L_{-4}}2,
\quad
Y=Q_{2,2}=\frac{L_2^2+3L_4}2,
\quad H_0=L_0,
\quad \kappa=12n.
\tag{22}
\]

These are actual integral coordinate operators on \(A\). Virasoro commutation gives the exact identity

\[
\begin{aligned}
[Y,X]={}&(4H_0+\kappa+6)L_{-2}L_2
+8H_0^2+(4\kappa+14)H_0
+\frac{\kappa(\kappa-5)}2.
\end{aligned}
\tag{23}
\]

Subtract the commutator predicted by the characteristic-four conformal quotient and retain its division by two:

\[
\mathcal K
=\frac{[Y,X]-4Q_{0,2}-6nI}{2}.
\tag{24}
\]

This is an integral operator on the free carrier. In fact, (23) proves the explicit formula

\[
\boxed{
\mathcal K
=(2H_0+\kappa/2+3)L_{-2}L_2
+3H_0^2+(2\kappa+6)H_0
+\frac{\kappa(\kappa-6)}4.
}
\tag{25}
\]

No division in a torsion quotient is used to define it. On \(\mathcal N_4=A/I_4\), every ordinary Virasoro mode is zero, so \(\mathcal K\) induces the scalar \(18n(2n-1)I\equiv2I\pmod4\). The relation \(2\mathcal K=0\) there is exactly the descended commutator relation, but its integral lift retains more information.

To evaluate that information at the critical grade, let

\[
t_h=\operatorname{Tr}_{A_h}(L_{-2}L_2).
\]

Rectangular cyclicity and \([L_2,L_{-2}]=4L_0+\kappa\) give

\[
t_{h+2}-t_h=(4h+\kappa)d_h,
\qquad t_0=t_1=0.
\]

Consequently

\[
t_h=\sum_{j\ge1}\bigl(4(h-2j)+\kappa\bigr)d_{h-2j}
\in4R.
\tag{26}
\]

At \(h=n\), formula (25) becomes

\[
\mathcal K|_{A_n}
=(8n+3)L_{-2}L_2+(63n^2-12n)I.
\]

As \(n\) is odd, (26) proves the full modulo-four statement

\[
\boxed{
\operatorname{Tr}_{A_n}(\mathcal K)\equiv-d_n\pmod{4R},
\qquad
\nu\sum_iB(p^i,\mathcal Kp_i)
=-\nu d_n\pmod R.
}
\tag{27}
\]

Thus the original selected quarter-phase is exactly the negative normalized trace of an actual half-divided coordinate-relation defect. This is a frame-specific but choice-free operator for the fixed coordinate curves (22). Formula (25) is a finite balanced ordinary-mode word, so the accepted integral state-compression construction can also realize its action by a state through the critical cutoff.

The same calculation explains why discarding the integral defect would give a false trace argument. Modulo four, the difference between (23) and the descended commutator is

\[
2\bigl(L_{-2}L_2+H_0^2\bigr).
\tag{28}
\]

Its critical trace is \(2d_n\pmod4\), exactly canceling the putative central trace \(2nd_n\) for odd \(n\). More strongly, (23) at the critical grade gives

\[
\operatorname{Tr}_{A_n}[Y,X]
=(16n+6)t_n+16n(8n-1)d_n\in8R.
\tag{29}
\]

This divisibility does not force any congruence on \(d_n\). The quarter-value has moved into the actual divided defect (27); it has not vanished.

## The canonical divided Tate eigenlift has a nonzero obstruction

There is a separate test of a stronger lifting requirement. Retain the integral Tate operator from the [restricted-curvature construction](tate-restricted-curvature.md#a-canonical-divided-current-obstruction) and its [global-current chain lift](ward-linking-comparison.md):

\[
\mathcal R_2=\frac{\nabla^2-\nabla+\rho(J_H)}2,
\quad
\nabla=D_Q+\sum_{m\ge-2}f_m(Q)L_m,
\quad D_Q=Q\partial_Q.
\tag{30}
\]

Its integrality proof applies to \(A,U,L\), and hence it and its adjoint preserve the actual correction module. Write \(F(u,Q)=\sum f_m(Q)u^{m+1}\), and let \(G\partial_u\) be the coefficient of the correcting current. Restricted curvature gives

\[
G\equiv-D_QF+F\partial_uF+F\pmod2.
\tag{31}
\]

Normal ordering the square in (30) expresses its pure diagonal terms as \(\sum f_m^2Q_{m,2}\). The remaining linear numerator is

\[
G+D_QF-F
-\sum_m(m+1)f_m^2u^{2m+1}
-\sum_{i<j}(i-j)f_if_ju^{i+j+1},
\]

which is twice an integral series by (31). Thus every remaining nonscalar term after division is an integral ordinary Virasoro word and vanishes on \(\mathcal N_4\). The normal-order scalar is

\[
6n\sum_{m>0}\binom{m+1}{3}f_mf_{-m}.
\]

Here \(f_{-2}=1\), \(f_{-1}=2\), and all other negative coefficients vanish. Only \(m=2\) contributes, and

\[
f_2(Q)=-2\sum_{s\ge1}\binom{s+1}{3}\frac{Q^s}{1-Q^s},
\]

so this scalar is zero modulo four. Since \(2D_m=0\) for the square-conformal generators \(D_m=Q_{m,2}\), one obtains the full operator identity

\[
\boxed{
\mathcal R_2
=\binom{D_Q}{2}+\sum_m f_m(Q^2)D_m
\quad\text{on }\mathcal N_4[[Q]].
}
\tag{32}
\]

For \(q=Q^2\), its restrictions to the even and odd sewing sectors are respectively the square-conformal Tate connection and its negative:

\[
\mathcal R_2\bigl(Q^\epsilon a(q)\bigr)
=(-1)^\epsilon Q^\epsilon
\left(D_q+\sum_mf_m(q)D_m\right)a(q),
\qquad\epsilon=0,1.
\tag{33}
\]

Indeed, \(\binom{2r}{2}\equiv r\) and \(\binom{2r+1}{2}\equiv-r\pmod4\), and the state term is killed by two. This identifies the full periodized operator, not merely its nodal vacuum coefficient.

Use now the actual selected pairing \([Q^n]B(-,-)\), for which \(D_Q^\dagger=n-D_Q\). Let \(\mathcal R_{2,n}^\dagger\) be this transpose. Under the quotient \(E_4/H_4\simeq\mathcal N_4\), the prescribed vacuum has the residual

\[
\left(\mathcal R_{2,n}^\dagger-\binom n2\right)\mathbf1
=\sum_{m\ge2}f_m(Q^2)T'^{(m-2)}u_2,
\qquad T'^{(j)}=T^{(2j)}.
\tag{34}
\]

Its first possible sewing coefficient is \(Q^4\). At that coefficient, the term \(-2u_2\) vanishes, and the remaining expression is

\[
\sum_{j\ge1}(-1)^{j+1}T'^{(j)}u_2.
\tag{35}
\]

The old conformal-weight-twelve component is \(-a\), where

\[
a=T'^{(4)}u_2=T^{(8)}u_2.
\]

The square-conformal Hasse-Möbius identity, using the quasiprimary state \(u_2\), gives

\[
\boxed{
B(a,a)\equiv\binom74 B(u_2,u_2)
\equiv2n\pmod{4R}.
}
\tag{36}
\]

This is nonzero for odd \(n\), and its normalized linking value \(\nu B(a,a)\bmod R\) has exact order two.

Because \(\mathcal R_{2,n}^\dagger\) preserves \(\widehat H_4\), no correction in the full completed module can change the quotient residual (34). Therefore the prescribed vacuum has no lift satisfying

\[
\mathcal R_{2,n}^\dagger(v_\nu-h)
=\binom n2(v_\nu-h),
\qquad h\in\widehat H_4[[Q]].
\tag{37}
\]

For the selected truncation \(Q^{n+1}=0\), the displayed witness lies inside the accepted sewing and weight bounds when odd \(n\ge5\). As a full formal-series obstruction it is present for every odd \(n\). No finite-support assumption on \(h\) is used: its entire image in the quotient is zero.

Condition (37) is stronger than ordinary global Ward invariance. The fact that \(\mathcal R_2\) preserves the global relation span does not make an invariant lift an eigenvector with the specified eigenvalue. Consequently this nonzero divided-eigenlift obstruction does not prove that the ordinary class \([c_4]\) is nonzero.

## What remains selected

The actual half-primitive, its full doubling obstruction (4)–(6), and the secondary binary row (15) have not been solved. If a full ordinary invariant lift exists, equation (18) still reads \(F_n(h_4)=-\nu d_n\); establishing the arithmetic conclusion requires controlling that nonvacuum term as well.

The unconditional relation (27) retains the entire selected quarter-phase in an explicit integral operator, and (36) excludes an additional divided-eigenlift condition even with completed midpoint corrections. These results prevent replacing the full problem by its residue quotient, by a generic lift assertion, or by a trace of the descended conformal commutator with its kernel defect omitted. They do not supply the required selected cancellation.
