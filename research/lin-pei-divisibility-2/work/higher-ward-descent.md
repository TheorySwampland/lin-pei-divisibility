# Higher Ward descent

Status: the actual global genus-one frame normalization is now identified, and a recent derived nodal-gluing theorem supplies a genuine higher sewing object. The universal unit correction is a twelfth power, but the cusp monomial retains the contribution \(n/12\). Higher Jacobi relations do not make the existing fractional cochain integral. A cyclic lift would require additional structure on the actual gluing bimodule and control of a specific torsion obstruction. No cochain proving \(12\mid n\dim V_n\) is constructed here.

The [entry](../ENTRY.md) was reread in full for this continuation. The integral Tate-kernel deformation and its trace identity from [the preceding note](selected-trace-correction.md) are accepted. This batch uses actual genus-one sewing and higher chiral constructions; it adds no family check or independent proof audit. All target statements retain the nonunitary scope.

## The global frame is fixed

Write

\[
Z(q)=\operatorname{Tr}_Vq^{L_0}
=\sum_{m\geq0}d_mq^m,\qquad
\chi(q)=q^{-n}Z(q),\qquad
P(q)=\prod_{r\geq1}(1-q^r).
\tag{1}
\]

Carpi–Codogni construct the covacua line as the Hodge power \(\lambda_g^{c/2}\), with normalization at the totally nodal rational locus. Their genus-one comparison gives the actual vacuum section

\[
\boxed{
F_V(q)=P(q)^{24n}Z(q)
=\Delta(q)^n\chi(q)
\in H^0(\overline{\mathcal M}_{1,1},\lambda^{12n}).
}
\tag{2}
\]

