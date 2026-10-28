# Reflection of the original polar coefficient

The Tate reflection has an explicit finite action on the original two-current source. Its centered state matrix is derived from the actual Möbius coordinate, while its raw current action also includes the differential, the moving state frame, reversed point order, and the original endpoint transport. The fixed coefficient \(Q\) is not even under this complete action. In particular, the reflected stress-relocation cocycle contains an additional stress row, so scalar parity of the elliptic multiplier does not settle its period.

This is an author derivation awaiting review. The [entry](../ENTRY.md) was reread in full. The source is the original ordered current complex used in [the precollision coefficient calculation](precollision-coefficient-residue.md), with its [finite marked node comparison](selected-polar-cech-seam.md). All statements below retain the original functional dual and physical form.

## Actual coordinate and coefficient

Put

\[
x=1+z,\qquad
\iota(x)=x^{-1},\qquad
\rho(z)=-\frac z{1+z}.
\tag{1}
\]

The smoothing parameter \(q\) is unchanged. The fixed functions obey

\[
\boxed{
K(x^{-1},q)=K(x,q),\qquad
Q(x^{-1},q)=x^{-2}Q(x,q),
}
\tag{2}
\]

where \(K=\Delta_3X\) and \(Q=(x-1)^2K\). The first equality follows term by term from the inversion symmetry of the original Tate \(X\)-function and its cubic transform. It does not make \(Q\) elliptic or reflection-invariant.

For

\[
F(x_1,x_2)=\frac{Q(x_2)}{x_1-x_2},\qquad
F_L(x_1,x_2)=\frac{Q(x_1)}{x_1-x_2},
\]

the exact coefficient transformations are

\[
\boxed{
F(x_1^{-1},x_2^{-1})=-\frac{x_1}{x_2}F(x_1,x_2),
\qquad
F(x_2^{-1},x_1^{-1})=\frac{x_2}{x_1}F_L(x_1,x_2).
}
\tag{3}
\]

Thus the numerator moves to the first point when the original point order is reversed. The differential identities are

\[
\rho'(z)=-x^{-2},\qquad
\iota^*(d\log x)=-d\log x.
\tag{4}
\]

## Derived state matrix at the fixed marking

The centered reflected local parameter is \(t\mapsto-t/(1+t)\). Its actual divided Möbius action is

\[
\boxed{
\vartheta=(-1)^{L_0}e^{-L_1}
=e^{L_1}(-1)^{L_0},\qquad \vartheta^2=1.
}
\tag{5}
\]

The equality in (5) follows from \((-1)^{L_0}L_1(-1)^{L_0}=-L_1\). It is derived from the coordinate map, rather than imported from an abstract Zhu anti-involution. On the primitive's four state labels,

\[
\boxed{
\vartheta u=-u,\qquad
\vartheta\omega=\omega,\qquad
\vartheta(Tu)=Tu+2u,\qquad
\vartheta(T\omega)=-T\omega-4\omega.
}
\tag{6}
\]

All exponentials mean the original divided operators and are finite on a retained state window. The two translated currents have their full lower-state terms.

## Moving current frame and original dual

At a moving point \(z\), the centered map is \(t\mapsto\rho(z+t)-\rho(z)\). Its first divided coefficients are

\[
\rho_1=-x^{-2},\quad \rho_2=x^{-3},\quad
\rho_3=-x^{-4},\quad \rho_4=x^{-5}.
\]

Its Schwarzian is zero. The full state action and its inverse are

\[
\begin{array}{c|c|c}
a&U_{\rho,z}a&U_{\rho,z}^{-1}a\\ \hline
u&-x^{-2}u&-x^2u\\
\omega&x^{-4}\omega&x^4\omega\\
Tu&x^{-4}Tu+2x^{-3}u&x^4Tu+2x^3u\\
T\omega&-x^{-6}T\omega-4x^{-5}\omega&-x^6T\omega-4x^5\omega.
\end{array}
\tag{7}
\]

