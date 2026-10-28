# Chiral Frobenius at the integral node

Research date: 2026-10-28. On each retained formal current chart, the full Hasse current source has an explicit inverse-Cartier map modulo three, compatible with the actual vertex brackets, residue action, and complete opposite node frame. It induces a map of the corresponding current Chevalley–Eilenberg complexes. The original functional-dual propagator has the expected \(q\mapsto q^3\) comparison, with the physical vacuum shift retained.

These operations extend beyond an integer-character congruence. They still transport a literal holomorphic state row with its cubed clearing scalar and its complete mode contacts. They do not supply an integral extension of the primal node evaluator to the marked dual/logarithmic insertion. In particular, the nonflat node comparison and the central Bockstein from the preceding batch remain. The universal ternary statement is unresolved.

The entry was reread in full. This note accepts the [full coordinate model](integral-coordinate-action.md), [integral primal current evaluator](integral-chiral-evaluation.md), [literal holomorphic source](holomorphic-trace-source.md), and [conformal transgression](ternary-conformal-transgression.md) as inputs. The new derivations are author work, without an independent-review claim.

## Actual current map

Let \(R\) be the local arithmetic DVR over three, \(A=R/3R\), and \(S\) the full-coordinate conformal seed. The ring \(A\) may be nonreduced. Write

\[
U=S^{\otimes3},\qquad
\mathcal T=\widehat H^0(C_3,U),\qquad
\Gamma(a)=[a^{\otimes3}].
\tag{1}
\]

The Tate vertex algebra retains its original field variable and its tripled grading in this section. Its actual products and divided translations satisfy

\[
\Gamma(a)_{3j+2}\Gamma(b)=\Gamma(a_jb),
\qquad
\Gamma(a)_r\Gamma(b)=0\quad(r\not\equiv2\pmod3),
\tag{2}
\]

\[
T_{\mathcal T}^{[r]}\Gamma(a)=
\begin{cases}
\Gamma(T_S^{[i]}a),&r=3i,\\
0,&3\nmid r.
\end{cases}
\tag{3}
\]

Use the actual Hasse-current presentation from [the integral current construction](integral-hasse-residue.md). On local one-form labels its bracket is

\[
[a\otimes F(z)\,dz,\ b\otimes G(z)\,dz]
=\sum_{j\ge0}(a_jb)\otimes G(z)\partial_z^{[j]}F(z)\,dz.
\tag{4}
\]

Only finitely many state products occur on any fixed input pair. Its relation module retains every positive Hasse translation

\[
\sum_{i=0}^rT^{[i]}a\otimes
\partial_z^{[r-i]}F(z)\,dz,\qquad r>0.
\tag{5}
\]

Define the inverse-Cartier current map by

\[
\boxed{
\mathscr C^{-1}\bigl(a\otimes F(z)\,dz\bigr)
=\Gamma(a)\otimes z^2F(z)^3\,dz.
}
\tag{6}
\]

It is additive and Frobenius-semilinear in the full current label, so it becomes linear after relative Frobenius base change over \(A\). No inverse Frobenius or flatness of Frobenius is used.

The key Hasse identities, valid also for Laurent powers, are

\[
\partial_z^{[3j+2]}\bigl(z^2F^3\bigr)
=\bigl(\partial_z^{[j]}F\bigr)^3,
\qquad
\partial_z^{[3j]}\bigl(z^2F^3\bigr)
=z^2\bigl(\partial_z^{[j]}F\bigr)^3.
\tag{7}
\]

They follow coefficientwise from the binomial identities modulo three. Equations (2), (4), and the first identity in (7) give

\[
\boxed{
[\mathscr C^{-1}(a\otimes F\,dz),
\mathscr C^{-1}(b\otimes G\,dz)]
=\mathscr C^{-1}([a\otimes F\,dz,b\otimes G\,dz]).
}
\tag{8}
\]