Their definition of holomorphic includes strong rationality and uniqueness of the simple module, without a unitarity requirement. The theorem is over complex analytic bases. It does not assert an isomorphism of integral coinvariant lattices. [Carpi–Codogni, Theorem 7.3 and Proposition 7.6](https://arxiv.org/html/2605.26972v1#S7)

The unit part of this comparison is

\[
u(q)=P(q)^{24n}
=\bigl(P(q)^{2n}\bigr)^{12}.
\]

It is therefore a twelfth power in \(\mathbb Z[[q]]^\times\), and

\[
\boxed{
\frac1{12}D\log u
=-2n\sum_{m\geq1}\sigma_1(m)q^m
\in\mathbb Z[[q]],
\qquad D=q\frac{d}{dq}.
}
\tag{3}
\]

This removes the arbitrary local scalar-unit choice considered in the preceding note for this particular global frame comparison. Its normalized logarithmic contribution is integral.

The cusp monomial must be retained separately. Since \(\Delta^n=q^nu\),

\[
\boxed{
\frac1{12}D\log(\Delta^n)
=\frac n{12}
-2n\sum_{m\geq1}\sigma_1(m)q^m.
}
\tag{4}
\]

Thus the global comparison has not removed the scalar \(n/12\). At the level of the actual vacuum trace,

\[
u^{-1}DF_V=DZ+(D\log u)Z,
\]

so (3) gives

\[
\frac1{12}[q^n](u^{-1}DF_V)
\equiv\frac{n d_n}{12}\pmod{\mathbb Z}.
\tag{5}
\]

The target term comes from \(D(q^n\chi)=q^n(D+n)\chi\); the critical coefficient of \(q^nD\chi\) is zero, while that of \(nq^n\chi\) is \(nd_n\). Formula (5) is a comparison attached to the actual global frame, not an integrality theorem for its left-hand side.

The Hodge connection makes this distinction particularly explicit. The Serre derivative on weight \(12n\) sections is \(D-nE_2\). Since \(D\log u=n(E_2-1)\),

\[
\boxed{
u^{-1}(D-nE_2)F_V
=DZ-nZ=q^nD\chi.
}
\tag{6}
\]

Its critical coefficient vanishes. The connection term that was subtracted contains precisely the selected contribution that would need arithmetic control. Vanishing of this covariant coefficient does not prove the ordinary divided trace integral.

## The vacuum section is additional data

The sewn conformal-block functional is horizontal for the lifted sewing vector field, whereas the vacuum is a section of the dual covacua line. Their pairing is \(Z\). Consequently rank-one horizontality does not make \(Z\) a scalar horizontal section. [Carpi–Codogni, Theorem 6.2 and §5.9](https://arxiv.org/html/2605.26972v1#S6.SS4)

There is a direct way to see the distinction between the line and its actual insertion section. For any \(a\in\mathbb Z\), the expression

\[
F_V^{(a)}=F_V+a\Delta^n
\tag{7}
\]

is an integral global section of the same Hodge line, with the same coefficients below \(q^n\). In the sewn frame,

\[
u^{-1}F_V^{(a)}=Z+a q^n.
\tag{8}
\]

It changes the selected divided trace by \(an/12\). This is a perturbation of sections, not a construction of another VOA. It need not preserve the specified VOA insertion map or its full Ward system. It proves only that the abstract Hodge line, its universal frame normalization, and the fixed lower coefficients do not determine the needed congruence. The actual insertion section must enter the missing relation.

An integral Tate line can already be extracted without self-pairing. Let \(R=A[[q]]\), and form any trace-compatible integral Ward quotient \(Q\), including the quotient by the explicit relations \(d_qc\) of the preceding note. If \(e\) is its vacuum class and \(\tau:Q\to R\) the ordinary graded trace, then

\[
\tau(e)=Z\in R^\times.
\]

Hence

\[
\boxed{
Q=Re\oplus\ker\tau,\qquad
x\longmapsto Z^{-1}\tau(x)e
}
\tag{9}
\]

is an integral splitting. Indeed, the displayed projection fixes \(e\) and squares to itself. This uses neither a perfect invariant form nor cofinite reduction. It does not identify this quotient with a flat integral extension of the full complex coinvariant line. In particular, one cannot infer that \(\ker\tau\) is torsion merely from complex rank one without checking the relevant completion and base-change maps.

The separate [global collision calculation](global-collision-descent.md#critical-energy-does-not-descend) gives an actual obstruction at the insertion map: \(L_0P_n\) on one label sends a zero two-point Ward class to \(n\) times the free vacuum class. Higher chain terms cannot repair a chain map whose unchanged degree-zero operator has this defect. A replacement involving the smoothing derivative, rather than that fixed state-space operator, remains possible. Such a replacement must address the [integral \(D-n\) resonance](selected-trace-correction.md#the-heat-identity-retains-extra-arithmetic-data), rather than use critical coefficient extraction as an integral contraction.

## The actual three-input differential

There is an explicit higher chiral differential over the complex numbers. In additive local coordinates, let \(f\) be an elliptic three-point kernel, and let \(f_{ij,k}\) be its Laurent coefficient of \((t_i-t_j)^k\) along the indicated diagonal. The three-input map has the form

\[
\begin{aligned}
d_2(a\otimes b\otimes c;f)
={}&\sum_k(a\otimes b_kc;f_{23,k})\\
&-\sum_k(b\otimes a_kc;f_{13,k})\\
&-\sum_k(a_kb\otimes c;f_{12,k}).
\end{aligned}
\tag{10}
\]

The one-input-collision differential \(d_1\) takes the corresponding residue of the vertex product. Translation relations and the interchange of the first two labels are imposed on chains. Borcherds identity proves \(d_1d_2=0\). [Van Ekeren–Heluani, §5, equation (5.3) and Lemma 5.2](https://arxiv.org/html/2103.06322v1#S5)

This is a genuine Jacobi syzygy involving arbitrary fields. It is stronger chain data than the two-term ordinary circle map. Nevertheless it does not repair the existing normalized trace cochain:

\[
\boxed{
\left(\frac{t_n}{12}\circ d_1\right)d_2=0
}
\tag{11}
\]

already follows from \(d_1d_2=0\), whether or not \(t_n d_1/12\) is integral. Thus satisfying all these degree-two Jacobi relations cannot by itself establish the missing integrality. This observation does not require a collapse of higher chiral homology.

The characteristic-zero formula (10) is not being asserted as a complete integral chiral model at two or three. In particular, an additive exponential coordinate change cannot be declared integral merely from the integral multiplicative Ward kernel. An integral model of the full complex must specify its coordinate and translation relations.

## The derived gluing object now exists

Nafcha's September 2026 constructions supply the actual higher algebra that controls nodal gluing. For the universal factorization algebra \(\mathcal A_V\), there is a derived nonunital associative chiral Zhu algebra

\[
\mathfrak Z_{\mathcal A_V}^{0}.
\]

Self-gluing a two-pointed normalization is computed by Hochschild homology with its specified punctured-normalization bimodule:

\[
\boxed{
\int_{X/(x_1\sim x_2)}\mathcal A_V
\simeq
HH_\bullet\!\left(
\mathfrak Z_{\mathcal A_V}^{0},
\int_{X\setminus\{x_1,x_2\}}\mathcal A_V
\right).
}
\tag{12}
\]

The theorem uses a geometric bar construction from semistable modifications. Any other marked punctures in (12) are retained on both sides. The required stable marked setting has \(2g+r-2>0\); the marked genus-one case fits that setting, with the theorem's puncture and bimodule coefficients retained. The construction is over an algebraically closed field of characteristic zero. [Nafcha I, Theorems 5.9 and 5.11](https://arxiv.org/html/2603.30037v3#S5.SS2)

The zeroth homology is identified separately:

\[
\boxed{
H_0(\mathfrak Z_{\mathcal A_V}^{0})
\cong A(V)=\mathbb C.
}
\tag{13}
\]

The source leaves general higher-homology vanishing open; its explicit vanishing calculation is for the unit VOA. Thus (13) does not identify the derived algebra with \(\mathbb C\). [Nafcha II, Theorem 4.11 and the introduction](https://arxiv.org/html/2606.13986v2)

The new input is the derived algebra and its actual sewing bar construction. Replacing it by ordinary Zhu's algebra would discard uncomputed higher information. Neither the earlier nonzero translation-Koszul group nor (12) proves that higher chiral homology is nonzero for a target; there is simply no justified collapse supplied by these results.

The papers give no prime-two or prime-three integral extension of (12). A graded integral VOA model is not itself a construction of the required integral derived pushforward, its base change, or a bounded perfect sewing complex.

## The cyclic enhancement has an additional obstruction

Formula (12) has a specified bimodule coefficient. Hochschild chains with a general bimodule do not automatically have cyclic rotation, and therefore do not automatically carry a Connes operator \(B\). A negative-cyclic construction must first give a cyclic enhancement compatible with that actual bimodule. Identifying only its zeroth homology is insufficient.

Suppose such an integral mixed complex has in fact been constructed, with

\[
b^2=B^2=bB+Bb=0.
\tag{14}
\]

If its conformal class has an integral torsion presentation \(bc=D\omega\), a negative-cyclic lift

\[
\widetilde\omega=\omega+u a_2+u^2a_4+\cdots,
\qquad (b+uB)\widetilde\omega=0
\]

must satisfy

\[
ba_2=-B\omega.
\]

Consequently the first new obstruction is the specific class

\[
\boxed{[B\omega]\in H_1(C,b).}
\tag{15}
\]

It is annihilated by \(D\), because

\[
b(Bc)=-D B\omega.
\tag{16}
\]

This obstruction is invisible after inverting \(D\). In particular, a rational rank-one calculation would not establish its integral vanishing.

The implication is strict even for a finite free mixed complex. Over a DVR take

\[
\begin{aligned}
C_0&=A\mathbf1\oplus A\omega,\\
C_1&=Ac\oplus Az,\qquad C_2=Ay,\\
bc&=D\omega,\qquad by=Dz,\\
B\omega&=z,\qquad Bc=-y,
\end{aligned}
\tag{17}
\]

and all other differentials zero. Direct substitution gives (14). Its homology is

\[
H_0=A\mathbf1\oplus(A/D)\omega,\qquad
H_1=(A/D)z,\qquad H_2=0.
\]

Over the fraction field it is exactly the vacuum line, yet \(B[\omega]=[z]\ne0\) when \(D\) is not a unit. This is a countermodel to an abstract mixed-complex inference, not a VOA or an assertion about the actual class in (15).

Even vanishing of (15) would begin, rather than finish, the required construction. Higher lift obstructions and the arithmetic normalization of the pairing would remain. No Connes operator on an integral version of (12), or calculation of its conformal class (15), is claimed here.

## The integral cochain still to select

There is a precise algebraic location for the remaining choice. For an integral complex

\[
C_2\longrightarrow C_1\xrightarrow{d_1}C_0
\]

with projective \(C_0\), put \(H_0=C_0/\operatorname{im}d_1\). Integral cochains that vanish on every degree-one cycle, modulo integral coboundaries, satisfy

\[
\boxed{
\frac{\{f:C_1\to A:\ f(\ker d_1)=0\}}
{d_1^*\operatorname{Hom}_A(C_0,A)}
\cong\operatorname{Ext}^1_A(H_0,A).
}
\tag{18}
\]

Indeed, such an \(f\) factors uniquely through \(\operatorname{im}d_1\), and applying \(\operatorname{Hom}_A(-,A)\) to

\[
0\longrightarrow\operatorname{im}d_1
\longrightarrow C_0\longrightarrow H_0\longrightarrow0
\]

gives (18). The projectivity of \(C_0\) removes its \(\operatorname{Ext}^1\) term.

For a torsion class represented by \(d_1c=D\omega\), the associated linking value is

\[
\lambda_f([\omega])=\frac{f(c)}{D}\pmod A.
\tag{19}
\]

The higher differential can help prove that a proposed \(f\) has the required zero periods. It does not select a class of (18), or identify (19) with \(nd_n/12\), merely from the relation \(d_1d_2=0\). Equation (18) is the location of an extra integral OPE construction, not that construction itself.

The ordinary-circle and native integral Zhu presentations must still be distinguished. Adding divided-translation relations with identically zero physical zero modes leaves the earlier boundary-trace ambiguity unchanged, but can change \(H_0\) and hence (18). The source boundary recorded in [the native higher-Zhu analysis](higher-zhu-relative-trace.md) is retained.

## Remaining construction

The global genus-one comparison now has a fixed unit factor, and its contribution divided by twelve is integral. The cusp factor and the actual vacuum/insertion section retain the target phase. The higher sewing problem can now be posed on a specific derived chiral Zhu algebra and its geometric bar construction, rather than an assumed ordinary-Zhu replacement.

The next substantive step is an integral cyclic or derived pairing on that object, compatible with its actual coefficient bimodule, whose conformal linking value is \(nd_n/12\). The first cyclic lifting obstruction is (15); the integral cochain, if constructed, must occupy the class described by (18) with the required normalization. Neither its existence nor the desired vanishing is established. The universal Lin–Pei proposition remains unresolved.

The subsequent [integral cyclic comparison](integral-derived-sewing.md) constructs an actual mode-plus-finitary mixed complex and kills the first cyclic-lift obstruction for the selected operator \(L_0P_n\). Its Chern cycle is finite through degree four modulo twelve and retains the selected trace. This is a comparison object, not a computation of \([B\omega]\) in the native derived chiral algebra. The same note gives an integral Hasse-translation bar and its first unary comparison defects. The [plumbing insertion](relative-sewing-insertion.md) separately repairs the local Ward failure using a smoothing derivative; extending it to a proper global connection remains additional.
