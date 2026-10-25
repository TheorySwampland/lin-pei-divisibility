# The old return and the sewing Euler Bockstein

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full and the latest [status](status.md) consulted. Differentiating actual torus rotation supplies the old-state stress counterterm constructed in [the torus stress calculation](torus-stress-counterterm.md). Its two contributions cancel exactly as a differentiated trace identity. This note determines what that cancellation requires of the original relative source and coefficient group.

The selected half-valued one-form is not an Euler derivative with half-valued coefficients. It becomes a derivative after adjoining the specific quarter-valued trace of the actual old return. Its class is the connecting Bockstein of that coefficient extension. Thus the stress counterterm is a genuine physical operation, but a native comparison must place its quarter-valued source component, with its degree and old-state relation, before treating the identity as arithmetic cancellation.

## The actual old return

Retain odd \(n\ge3\), \(P=A_n\), \(S=(n/12)B\), and \(\nu=n/12\). Let \(\mu\) be a generator of the normalized-pairing conductor

\[
\{\mu\in R:\mu P^*\subseteq j_S(P)\}.
\tag{1}
\]

In the unimodular case take \(\mu=1\). The [exterior calculation](exterior-energy-transgression.md) gives actual maps between

\[
L=R(\omega\otimes\omega),\quad H|_L=4,
\qquad
F=\operatorname{Alt}(P\otimes P),\quad H|_F=2n.
\tag{2}
\]

For an actual state label with critical operator \(X\), write

\[
r_X=\mu^2c_2(X),\qquad \Delta=2n-4.
\tag{3}
\]

The ordered physical return has trace \(r_X\) on \(L\). The same formulas on a proper unimodular summand concern that summand, and do not identify its rank with the full critical rank.

With \(C_{ij}\) the actual creation maps and \(R_{ij}\) the actual reverse maps with \(\bigwedge^2X\) inserted, torus cyclicity gives

\[
\operatorname{Tr}\left(q^H\sum C_{ij}R_{ij}\right)
=q^\Delta
\operatorname{Tr}\left(q^H\sum R_{ij}C_{ij}\right).
\tag{4}
\]

Through grade \(2n\), the right return has trace \(r_Xq^4\). The genuine stress word is

\[
W_X=\sum_{i<j}R_{ij}[H,C_{ij}],
\qquad
W_X=\Delta r_Xe_L
\quad\text{on the retained finite channel.}
\tag{5}
\]

Here \(H\) is the actual total stress zero mode. Equation (5) uses \([H,C_{ij}]=\Delta C_{ij}\), so it is an actual mode/OPE insertion, with no divided state introduced. The child calculation retains its fused stress face and distinguishes old-grade support from membership in the original \(I\)-labelled old-current source.

Differentiating (4) produces the precise counterterm \(-q^\Delta W_X\). In normalized traces, the energy contribution and the counterterm each have the selected value

\[
\frac{\Delta}{12}r_X
=2\nu r_X\pmod R.
\tag{6}
\]

The difference is \(-r_X/3\), which is integral. This numerical cancellation is established. The following calculation identifies the coefficient and source requirement for using it in the original relative problem.

## The logarithmic sewing complex

Set

\[
\mathsf T_2=(\tfrac12R)/R,\qquad
\mathsf T_4=(\tfrac14R)/R=(\tfrac1{12}R)/R.
\tag{7}
\]

The last equality uses that three is a unit in the dyadic DVR. Let \(D=q\partial_q\) and let \(\eta\) denote the formal logarithmic one-form \(d\log q\). For either coefficient module, use the logarithmic complex

\[
\mathscr E(\mathsf T_j):
\qquad
\mathsf T_j[[q]]
\xrightarrow{\ D\ }
\mathsf T_j[[q]]\,\eta,
\tag{8}
\]

in cohomological degrees zero and one. This is defined over the formal disc: \(D(q^a)=a q^a\), and the logarithmic symbol does not require inverting \(q\). Everything also holds at finite sewing order \(q^N=0\), with \(N>2n\).