The second identity in (7), together with (3), sends (5) to the target relation with Hasse index \(3r\). Thus (6) descends through the full original Hasse relation module.

The actual residue action also commutes:

\[
\boxed{
\operatorname{Res}_z z^2F(z)^3
Y_{\mathcal T}(\Gamma(a),z)\Gamma(b)\,dz
=\Gamma\!\left(
\operatorname{Res}_z F(z)Y_S(a,z)b\,dz
\right).
}
\tag{9}
\]

Every term in this formula is a genuine mode operation. In particular, (6)–(9) give a map of Lie algebra/module pairs and hence a map of their ordinary current Chevalley–Eilenberg complexes.

On a Laurent current chart the map is an isomorphism after Frobenius base change and mode reindexing. Ordinary translation on \(\mathcal T\) is zero, so the first Hasse relation kills every form mode \(z^r\,dz\) with \(r\not\equiv2\pmod3\). On the remaining modes \(z^{3m+2}\,dz\), precisely the Hasse relations with index divisible by three survive, and (7) identifies them with the original relations. This uses right exactness of base change on the relation presentation, not flatness of Frobenius.

The construction does not identify this complex with the entire geometric chiral factorization complex or identify current formation with the derived Tate functor.

## Coordinate and node normalization

For the scalar one-form part, the coordinate discrepancy has an explicit integral divided primitive. If

\[
f(z)=\sum_{i\ge1}a_i z^i,
\qquad
\chi_f(z)=\frac{f(z)^3-\sum_i a_i^3z^{3i}}{3},
\tag{10}
\]

then \(\chi_f\) has integral universal coefficients: all mixed cubic terms occur with coefficients divisible by three. Differentiation gives, modulo three,

\[
f(z)^2f'(z)-z^2f'(z)^3=\chi_f'(z).
\tag{11}
\]

Therefore the two scalar inverse-Cartier representatives obtained before and after changing coordinate differ by an exact form. Multiplication by any cubed coefficient leaves that difference exact. In the Tate state coefficient the ordinary translation is zero by (3), so this is an actual first Hasse current relation. The full state coordinate coaction is Frobenius-semilinear; its matrix coefficients obey the same calculation. Thus this comparison retains the coordinate homotopy rather than treating inverse Cartier as ordinary differential pullback.

The resulting target is the current sheaf formed from the degree-zero Tate state sheaf, expressed on \(E_q\) in the old variable and on \(E_{q^3}\) after compression. A canonical invariant integral **global** current representative in the original \(\mathfrak l_N(S^{\otimes3})\) is not asserted. Taking global sections, current quotients, and Tate cohomology introduces comparison data that the local formula alone does not remove.

On the normalization torus, put \(X=x^3\). The dualizing Cartier trace is explicitly

\[
\boxed{
\mathscr C_3(x^r\,d\log x)=
\begin{cases}
X^{r/3}\,d\log X,&3\mid r,\\
0,&3\nmid r.
\end{cases}}
\tag{12}
\]

This is integral collective residue. On \(R[X,X^{-1}]\subset R[x,x^{-1}]\), it is the dualizing trace represented by the coefficient-of-\(x^2\) functional in the basis \(1,x,x^2\). It is not the ordinary module trace divided by three on arbitrary sections.

The actual node has \(xy=q\), while \(X=x^3\), \(Y=y^3\), \(Q=q^3\) satisfy \(XY=Q\). The seed frame for \(a\in S_h\) is

\[
\left(
ax^h,\quad
(-1)^h\sum_{j\ge0}L_1^{[j]}a\,y^{h-j}
\right).
\tag{13}
\]

On its cubic Tate diagonal, only divided indices \(3j\) survive. Consequently its complete compressed frame is

\[
\boxed{
\left(
\Gamma(a)X^h,\quad
(-1)^h\sum_{j\ge0}\Gamma(L_1^{[j]}a)\,Y^{h-j}
\right).
}
\tag{14}
\]