For a raw current in the additive \(dz\) trivialization, define its pullback state-density factor by \(\mathfrak r_z(a)=\rho'(z)U_{\rho,z}^{-1}a\). Thus

\[
\boxed{
\mathfrak r_z(u)=u,\quad
\mathfrak r_z(\omega)=-x^2\omega,\quad
\mathfrak r_z(Tu)=-x^2Tu-2xu,\quad
\mathfrak r_z(T\omega)=x^4T\omega+4x^3\omega.
}
\tag{8}
\]

These are the actual coefficients multiplying the reflected raw rational function. Treating \(T\omega\) as weight three without its lower \(\omega\) term, for example, does not give this map.

At any retained endpoint, a state matrix \(U\) acts on a primal input by \(v\mapsto Uv\) and on its original functional by

\[
\boxed{\varphi\longmapsto\varphi\circ U^{-1}.}
\tag{9}
\]

If \(m_\varphi\in S^\#\) is the physical representative of \(\varphi\) under the original invariant form, the same operation is

\[
m_\varphi\longmapsto (U^{-1})^\dagger m_\varphi.
\tag{10}
\]

It is not the same-representation action of \(U\) on a primal state. At the fixed identity coordinate, (5) gives

\[
\vartheta^\dagger=(-1)^{L_0}e^T,
\qquad
(\varphi\circ\vartheta)(T^{[j]}u)
=(-1)^{j+1}(j+1)\varphi(u).
\tag{11}
\]

Equation (11) retains every original dual grade that can meet the selected finite source. No Gram inverse is changed, and no dual component is replaced by a new integral primal vector.

The endpoint locations also matter. The original additive marking \(z=0\) is fixed; its matrix is (5). The original additive infinity is sent to \(z=-1\), the opposite Tate node branch. If \(s=1/z\) is its old parameter and \(t=z'+1\) the new node parameter, then

\[
t=\frac{s}{1+s},\qquad U=e^{-L_1},\qquad
\varphi\longmapsto\varphi\circ e^{L_1}.
\tag{12}
\]

Conversely the map from the old \(x=0\) branch to the additive infinity parameter is \(s'=x/(1-x)\), with matrix \(e^{L_1}\). In the natural node parameters \(x\) and \(y=1/x\), reflection simply exchanges the two branches; (12) records the original additive-frame correction. The reflected labelled source includes these moved endpoints. Returning its cap to a preferred cut requires the actual node/point bar, rather than silently moving the original functional back to infinity.

## Physical adjoint derived from the same matrix

For the original multiplicative field

\[
\mathcal A(a,x)=x^hY(a,x)
=\sum_d A_d(a)x^d,\qquad A_d(a)=a_{h-1-d},
\]

the invariant-form adjoint identity gives

\[
\begin{aligned}
\mathcal A(a,x)^\dagger
&=(-1)^h\sum_{j\ge0}x^{j-h}
Y(L_1^{[j]}a,x^{-1})\\
&=\mathcal A(\vartheta a,x^{-1}).
\end{aligned}
\tag{13}
\]

Thus the exact finite mode identity is

\[
\boxed{A_d(a)^\dagger=A_{-d}(\vartheta a).}
\tag{14}
\]

For the actual labels,

\[
\begin{array}{c|c|c}
a&A_d(a)&A_d(a)^\dagger\\ \hline
u&u_{-d}&-u_d\\
\omega&L_{-d}&L_d\\
T\omega&(d-2)L_{-d}&(d-2)L_d\\
Tu&(d-1)u_{-d}&(1-d)u_d.
\end{array}
\tag{15}
\]

The derivation (13)–(15) explains exactly in which sense the state matrix agrees with the customary Zhu symbol \(\vartheta\). It does not identify a reflected coefficient-dependent two-current source with a Zhu zero-mode quotient.

Adjunction reverses the actual operator word: \((A_\ell\cdots A_1)^\dagger=A_1^\dagger\cdots A_\ell^\dagger\). For a literal endpoint slot, the pairing identity is

\[
\varphi(Av)=B(m_\varphi,Av)=B(A^\dagger m_\varphi,v).
\tag{16}
\]

If this is represented by reversing a cut, the rank-one map \(R_{v,\varphi}\) becomes \(R_{v,\varphi}^\dagger=m_\varphi\otimes v^\flat\). Its physical-dual output remains in \(S^\#\); it is not asserted to lie in \(S\). This is a comparison with the reflected cap, not a claim that an asymmetric pinned cap is reflection-invariant.

## Exact ordered two-current map

Write a raw ordered cell as \([f;a,b;\mathcal L]\), where \(\mathcal L\) is the complete original endpoint-label tuple. Let \(\mathcal L^\iota\) be the reflected tuple with the positions and finite matrices just specified. Geometric reflection followed by oriented point-order reversal is

\[
\boxed{
\mathcal R_2[f;a,b;\mathcal L]
=-\left[
 f(\rho(z_2),\rho(z_1));
 \mathfrak r_{z_1}(b),\mathfrak r_{z_2}(a);
 \mathcal L^\iota\right].
}
\tag{17}
\]

Scalar factors in \(\mathfrak r\) multiply the displayed coefficient. The minus sign is the orientation sign of the order reversal; it is not optional.

In the invariant differential trivialization, put

\[
\widehat f=x_1^{1-h_a}x_2^{1-h_b}f.
\]

The same map has the compact expression

\[
\boxed{
\mathcal R_2[\widehat f;a,b;\mathcal L]_\eta
=-[\widehat f(x_2^{-1},x_1^{-1});
\vartheta b,\vartheta a;\mathcal L^\iota]_\eta.
}
\tag{18}
\]

One current has the sign \(\mathcal R_1[\widehat g;a]_\eta=-[\widehat g(x^{-1});\vartheta a]_\eta\). The two differential signs in degree two multiply to plus; reversing the two ordered current slots contributes the remaining minus in (18). Both maps square to the identity on the reflected labelled source.

For completeness, the point-order sign can be checked directly in the original differential. Interchanging the two raw currents exchanges the first and second endpoint rows, whose signs are opposite. Hence the signed interchange \(\mathsf P_2[f;a,b]=-[f(z_2,z_1);b,a]\) preserves their differential. Its collision has the same property by skew symmetry and the full Hasse relation:

\[
\begin{aligned}
\operatorname{Res}_{t=0} f(z,z+t)Y(b,t)a
&=\operatorname{Res}_{t=0} f(z,z+t)e^{tT}Y(a,-t)b\\
&\equiv-\operatorname{Res}_{t=0}f(z+t,z)Y(a,t)b.
\end{aligned}
\tag{19}
\]

The equivalence in (19) moves each \(T^{[j]}\) through its actual coefficient using the original Hasse relation. The witness is the finite sum of those relation generators; pole bounds and OPE truncation bound its indices. Thus \(d_2\mathcal R_2=\mathcal R_1d_2\) in the original degree-one Hasse quotient, and (19) supplies the explicit relation witness when that quotient is resolved. The point reversal remains in the source and its original point bar.

The moving lower-state terms also preserve the translation relation directly. For example, reflection of \([Tu;f]+[u;f']\) is

\[
[-x^2Tu-2xu;f\circ\rho]+[u;f'\circ\rho],
\]

which is zero by one integration by parts, because \(\rho'=-x^{-2}\). Similarly reflection of \([T\omega;f]+[\omega;f']\) is

\[
[T\omega;x^4f\circ\rho]+[\omega;4x^3f\circ\rho-x^2f'\circ\rho],
\]

and its two terms cancel by the same original Hasse relation. This exhibits the derivative-state frame corrections needed for the chain map.

## Reflected fixed primitive

Apply (17) to the literal common-label primitive

\[
\Phi_\Sigma
=-F(T\omega\otimes u+\omega\otimes Tu)
-2K(x_2)u\otimes\omega-rQ(x_2)\omega\otimes\omega.
\tag{20}
\]

The first three terms retain the reflected original \(\varphi\)-endpoint tuple, and the last retains the reflected \(\varphi_0\)-tuple. With \(F_L\) as in (3), the exact raw reflected tensor is

\[
\boxed{
\begin{aligned}
\mathcal R_2\Phi_\Sigma
={}&\frac{x_2}{x_1}F_L
\Bigl(
 u\otimes(x_2^4T\omega+4x_2^3\omega)\\
&\hspace{52mm}+(x_1^2Tu+2x_1u)\otimes x_2^2\omega
\Bigr)\\
&-2x_1^2K(x_1)\,\omega\otimes u
+r x_2^2Q(x_1)\,\omega\otimes\omega.
\end{aligned}}
\tag{21}
\]

All endpoint labels in (21) are those of \(\mathcal L^\iota\) in (17), not silently the old labels at their old points. Formula (21) is an exact finite application of the original coefficient and state matrices. It is not \(\pm\Phi_\Sigma\).

The scalar \(r=\varphi(u)\) is carried unchanged. A simultaneous state/dual transport preserves its original pairing. Assigning a minus sign to \(r\) from \(\vartheta u=-u\) while leaving its functional fixed would change the source.

## Reflected stress relocation and cocycle

The actual precollision stress relocation is

\[
\mathcal D_B^Q=(Q(x_1)-Q(x_2))
\omega\otimes\omega\otimes\varphi_0\otimes\mathbf1.
\tag{22}
\]

Combining the coefficient factors (2), both state-density factors in (8), and the point-order sign in (17) gives

\[
\boxed{
\mathcal R_2\mathcal D_B^Q
=(x_2^2Q(x_1)-x_1^2Q(x_2))
\omega\otimes\omega\otimes\mathcal L_0^\iota.
}
\tag{23}
\]

Here \(\mathcal L_0^\iota\) denotes exactly the reflected vacuum endpoint tuple. Thus, as a coefficient identity before fusion,

\[
\boxed{
\mathcal R_2\mathcal D_B^Q
=x_2^2\mathcal D_B^Q
-(x_1-x_2)(x_1+x_2)Q(x_2)\,\omega\otimes\omega,
}
\tag{24}
\]

where the right side uses that same reflected endpoint tuple. The extra regular-diagonal coefficient in (24) is part of the actual comparison.

Put \(x=x_2\), \(t=x_1-x_2\), and differentiate \(Q\) in the original additive coordinate \(z=x-1\). The relevant Taylor coefficients of (23) are

\[
[t]\,\mathcal R_2\mathcal D_B^Q=x^2Q'-2xQ,
\qquad
[t^3]\,\mathcal R_2\mathcal D_B^Q=x^2\partial_z^{[3]}Q.
\tag{25}
\]

Therefore its exact diagonal differential is

\[
-2\mathsf J(\omega;x^2Q'-2xQ)
-12n\mathsf J(\mathbf1;x^2\partial_z^{[3]}Q).
\tag{26}
\]

For the original primitive sign \(-r\), the capped diagonal integrand is consequently

\[
\boxed{
 r\left(2(x^2Q'-2xQ)Z_\omega^\iota
 +2n x^2Q'''Z_{\mathbf1}^\iota\right).
}
\tag{27}
\]

The superscript records the actual reflected cap. Relative to the same cap, its coefficient/current state is \(x^2\) times the original cocycle minus \(4rxQ\) times the stress block. The cap is not replaced by the old pinned cap without its actual endpoint/adjoint comparison.

This computation also checks the one-current chain map exactly. Differentiating the actual relation \(Q(\rho(z))=x^{-2}Q(z)\) gives

\[
\boxed{
\begin{aligned}
Q'(\rho(z))&=-Q'(z)+2x^{-1}Q(z),\\
Q''(\rho(z))&=x^2Q''(z)-2xQ'(z)+2Q(z),\\
Q'''(\rho(z))&=-x^4Q'''(z).
\end{aligned}}
\tag{28}
\]

Using \(\mathfrak r_z(\omega)=-x^2\omega\) and \(\mathfrak r_z(\mathbf1)=-x^{-2}\mathbf1\), reflection of
\(2\mathsf J(\omega;Q')+2n\mathsf J(\mathbf1;Q''')\) is exactly the positive current in (26) with its signs reversed. Thus no extra scalar central term is missing from (27); the additional row is the displayed stress coefficient \(-4xQ\).

The four original endpoint residues, all additional pole residues, and the Hasse witnesses are reflected by the same finite map (17). Their complete source identity is

\[
 d_2\mathcal R_2(-r\mathcal D_B^Q)
 =\mathcal R_1d_2(-r\mathcal D_B^Q).
\tag{29}
\]

The completed endpoint value is the negative of (27), with its original final residue and selected coefficient. Neither (27) nor that endpoint value is individually declared zero.

## Both torsion caps with their full local sign

The two nonidentity cubic-torsion sections are exchanged geometrically:

\[
\xi\longmapsto\xi^{-1},\qquad
p=\xi-1\longmapsto p'=\xi^{-1}-1=-p/\xi.
\]

In their original normalized parameters,

\[
x=\xi(1+t),\qquad
x'=\xi^{-1}(1+t'),\qquad
 t'=-\frac{t}{1+t}.
\tag{30}
\]

The local state matrix is exactly \(\vartheta\), and

\[
\frac{dt'}{1+t'}=-\frac{dt}{1+t},\qquad
\frac{dt'}{27t'^2}=-\frac{dt}{27t^2}.
\tag{31}
\]

There is no new simple-pole term. The coefficient \(1/27\) is unchanged.

To track the complete cap sign, let \(G(t)\) be its original regular fully framed module-valued test. Its first jet is the original cap input, and
\(\operatorname{Res}K G\,d\log x=G_1/27\). Reflection sends the test, in the reflected endpoint frame, to \(\vartheta G(\rho(t))\). Its first coefficient is \(-\vartheta G_1\). The additional minus from (31) therefore gives

\[
\boxed{
\operatorname{Cap}_{\xi^{-1}}(\text{full reflected row})
=\vartheta\operatorname{Cap}_{\xi}(\text{original row}).
}
\tag{32}
\]

This is the local residue covariance before inserting the separate ordered-face sign of (17). That point-order sign is already accounted for in the full chain map and is not counted again in (32). In particular, the two caps do not cancel merely because \(K\,d\log x\) is odd.

The state-frame part of the first jet is equally explicit. Put \(D_0=T+L_0\). From (5),

\[
\boxed{\vartheta D_0\vartheta=-D_0.}
\tag{33}
\]

Thus the actual cap \(\xi^h\bigl(f(p)D_0b+\xi f'(p)b\bigr)/27\) transforms with both its derivative-state and scalar-derivative terms. For example, the original stress cap

\[
\mathscr P_\xi^2(w^2;\omega,\mathbf1)
=\frac{\xi^2}{27}
\left(p^2T\omega+(2p^2+2\xi p)\omega\right)
\]

is sent, in the reflected normalized endpoint frame, to

\[
\boxed{
\frac{\xi^2}{27}
\left(-p^2T\omega+(-2p^2+2\xi p)\omega\right)
}
\tag{34}
\]

at the section \(\xi^{-1}\). The other current, its coefficient, and its original dual label are simultaneously transformed by (17). Formula (34) retains the original scalar \(\xi\) as part of that coefficient; geometrically exchanging the two sections is not a Galois conjugation of the coefficient ring.

For a nonvacuum or singular cap, use the full finite coefficient extraction with the state matrix (6), rather than only its first jet. The same residue covariance applies. The identity disc also remains finite: for a regular test, its already specified sixth-order functional is

\[
\mathcal L(G)=-\frac{G_5+2G_4+G_3}{3}
+\left(\frac1{27}-S_3(q)\right)G_1.
\tag{35}
\]

The exact finite reflection matrix is

\[
[t^j]G(\rho(t))
=(-1)^j\sum_{m=1}^j\binom{j-1}{m-1}G_m
\quad(j\ge1).
\tag{36}
\]

Substitution gives \(\mathcal L(G\circ\rho)=-\mathcal L(G)\); the differential minus in (31) then makes the full reflected residue \(\vartheta\mathcal L(G)\), as in (32). No identity or torsion principal part has been removed.

## Finite Čech and node reflection

Let \(\tau_i\) be the original complete Tate transport \(x_i\mapsto qx_i\), including its endpoint matrices. The reflected order sends current position \(i\) to \(3-i\), and

\[
\boxed{
\mathcal R_2\tau_i=\tau_{3-i}^{-1}\mathcal R_2,
\qquad
\mathcal R_2(\tau_i-1)
=-\tau_{3-i}^{-1}(\tau_{3-i}-1)\mathcal R_2.
}
\tag{37}
\]

The second formula is the actual reversal of the Čech edge. It applies to the full current tensor, not only to the scalar overlap of \(Q\) or \(F\).

There is a finite node expression that does not invert \(q\). For \(A:S_s\to S_{s+d}\), retain the original branch coefficients and mark, and write its actual paired row as

\[
M_{d,s}
=q^s\kappa^+AB_s-q^{s+d}\kappa^-B_{s+d}A.
\tag{38}
\]

Under branch reversal, the complete physical adjoints and the reindexing \((s,d)\mapsto(s+d,-d)\) give

\[
\boxed{
M_{d,s}^{\mathrm{ref}}
=q^{s+d}\kappa^-A^\dagger B_{s+d}^\dagger
-q^s\kappa^+B_s^\dagger A^\dagger
=-M_{d,s}^\dagger.
}
\tag{39}
\]

The coefficients in (39) are the actual reflected branch coefficients after the frame extraction; in the natural branch parameters this is the displayed exchange of \(\kappa^+,\kappa^-\). The original coevaluation is flipped to its physical-dual/primal ordering. All displayed powers remain nonnegative on the retained source, and the original absolute sewing weights stay attached. The formula neither replaces the physical dual by the primal lattice nor removes the mismatch in an unmatched coefficient pair.

For the energy mark, \(B_s=sI/12\) and \(B_s^\dagger=B_s\). Reflection reverses the degree of a mode and its cut-change defect, while preserving its full absolute-grade weight. It does not send the original energy mark to its negative or change the original creator vacuum coefficient. The completed all-cut cancellation still requires every original endpoint face, as in the preceding marked-seam calculation.

## Original relative target and pinned cap

The target relevant to the selected period is the original relative coefficient module \(K/R\) in Tate degree \(-1\), rather than a generic crossed-block line or the separating \(\xi\)-jet. For the fixed periodic inversion lift

\[
a_p=(1,-g,-1,g)\quad(p\bmod4),
\]

the actual target is

\[
\boxed{
\widehat H^{-1}(C_3,K/R)=(K/R)[3],
\qquad a_{-1}=g\text{ acts by }+1.
}
\tag{40}
\]

The coefficient Bockstein to \(\widehat H^0(C_3,R)\) also has positive inversion sign. A shift to degree two changes the orientation character and is not made here; see [the original target calculation](dihedral-witness-period.md#scalar-and-relative-target-orientation).

All local cap comparisons in this note use the original evaluation modulo \(R\), its literal physical dual, and the original selected coefficient. The full cap rule is: reflect every current by (17), reverse its actual operator word using (14), move each endpoint with (9)–(12), flip the actual node coevaluation using (39), and apply the same original relative coefficient map. Residues transform by (32), the selected Fourier parameter \(q\) is unchanged, and the complete circle coefficient keeps its original cylinder weight. This supplies a map into the original relative target with the positive resolution character (40). It supplies no unrecorded minus sign or coefficient conjugation.

Comparing this transported cap with the old pinned cap uses the actual adjoint of the pinned insertion. In particular, it is not licensed to keep the mark fixed while reversing the other factors and then use unmarked trace cyclicity. The geometric reflection here is \(R\)-linear: it exchanges the torsion sections but does not conjugate \(\beta\), the holomorphic scalar, or the coefficient field. A separate Galois or crossed-cover comparison retains its own original coordinate and coefficient maps.

For the stress relocation, let

\[
\mathcal S_Q
=r(2Q'Z_\omega+2nQ'''Z_{\mathbf1})
\]

in the common original target after the displayed endpoint transport. The actual coefficient/current map is

\[
\boxed{
\mathcal R\mathcal S_Q=x^2\mathcal S_Q-4r xQZ_\omega.
}
\tag{41}
\]

Thus \((x^2-1)\mathcal S_Q-4r xQZ_\omega\) is the explicit coefficient/current part of the comparison with the unreflected row. The completed reflected endpoint is its opposite boundary partner, as in (29). Equation (41) is not an assertion that this isolated current has a nonzero class in \((K/R)[3]\).

## The supplied same-witness stress coefficient

For the actual source specified by the parent comparison, retain the original scalar

\[
 r=-\frac{\operatorname{Tr}(C\,o(\omega*u))}{2(12n+1)},
\qquad C^\dagger=-C.
\tag{42}
\]

No clearing factor is changed in (42). The adjoint of the star-state zero mode can be derived directly from (6), rather than presumed from a Zhu quotient. Indeed,

\[
\omega*u=L_{-2}u+2Tu+u,
\qquad
\vartheta(\omega*u)=-(\omega*u)+(Tu+u).
\tag{43}
\]

The actual mode identity \(o(Tu)=-o(u)\) therefore gives

\[
\boxed{\bigl(o(\omega*u)\bigr)^\dagger=-o(\omega*u).}
\tag{44}
\]

Since both original operators in (42) are skew under the physical adjoint, their paired trace is reflection-even:

\[
\boxed{
\operatorname{Tr}\bigl((C\,o(\omega*u))^\dagger\bigr)
=\operatorname{Tr}\bigl(o(\omega*u)C\bigr)
=\operatorname{Tr}\bigl(C\,o(\omega*u)\bigr).
}
\tag{45}
\]

All finite modes are composed on their original grades before this trace; this is the same physical form and pinned operator. There is no inference from skewness of only one factor.

Substitution into the extra term in (41) gives the concrete conformal-target current

\[
\boxed{
-4r xQZ_\omega
=\frac{2xQ}{12n+1}\,
Z_\omega\operatorname{Tr}\bigl(C\,o(\omega*u)\bigr).
}
\tag{46}
\]

The sign is positive. Its original coefficient, physical adjoints, \(\alpha^3\), both \(1/27\) caps, and full endpoint/Čech completion remain. This is a specific map into the original conformal relative target, rather than a claim about a generic block or only the separating normal jet.

The full boundary contains the opposite completed endpoint, so (46) alone is not a nonvanishing certificate. Conversely, its even paired trace does not establish reflection invariance of the complete selected evaluator. The result identifies the finite coefficient/current term that such an invariance comparison must carry, with the positive target inversion sign in the original Tate degree \(-1\).