This is the coefficient complex of the additional sewing Euler direction. The already constructed [absolute marked-parameter connection](absolute-marked-parameter.md#base-and-grading-convention) fixes the sewing parameter. It does not supply (8) as a native old-source operation merely because it supplies a \(dt\)-direction.

The raw fractional trace of the transported old return is

\[
\boxed{
\gamma_X=\frac{r_X}{12}q^{2n}\in\mathsf T_4[[q]].
}
\tag{9}
\]

This is the trace of the actual integral return with its prescribed fractional scalar normalization, rather than a claim that the divided state \(r_Xe_L/12\) belongs to the state lattice. Direct differentiation gives

\[
\boxed{
D\gamma_X\,\eta
=\frac{2n\,r_X}{12}q^{2n}\eta
=2\nu r_Xq^{2n}\eta
=:\phi_X.
}
\tag{10}
\]

The form \(\phi_X\) has coefficients in \(\mathsf T_2\). It is the selected quadratic energy form. On the full unimodular channel with \(X=T=\mathcal K_n^\circ\) and even critical rank \(d\), its coefficient is \(\nu d\bmod R\).

## Exactness requires the quarter-valued primitive

Every element of \(\mathsf T_2\) is annihilated by two. Therefore \(D\) acts as zero on the entire degree-\(2n\) coefficient of \(\mathsf T_2[[q]]\). Coefficients at other powers of \(q\) cannot contribute to that degree. Hence

\[
\boxed{
[\phi_X]=0\text{ in }H^1\mathscr E(\mathsf T_2)
\quad\Longleftrightarrow\quad
2\nu r_X=0\text{ in }\mathsf T_2
\quad\Longleftrightarrow\quad r_X\in2R.
}
\tag{11}
\]

This applies to arbitrary supplied dyadic DVRs. The quotient \(R/2R\) need not be a field. No residue-field diagonalization is used.

In \(\mathsf T_4\), equation (9) is an explicit primitive, so the image of this class in \(H^1\mathscr E(\mathsf T_4)\) is zero. If \(r_X\notin2R\), then \(\gamma_X\) has exact additive order four. A half-valued primitive cannot replace it.

The coefficient extension

\[
0\longrightarrow\mathsf T_2
\longrightarrow\mathsf T_4
\xrightarrow{\ 2\ }\mathsf T_2
\longrightarrow0
\tag{12}
\]

gives an exact sequence of the complexes (8). The doubled old trace

\[
u_X=2\gamma_X=\frac{r_X}{6}q^{2n}\in\mathsf T_2[[q]]
\tag{13}
\]

is horizontal because \(Du_X=2\phi_X=0\). Lifting it by the actual quarter trace (9) gives

\[
\boxed{\beta_{\rm Euler}([u_X])=[\phi_X].}
\tag{14}
\]

At the coefficient \(q^{2n}\), the connecting map is multiplication by the odd unit \(n\): if \(2\gamma=u\), then \(D\gamma=2n\gamma=nu\). Thus this connecting map is an isomorphism on the selected half-valued coefficient.

Equation (14) identifies the residual phase with an arithmetic Bockstein attached to the actual old return and the actual sewing energy. It does not depend on fixing one lift of a central operator. The obstruction concerns the permitted coefficient group and source normalization.

## The crossed contraction is retained

For general actual state operators \(X,Y\), the exterior polarization is integral:

\[
r_{X+Y}-r_X-r_Y
=\mu^2\bigl(\operatorname{Tr}X\operatorname{Tr}Y-\operatorname{Tr}(XY)\bigr).
\tag{15}
\]

The quarter-valued primitives (9) have precisely this polarization divided by twelve. Differentiating gives

\[
\phi_{X+Y}-\phi_X-\phi_Y
=2\nu\mu^2
\bigl(\operatorname{Tr}X\operatorname{Tr}Y-\operatorname{Tr}(XY)\bigr)
q^{2n}\eta.
\tag{16}
\]

For trace-even labels, its class is

\[
\boxed{
2\nu\mu^2\operatorname{Tr}(XY)\,q^{2n}\eta.
}
\tag{17}
\]

The trace-product term becomes integral and the sign disappears in \(\mathsf T_2\). The stress counterterm therefore supplies the full quadratic correction, including its crossed OPE contraction. Replacing it by an additive scalar counterterm would not retain (17).

For a nonunimodular pairing, the exact factor \(\mu^2\) remains in (9)–(17). If it makes \(r_X\in2R\), this channel has already lost the selected half-phase. If it does not, the Euler obstruction remains nonzero even though \(\mu\) may be a nonunit in a ramified DVR.

## The old-source stability test

On the old return line, the actual sewing connection from the twisted-bar calculation restricts to

\[
\nabla_{\rm old}(f(q)e_L)=(Df+4f)e_L.
\tag{18}
\]

The raw old trace is \(q^4/12\), while the energy trace \(4q^4/12=q^4/3\) is integral. For a fixed actual return coefficient \(r\), its fractional connection value is consequently

\[
\frac{r q^4}{12}(Df+4f)
=\frac{r q^4}{12}Df\pmod{R[[q]]}.
\tag{19}
\]

Thus the exact condition for killing this old component while preserving the stated normalized connection trace is

\[
\boxed{r\,Df\in12R[[q]]=4R[[q]].}
\tag{20}
\]

For unit return trace \(r=1\), the largest scalar subring satisfying this condition is

\[
\begin{aligned}
\mathscr S_{\rm hor}
&=\{f\in R[[q]]:Df\in4R[[q]]\}\\
&=\boxed{R[[q^4]]+2q^2R[[q^4]]+4qR[[q]].}
\end{aligned}
\tag{21}
\]

Indeed, writing \(f=\sum_a f_aq^a\), the condition is \(a f_a\in4R\). Coefficients at odd \(a\) must lie in \(4R\); at \(a\equiv2\pmod4\) they must lie in \(2R\); at \(4\mid a\) they are unrestricted. These statements concern the ideals \(2R,4R\) and remain exact under ramification.

The required transport is \(f=q^\Delta\), where \(\Delta=2(n-2)\) has exactly one factor of two. For the actual selected coefficient, (20) becomes

\[
\boxed{
r_XD(q^\Delta)\in4R[[q]]
\quad\Longleftrightarrow\quad r_X\in2R
\quad\Longleftrightarrow\quad\phi_X=0.
}
\tag{22}
\]

So the old corner is killed by the original energy trace on constant coefficients, but its required transported return is not automatically killed by the connection trace. This is the exact missing compatibility, rather than absence of a stress word.

For an actual old trace ideal \(\mathfrak t\subseteq R\), replace (21) by
\(\{f:(Df)\mathfrak t\subseteq12R[[q]]\}\). This formulation retains arbitrary channel conductors. It is a criterion for the displayed ordinary old-source quotient, not a claim that every possible derived relative source must satisfy a stronger scalar restriction. A relative cochain with a genuine old-source component can retain the quarter period instead; its native construction and relation compatibility are then additional data.

## The original vacuum and source resolution

The original vacuum return is not changed. With \(\kappa=12n\), the actual creation/opposite-contraction pair contributes \(\kappa^2\), so its raw primitive is

\[
\gamma_{X,\rm vac}
=\frac{\kappa^2r_X}{12}q^{2n}.
\tag{23}
\]

It is integral. Its Euler derivative and Bockstein are consequently zero. This is exactly the loss from the nonunit original evaluator; it is not a coefficient-one cancellation of (10). Alternating same-lattice rows add the separate factor two already retained in the exterior calculation.

The original [finite colored source resolution](physical-colored-source-resolution.md#every-relation-of-the-finite-collision-diagram-has-a-free-lift) also contains higher-order torsion. In its notation,

\[
H_2(\mathcal K_m)\cong R/m^2R\,[\Gamma],
\qquad [Z]=-m[\Gamma],
\tag{24}
\]

with the prescribed selected period on \(\Gamma\). The presence of order four, or a larger two-power order, does not by itself place (9) there.

This can be seen even on scalar coefficients. Suppose the required selected period is
\(\varphi_X=2\nu r_X=2n(r_X/12)\), and let \(\bar\gamma_X=r_X/12\in\mathsf T_4\). An \(R\)-linear identification sending \(\Gamma\) into the cyclic module generated by \(\bar\gamma_X\), while retaining the selected period under its displayed evaluation, must send

\[
\Gamma\longmapsto a\bar\gamma_X,
\qquad
(a-2n)\bar\gamma_X=0.
\tag{25}
\]

If \(\varphi_X\ne0\), then \(r_X\notin2R\), and the annihilator of \(\bar\gamma_X\) is contained in \(2R\). Thus \(a\in2R\), and the image of \(\Gamma\) lies in the half-valued subgroup. It cannot generate the required quarter primitive. In the unit residual case, (25) is simply \(a\equiv2n\equiv2\pmod4\).

For even \(m\), this map sends the connecting class \(Z=-m\Gamma\) to zero, consistent with its prescribed half-valued period. Choosing an odd coefficient to reach the quarter primitive instead changes the selected value of \(\Gamma\). This excludes identification by torsion order alone. It does not exclude a genuine graded chain comparison with further old-state components; such a map must retain (24), its source degree, the actual \(C\to U\) lift relations, and the old-current inclusion.

In particular, the quarter primitive in (9) is a degree-zero coefficient of an added sewing-direction complex, whereas the established selected source has its fixed degree-two placement. No equality of these objects or shift of that source degree is inferred here.

## The remaining native operation

The old stress counterterm is real: it is the actual insertion (5), and the differentiated trace identity cancels its two displayed contributions. What remains is no longer an unspecified scalar correction. It is the placement of the quarter-valued old return (9) in the original native source, together with the sewing-direction differential, the retained fused face, and the prescribed secondary period.

With only the original half-valued coefficients, the selected Euler form is nonzero exactly when the selected arithmetic phase is nonzero. With quarter-valued coefficients it has the explicit primitive (9), but the source compatibility becomes (20)–(25). Returning to the original vacuum clears that primitive by its actual nonunit factor and therefore supplies no unit-normalized cancellation.

No old-state membership theorem, global sewing connection on the original native relative complex, or Lin–Pei divisibility conclusion is asserted. The calculation identifies the exact additional operation needed to turn the actual stress counterterm into a normalization-preserving arithmetic relation.