This is exactly the Frobenius base change of (13), including every adjoint correction. The logarithmic inverse-Cartier representative sends \(d\log X\) to \(d\log x\); ordinary pullback instead sends it to \(3\,d\log x\). Their distinction is essential at three.

The map on the normalization torus is finite flat. Its extension across the node over the fixed base is not flat in general:

\[
R[[q,X,Y]]/(XY-q^3)
\longrightarrow R[[q,x,y]]/(xy-q).
\tag{15}
\]

The source module on the right needs the five generators \(1,x,x^2,y,y^2\) at the closed node, although its generic degree is three. Thus (12)–(14) do not authorize replacing the whole node comparison by a flat three-sheeted cover. The corresponding derived comparison data must remain.

## Primal evaluator comparison

Write

\[
P(q)=\operatorname{Tr}_S q^{L_0},
\qquad
\pi_S(a;q)=P(q)^{-1}\operatorname{Tr}_S(o(a)q^{L_0}).
\tag{16}
\]

The [integral node evaluator](integral-chiral-evaluation.md) is defined on the full primal current source, has vacuum value one, and has exactly torsion kernel after taking the actual holomorphic coinvariant.

For an original seed state \(a\), tensor trace gives the exact identity

\[
\boxed{
\pi_U(a^{\otimes3};q)=\pi_S(a;q)^3.
}
\tag{17}
\]

Indeed, in the tensor zero-mode trace every individual energy shift must vanish, so the three factors are the original zero-mode traces. The denominator is \(P_U(q)=P(q)^3\). The same statement holds linearly for a state-valued finite \(q\)-jet before cubing it.

The evaluator is cyclically invariant, so a norm has value three times an integral series. Equation (17) therefore descends modulo three to the Frobenius evaluator on the Tate diagonal. If \(f(q)=\sum_m f_mq^m\), this comparison is

\[
f(q)^3=\sum_m f_m^3q^{3m}
\quad\text{in }A[[q]].
\tag{18}
\]

The target is the coefficient-Frobenius-twisted series on \(Q=q^3\), not an unstated equality \(f(q)^3=f(q^3)\) for arbitrary coefficients in \(A\). For rational integer coefficients these agree modulo three.

The [node Frobenius calculation](ternary-node-frobenius.md) supplies the corresponding canonical functional-dual propagator and full insertion trace. It retains the physical normalization \(q^{-3n}=Q^{-n}\), so no vacuum shift is dropped in (17).

## The literal holomorphic elliptic row

Let the original state row be (3) of the preceding note,

\[
\alpha\omega=\sum_i u_i\circ v_i.
\tag{19}
\]

Use the integral global Tate function

\[
X(x,q)=\frac{x}{(1-x)^2}
+\sum_{m\ge1}q^m\sum_{r\mid m}r(x^r+x^{-r}-2)
\]

in the actual current residue. It gives the literal state-valued relation

\[
\boxed{
W_\alpha(q)=\sum_i\mathcal R_X(u_i,v_i;q)
=\alpha\omega+\sum_{m\ge1}q^m w_m,
\qquad
\pi_S(W_\alpha(q);q)=0.
}
\tag{20}
\]

All \(w_m\) are original seed states. For \(\operatorname{wt}u_i=h_i\), their finite singular-product formula is

\[
\begin{aligned}
w_m=\sum_i\sum_{r\mid m}r\sum_{j\ge0}
\biggl(
&\binom{h_i+r-1}{j}
+\binom{h_i-r-1}{j}\\
&-2\binom{h_i-1}{j}
\biggr)(u_i)_jv_i.
\end{aligned}
\tag{21}
\]

The \(j\)-sum truncates by the actual OPE. Equation (20) uses holomorphicity through the literal state witness (19), then uses the full global current evaluator. It is not inferred from a finite vacuum-grade recursion.

Cubing this entire row before projection gives

\[
W_\alpha(q)^{\otimes3}
=\alpha^3\omega^{\otimes3}
+\sum_{m\ge1}q^{3m}w_m^{\otimes3}
+N\Pi_\alpha(q),
\tag{22}
\]

where \(\Pi_\alpha\) is the finite-per-jet mixed-orbit primitive from [the cubic source homotopy](ternary-conformal-transgression.md#cubic-homotopy-of-the-complete-mode-recursion). Applying the exact primal evaluator, rather than dropping the norm first, gives

\[
\boxed{
\alpha^3\pi_U(\omega^{\otimes3};q)
+\sum_{m\ge1}q^{3m}\pi_U(w_m^{\otimes3};q)
=-3\pi_U(\Pi_\alpha(q);q).
}
\tag{23}
\]

Thus the divided Frobenius comparison has a specified integral right side. It keeps the clearing scalar, every global \(q\)-correction, and the norm primitive. Modulo three it is the current Cartier image of the original row. It does not cancel \(\alpha\) or assert that the norm primitive has zero divided evaluation.

The actual higher-pole circle, complete Ward polarization, and central Bockstein already constructed in [the conformal transgression](ternary-conformal-transgression.md) are the local restrictions of any stronger comparison. They are not replaced by the scalar identity (18).

## Remaining source extension

The construction so far gives a genuine current/action and primal evaluator comparison. Two distinct steps remain before it can act on the marked target.

* One must compare the current complex of the Tate vertex algebra with the Tate construction on the **full** derived node coinvariant, keeping the nonflat node data and all higher cyclic coherences.
* The resulting comparison must extend to the original invariant-form dual/logarithmic insertion. The primal source does not contain \(e=\omega/12\) as a vertex-algebra generator, and the current-invariant functional of that dual insertion takes values in the explicitly computed fractional trace module.

The existing dual value is

\[
\pi_S(e;q)=\frac1{12}\frac{qP'(q)}{P(q)},
\qquad
[q^n]\operatorname{Tr}_S(o(e)q^{L_0})
=\frac{nD}{12}.
\tag{24}
\]

The ordinary/current Frobenius comparisons above are all compatible with a nonintegral value in (24). A new marked homotopy must use the full holomorphic source to control that extension; integer-character Witt congruences alone do not do so.

## Local normal-product collision

The external tensor operation on the full derived source is constructed in [the cyclotomic comparison](chiral-cyclotomic-comparison.md). On a current generator it uses the product of three separate sheet currents. The inverse-Cartier current instead uses one current of the composite state. Their exact local comparison can be written before any cyclic quotient.

Let \(a_i\) denote \(a\) on sheet \(i\), and let \(F(z)\) be a retained Laurent current coefficient. The separate-sheet fields commute and have no mutual singular OPE. Their normal product is the literal state

\[
a_1{}_{-1}a_2{}_{-1}a_3=a^{\otimes3}.
\tag{25}
\]

Put

\[
B(z)=F(z)Y_S(a,z)=\sum_rB_rz^r,\qquad
X_i=\operatorname{Res}_zF(z)Y_U(a_i,z)\,dz.
\]

The actual composite-state current acts by

\[
J_{\mathrm{IC}}
=\operatorname{Res}_z z^2F(z)^3
Y_U(a^{\otimes3},z)\,dz
=\sum_{r+s+t=-3}B_r^{(1)}B_s^{(2)}B_t^{(3)}.
\tag{26}
\]

The only constant cyclic orbit in this sum has \(r=s=t=-1\), and it is \(X_1X_2X_3\). Hence

\[
\boxed{
J_{\mathrm{IC}}-X_1X_2X_3
=N\mathcal Q_{a,F}
}
\tag{27}
\]

as actual operators, where \(\mathcal Q_{a,F}\) sums one representative from every nonconstant cyclic orbit of mode triples in (26). All modes are retained. On every fixed state and fixed finite node jet, the required coefficient sums are finite by the original truncation and grading bounds.

Equation (27) is not yet an equality in the abstract enveloping algebra of the current Lie algebra. That algebra does not impose the normal-product identity (25). Its missing relation has an explicit local chiral collision source.

Use the sphere differential convention of [the actual collision calculation](griess-cycle-period.md#a-literal-chiral-collision-primitive). For arbitrary seed states \(a,b\), a homogeneous literal dual \(\varphi\), a state \(v\), and an integer \(m\), set

\[
\mathcal B_m(a,b;\varphi,v)
=\frac{z_2^m}{z_1-z_2}\,
a\otimes b\otimes\varphi\otimes v.
\tag{28}
\]

The complete local residue differential is

\[
\boxed{
\begin{aligned}
d_2\mathcal B_m
={}&-z^m(a_{-1}b)\otimes\varphi\otimes v\\
&+\sum_{j\ge0}z^{m-j-1}b\otimes\varphi\otimes a_jv\\
&+\sum_{j\ge0}z^{m+j}b\otimes(\varphi\circ a_{-j-1})\otimes v\\
&+\sum_{j\ge0}z^{-j-1}a\otimes\varphi\otimes b_{m+j}v\\
&+\sum_{j\ge0}z^ja\otimes(\varphi\circ b_{m-j-1})\otimes v.
\end{aligned}}
\tag{29}
\]

The first term is the residue at \(z_1=z_2\). The four other rows are the two zero and two infinity endpoints, obtained by the two geometric expansions of \(1/(z_1-z_2)\). Each sum truncates on the actual homogeneous state and dual functional. This is a literal integral source identity, using the original state–dual pairing.

Applying (29) first to two separate-sheet fields and then to their normal product and the third field supplies the local two-stage collision in (25)–(27). No inverse to three or perfect VOA pairing occurs. The three cyclic choices of collision tree must still be retained; their scalar kernels satisfy the integral partial-fraction relation

\[
\frac1{(z_1-z_2)(z_2-z_3)}
+\frac1{(z_2-z_3)(z_3-z_1)}
+\frac1{(z_3-z_1)(z_1-z_2)}=0.
\tag{30}
\]

Equation (30) is available for their higher coherence, but it does not authorize discarding the endpoint rows in (29).

## The elliptic collision retains its period

The integral elliptic replacement of the scalar Cauchy kernel is

\[
\mathcal K(t,q)=
-\sum_{r\ge1}\frac{t^r}{1-q^r}
+\sum_{r\ge1}\frac{q^rt^{-r}}{1-q^r}.
\tag{31}
\]

Near the identity, \(\mathcal K(t,0)\,d\log t=dt/(t-1)\), so it has the same local residue as (28). Its exact global period is

\[
\boxed{\mathcal K(qt,q)-\mathcal K(t,q)=-1.}
\tag{32}
\]

Thus the local collision is not promoted to a global elliptic boundary by merely replacing its rational kernel. Crossing the seam retains the constant current term in (32).

For a mode \(A\) of degree \(d\), the original node boundary and physical return are

\[
d_q(A\otimes\varphi\otimes v)
=\varphi\otimes Av-q^d(\varphi\circ A)\otimes v,
\qquad
\rho_q(\varphi\otimes v)=\varphi(q^{L_0-n}v).
\tag{33}
\]

The creator source therefore has the literal boundary

\[
\boxed{d_qh_n=c_n-Dq^nc_0.}
\tag{34}
\]

Its coherent cyclic cube retains the endpoint \(D^3q^{3n}c_0^{\otimes3}\), and the physical shift \(q^{-3n}\) returns it to the constant coefficient. Equations (32)–(34), the four endpoint rows of (29), and the existing conformal Bockstein must all survive a global lift of (27).

The local normal-product collision therefore supplies a genuine source for the current-product comparison defect. Its global elliptic correction, higher cyclic compatibility, and marked dual evaluation remain unproved. An equality of actions modulo norms alone does not replace those data.

## The canonical divided trace keeps the dual residue

The [full node insertion calculation](ternary-node-frobenius.md) constructs the integral divided cyclic difference directly from the original functional-dual propagator. For its finite endpoint operator \(B=Aq^{L_0}\), with every internal mode word composed before the endpoint cutoff, the integral polynomial is

\[
\boxed{
\mathcal W_3(B)=
\frac{(\operatorname{Tr}B)^3-\operatorname{Tr}(B^3)}3
=\operatorname{Tr}B\,\operatorname{Tr}(\Lambda^2B)
-\operatorname{Tr}(\Lambda^3B).
}
\tag{35}
\]

The last expression defines it without dividing in the coefficient ring. The cyclic trace \(\operatorname{Tr}(B^3)\) is an actual three-point return on the \(q^3\) cover, with insertions at \(z_3,qz_2,q^2z_1\) in the specified order. It includes all nonzero energy-shift triples. Replacing it by the cube of a zero mode discards the explicit mixed-mode norm sum in that note.

The first polarization is

\[
\mathrm D\mathcal W_3(B)[C]
=(\operatorname{Tr}B)^2\operatorname{Tr}C
-\operatorname{Tr}(B^2C).
\tag{36}
\]

For a trace-zero actual Ward boundary, the second term remains. This is why (35), although integral for primal node operators, does not automatically descend through the full current quotient. The literal holomorphic row (20) has zero ordinary trace, but its cyclic cube still contains the specified mixed-state and mixed-mode returns; it keeps \(\alpha^3\).

The marked extension can be tested exactly at the vacuum. For a positive-weight physical dual insertion \(b\), put

\[
Z_b(q)=\operatorname{Tr}_S(o(b)q^{L_0}),
\qquad g_b=P^{-1}Z_b,\qquad
U(q)=\frac{P(q^3)}{P(q)^3}.
\]

Polarizing the full-field node operation at \(B=q^{L_0}\) gives

\[
\boxed{
P(q)^{-3}\,
\mathrm D\mathcal W_3(q^{L_0})
[\mathcal Y(b,1)q^{L_0}]
=g_b(q)-U(q)g_b(q^3).
}
\tag{37}
\]

On positive-\(q\) series the operator \(U\varphi\), \(\varphi(g)(q)=g(q^3)\), strictly raises the initial \(q\)-order. Therefore

\[
(1-U\varphi)^{-1}=\sum_{k\ge0}(U\varphi)^k
\tag{38}
\]

is integral and finite on each jet. The canonical comparison (37) is consequently an automorphism on positive-\(q\) fractional trace residues. It preserves their exact annihilators. This operation does not remove a dual-state residue merely because its primal counterpart (35) is integral.

The vacuum contact behaves differently. Because the coefficients of \(P\) are integers, \(U\equiv1\pmod3\). Hence a constant three-torsion residue \(c\) satisfies

\[
(1-U\varphi)c=c(1-U)=0
\quad\text{modulo integral series}.
\tag{39}
\]

The marked logarithmic/cylinder contact is therefore invisible to this particular degree-zero comparison unless it is retained separately in the full source. This matches the shifted relative Tate group in [the cyclotomic comparison](chiral-cyclotomic-comparison.md#the-physical-dual-and-its-relative-obstruction); disappearance in an unshifted scalar quotient is not a nullhomotopy of that class.

There is also a coefficient normalization issue. The target is

\[
[q^n]Z_e(q)=\frac{nD}{12},\qquad e=\omega/12,
\]

whereas \([q^n]g_e\) contains the lower-grade convolution from \(P^{-1}\). Equations (37)–(38) concern the complete normalized series; returning to the physical selected coefficient must retain \(P\) and all its lower returns. No equality of those two coefficient extractions is assumed.

The maps (6), (9), (14), the local collision (29), and the divided trace (35) are genuine operations on the supplied integral sources. Holomorphicity enters through the full literal row (19)–(21) and the generic one-dimensional quotient behind the primal evaluator. The remaining assertion is a compatible global marked extension of these operations, not an ordinary Witt congruence for an integer character.
