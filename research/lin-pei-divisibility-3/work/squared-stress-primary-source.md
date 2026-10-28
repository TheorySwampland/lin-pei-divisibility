# The anti-diagonal stress square

The actual doubled VOA supplies an integral weight-four primary obtained from the square of its anti-diagonal stress state. Its primary projection has a denominator prime to two and three, and an additional factor of four cancels in the literal tensor state. The resulting one-point form and its terminal modular coefficient can be computed exactly. They retain a term \(n^2a_n^2\); they do not provide a boundary for \(nf_V^2\nu\).

This ninth-batch calculation uses the complete ordinary-mode source in \(V\otimes V\), with the accepted integral product order \(S\otimes_R S\). It uses the actual integral Ward evaluator from [cofinite-selected-evaluation.md](cofinite-selected-evaluation.md#an-integral-logarithmic-ward-operator). These are author derivations, not an independent review. The [entry](../ENTRY.md) and [input convention](../input/README.md) were reread.

## The literal doubled source

Write

\[
\omega_1=\omega\otimes\mathbf1,\qquad
\omega_2=\mathbf1\otimes\omega,\qquad
\Omega=\omega_1+\omega_2,\qquad
p=\omega_1-\omega_2.
\]

The total central charge is \(C=48n\). Relative to the total Virasoro action, \(p\) is primary of weight two. Its complete singular OPE is

\[
\boxed{
p_3p=24n\mathbf1,\quad p_2p=0,\quad
p_1p=2\Omega,\quad p_0p=T\Omega.
}
\tag{1}
\]

In particular \(B(p,p)=24n\). The factor-exchange involution sends \(p\) to \(-p\), and its one-point trace vanishes identically:

\[
\mathsf Z_{V\otimes V}(p;q)
=(\Theta P)P-P(\Theta P)=0,
\quad
P(q)=\sum_{m\ge0}(\dim V_m)q^m.
\tag{2}
\]

The square is invariant under exchange, so (2) does not make its one-point function zero.

Set

\[
X=p_{-1}p,\qquad
A=L_{-2}^2\mathbf1=\Omega_{-1}\Omega,\qquad
B_4=L_{-4}\mathbf1.
\tag{3}
\]

The letter \(B_4\) denotes a state, not the invariant pairing. The full positive-mode data needed for projection are

\[
\begin{array}{c|ccc}
&X&A&B_4\\\hline
L_1&3L_{-3}\mathbf1&3L_{-3}\mathbf1&5L_{-3}\mathbf1\\
L_2&8\Omega&(48n+8)\Omega&6\Omega\\
L_3&0&0&0\\
L_4&144n\mathbf1&144n\mathbf1&240n\mathbf1
\end{array}
\tag{4}
\]

Higher positive modes vanish by grading. For example,

\[
[L_m,p_{-1}]=(m+2)p_{m-1}
\]

gives the first column directly from (1). Thus no primary projection or descendant term has been inferred only from a trace.

## Integral primary projection

Put

\[
a=120n+11,\qquad b=60n+11.
\]

Solving the \(L_1\) and \(L_2\) equations in (4), with the \(L_4\) equation retained, gives the primary

\[
\chi=X-\frac{11}{a}A-\frac{72n}{a}B_4.
\tag{5}
\]

Both \(a\) and \(b\) are odd and congruent to two modulo three. In particular \(a\) is a unit in every DVR above two or three, so (5) is an integral primary projection in the specified product order. The coefficient of \(B_4\) has not been interpreted as a division by two in \(T^2\Omega/2\); \(B_4=L_{-4}\mathbf1\) is a literal integral state.

There is a stronger cancellation. Write

\[
A^{(1)}=(L_{-2}^2\mathbf1)\otimes\mathbf1,\quad
A^{(2)}=\mathbf1\otimes(L_{-2}^2\mathbf1),
\]

and similarly \(B_4^{(1)},B_4^{(2)}\) for the two copies of \(L_{-4}\mathbf1\). Since

\[
X=A-4(\omega\otimes\omega),
\]

the state \(a\chi\) is divisible by four as a literal tensor expression. Define

\[
\boxed{
R_p=\frac{a\chi}{4}
=30n\bigl(A^{(1)}+A^{(2)}\bigr)
-b(\omega\otimes\omega)
-18n\bigl(B_4^{(1)}+B_4^{(2)}\bigr).
}
\tag{6}
\]

Every term on the right is integral. Equation (4) proves that \(R_p\) is primary. In particular the displayed division by four in the first expression has an actual integral witness in the second expression; it is not a projection argument over the fraction field.

The invariant norm is

\[
\boxed{B(R_p,R_p)=144n^2ab=(12n)^2ab.}
\tag{7}
\]

For a direct calculation, in one copy of \(V\),

\[
B(A^{\rm one},A^{\rm one})=96n(3n+1),\quad
B(A^{\rm one},B_4^{\rm one})=72n,\quad
B(B_4^{\rm one},B_4^{\rm one})=120n,
\]

while \(B(\omega\otimes\omega,\omega\otimes\omega)=144n^2\). Different bidegrees are orthogonal. Substitution in (6) gives (7).

Thus the norm has valuations \(4+2v_2(n)\) and \(2+2v_3(n)\), respectively. The unit norm normalization \(R_p/(12n)\) does not belong to the product order: its bidegree \((2,2)\) component is \(-b(\omega\otimes\omega)/(12n)\), and \(b\) is a unit at both primes. The accepted saturation of the conformal line makes \(\omega\otimes\omega\) primitive in this component. Integral primary projection has therefore not supplied integral physical normalization.

## Exact one-point evaluation

Let \(\Theta=q\partial_q\), and put

\[
S_k=\sum_{r\ge1}\frac{r^kq^r}{1-q^r},\qquad
\kappa_3=\frac{S_3-S_1}{3}\in\mathbb Z[[q]].
\]

The actual Ward formula applied to \(\omega\), with the ordinary descendant zero modes retained, gives in one tensor factor

\[
\mathsf Z(A^{\rm one})
=\Theta^2P+(2+4S_1)\Theta P+12n\kappa_3P,
\qquad
\mathsf Z(B_4^{\rm one})=3\Theta P.
\tag{8}
\]

The second identity follows from \(B_4^{\rm one}=T^2\omega/2\) over the generic field and \(o(T^2\omega)=6o(\omega)\); its conclusion is an identity for the original integral mode \(L_{-4}\mathbf1\).

For the tensor cross-state, the full zero mode includes all terms \(L_m\otimes L_{-m}\). Only \(m=0\) contributes to the ordinary graded trace, because the other terms move the individual factor grades. Hence

\[
\mathsf Z(\omega\otimes\omega)=(\Theta P)^2.
\tag{9}
\]

Combining (6), (8), and (9) gives the exact evaluated source

\[
\boxed{
\mathsf Z(R_p)
=60nP\Theta^2P-b(\Theta P)^2
+12n(1+20S_1)P\Theta P
+720n^2\kappa_3P^2.
}
\tag{10}
\]

For comparison, the unprojected square retains the full contact

\[
\mathsf Z(X)
=2P\Theta^2P-2(\Theta P)^2
+(2+4S_1)\Theta(P^2)+24n\kappa_3P^2.
\tag{11}
\]

The first two terms of (11) are the literal zero-mode-square trace \(\operatorname{Tr}(L_0^{(1)}-L_0^{(2)})^2q^{L_0}\). Replacing \(X\) by that trace alone would discard the terms which determine the primary projection.

## The original circle witness

Use the ordinary Zhu products \(*\) and \(\circ\), with the original homogeneous state weights in their binomial factors. The following are literal integral state identities in one tensor factor:

\[
A^{\rm one}=\omega*\omega-2(\omega\circ\mathbf1)+2\omega,
\]

\[
2(B_4^{\rm one}-3\omega)
=(T\omega)\circ\mathbf1-3(\omega\circ\mathbf1).
\tag{11a}
\]

The factor \(18n\) in (6) cancels the displayed two without introducing a denominator. Hence

\[
\boxed{
\begin{aligned}
R_p={}&30n\sum_{i=1}^2\omega_i*\omega_i+6n\Omega
-b(\omega\otimes\omega)\\
&-33n\sum_{i=1}^2\omega_i\circ\mathbf1
-9n\sum_{i=1}^2(T\omega_i)\circ\mathbf1.
\end{aligned}}
\tag{11b}
\]

Suppose an original holomorphic finite witness has been fixed as a state equality

\[
\alpha\omega=\sum_\ell u_\ell\circ v_\ell.
\tag{11c}
\]

Its tensor lift is exactly

\[
\boxed{
\alpha(\omega\otimes\omega)
=\sum_\ell(u_\ell\otimes\mathbf1)\circ(v_\ell\otimes\omega).
}
\tag{11d}
\]

No new factor \(\alpha\) is needed. Similarly, \(\alpha(\omega*\omega)\) is the literal finite sum \(\sum_\ell(u_\ell\circ v_\ell)*\omega\). These starred original witness rows must remain in the source; (11b) is not an assertion that an integral Zhu ideal is saturated, nor that every ordinary circle row evaluates to zero on the elliptic family.

The two special descendant circle rows in (11b) do have zero one-point trace, directly from (11a): \(o(T\omega)=-2o(\omega)\) and \(o(B_4^{\rm one})=3o(\omega)\). The remaining star row evaluates to

\[
\mathsf Z(\omega*\omega)
=\Theta^2P+4S_1\Theta P+12n\kappa_3P.
\tag{11e}
\]

Keeping (11e) in (11b) recovers (10), including its terminal term. Thus lifting the full holomorphic witness improves a possible clearing factor from \(\alpha^2\) to \(\alpha\), but the doubled primary does not cancel a nonunit \(\alpha\) or remove the actual starred-witness evaluation.

## The resulting modular form

Write \(Z=Z_V=q^{-n}P\), \(f=\Delta^nZ\), and \(k=12n\). In the modular formulas in this note, use the analytic convention \(c_4=E_4\), \(c_6=E_6\), so \(D_4c_4=-c_6/3\) and \(D_6c_6=-c_4^2/2\). The geometric Weierstrass convention in the companion notes has \(c_6^{\rm geom}=-E_6\); substituting it reverses the sign of the first derivative in (17), while its second derivative and the terminal coefficient are unchanged. Set \(D_k=\Theta-(k/12)E_2\). The actual normalized primary one-point form is

\[
F_p=\Delta^{2n}\,q^{-2n}\mathsf Z(R_p)
\in M_{24n+4}(\mathrm{SL}_2(\mathbb Z))_R.
\]

Formula (10) becomes

\[
\boxed{
\frac{F_p}{\Delta^{2n}}
=60nZ\Theta^2Z-b(\Theta Z)^2
-10nE_2Z\Theta Z+n^2E_4Z^2,
}
\tag{12}
\]

or equivalently

\[
\boxed{
F_p=60n fD_{k+2}D_kf-b(D_kf)^2+n^2c_4f^2.
}
\tag{13}
\]

The apparent denominator six in \(D_{k+2}\) is multiplied by \(60n\); formula (10) and the literal state (6) supply integrality before modular rewriting.

Using the convention

\[
[f,f]_2=k(k+1)f\Theta^2f-(k+1)^2(\Theta f)^2,
\]

the same expression is

\[
F_p=\frac5{k+1}[f,f]_2-6(D_kf)^2+6n^2c_4f^2.
\tag{14}
\]

Thus the actual primary square is not only the Rankin–Cohen bracket. The two additional terms in (14) are fixed by the descendant and central contacts. The denominator \(k+1=12n+1\) is a unit at both relevant primes.

## The surviving terminal coefficient

Expand the original vacuum form as

\[
f=\sum_{i=0}^n a_i c_4^{3(n-i)}\Delta^i,
\qquad a_n\equiv D=\dim V_n\pmod{24R}.
\tag{15}
\]

Every integral form of weight \(24n+4\) has an integral expansion

\[
F_p=\sum_{i=0}^{2n}r_i c_4^{3(2n-i)+1}\Delta^i.
\tag{16}
\]

In particular \(F_p\) is divisible by \(c_4\) in the integral modular-form ring. To calculate its last coefficient, put \(j=n-i\). The Serre derivative identities give

\[
D_k(c_4^{3j}\Delta^i)
=-j c_4^{3j-1}c_6\Delta^i,
\]

\[
D_{k+2}D_k(c_4^{3j}\Delta^i)
=\frac{j(6j+1)}6c_4^{3j+1}\Delta^i
-576j(3j-1)c_4^{3j-2}\Delta^{i+1}.
\tag{17}
\]

The term \(j=0\) is zero. In (13), the square \((D_kf)^2\) has at least four factors of \(c_4\), even after replacing \(c_6^2\) by \(c_4^3-1728\Delta\), and contributes nothing to the last term of (16). The only extra contribution from \(fD^2f\) has \(j=0\) in the first factor and \(j=1\) in the differentiated factor. It follows that

\[
\boxed{
r_{2n}=n^2a_n^2-69120n a_na_{n-1}.
}
\tag{18}
\]

For \(n\ge1\), the index \(n-1\) is defined. The second term is divisible by twelve. Thus the terminal arithmetic value of this actual primary image is \(n^2a_n^2\pmod{12R}\), with no condition forcing it to vanish.

The cohomology comparison makes the loss precise. Since \(c_4\nu=0\), one always has \(F_p\nu=0\). After dividing the modular form by \(c_4\), equations (16)–(18) give instead

\[
\boxed{
\frac{F_p}{c_4}\nu=n^2a_n^2\Delta^{2n}\nu
=n^2f^2\nu.
}
\tag{19}
\]

There is no cancellation of \(c_4\) in this torsion module: \(c_4\) annihilates the entire class. When \(n\) is a unit, equation (19) isolates the desired weaker obstruction after dividing by \(n\), but it does not prove its vanishing. A primary of weight four also cannot be converted to a regular stress-weight source by multiplication with a holomorphic modular form of weight minus two; no such form exists.

There is a general check on the information content of this evaluated form. For every integral weight-\(12n\) form \(f\), whether or not it is realized by a VOA, its derivative in the basis (15) is integral and the denominator in its second derivative in (17) divides six. Consequently (13) is an integral modular form for every such \(f\), with no restriction on \(a_n\). Its constant \(q\)-coefficient is also automatically zero. The integrality and vacuum vanishing of the actual primary image therefore supply no additional modular arithmetic constraint on the terminal coefficient. The literal VOA input would have to impose another relation on this primary or on the retained star-witness rows.

Consequently the anti-diagonal source gives more than a norm or a derivative of \(f^2\): it gives the explicit integral primary (6), the full evaluated form (10)–(14), and the terminal comparison (18)–(19). Its physical normalization still has bad-prime denominators, and its modular image retains exactly the unresolved square coefficient after the annihilating factor \(c_4\) is removed. No evaluated boundary for \(nf^2\nu\), or integrality of \(nD^2/12\), follows from this universal calculation.

## The critical spectral identity

On the actual critical space \(W_{2n}=(V\otimes V)_{2n}\), define

\[
Q=\frac{L_0^{(1)}-L_0^{(2)}}2.
\]

Its eigenvalue on \(V_j\otimes V_{2n-j}\) is \(j-n\), an integer. Put

\[
\mathcal N=\sum_{r=1}^{2n}
\left(L_{-r}^{(1)}L_r^{(1)}+L_{-r}^{(2)}L_r^{(2)}\right),
\]

\[
\mathcal C=\sum_{r=1}^{2n}
\left(L_{-r}^{(1)}L_r^{(2)}+L_r^{(1)}L_{-r}^{(2)}\right).
\]

These are finite sums of original mode maps. The normal-order identity in one factor is

\[
o(L_{-2}^2\mathbf1)
=L_0^2+2L_0+2\sum_{r>0}L_{-r}L_r.
\]

Also \(o(\omega\otimes\omega)=L_0^{(1)}L_0^{(2)}+\mathcal C\). Substituting these identities in (6), and retaining the cross-factor terms, gives the exact operator equality

\[
\boxed{
o(R_p)|_{W_{2n}}
=n^2I+aQ^2+60n\mathcal N-b\mathcal C.
}
\tag{20}
\]

Each summand of \(\mathcal C\) changes the two individual factor grades, so \(\operatorname{Tr}_{W_{2n}}\mathcal C=0\). Therefore

\[
\operatorname{Tr}_{W_{2n}}o(R_p)
=n^2\dim W_{2n}+a\operatorname{Tr}_{W_{2n}}Q^2
+60n\operatorname{Tr}_{W_{2n}}\mathcal N.
\tag{21}
\]

The modular expansion (16) and \(c_4\equiv1\pmod{24}\) imply

\[
\operatorname{Tr}_{W_{2n}}o(R_p)
=\operatorname{CT}\frac{F_p}{\Delta^{2n}}
\equiv n^2D^2\pmod{12R}.
\]

Here the nonterminal terms have zero constant coefficient modulo twelve, using \(24\mid\operatorname{CT}j^m\) for \(m>0\), and (18) gives the terminal term. The same constant-term property gives \(\dim W_{2n}\equiv D^2\pmod{24}\). Since \(12\mid60n\) and \(a\equiv11\pmod{12}\), equation (21) yields

\[
\boxed{
12\mid\operatorname{Tr}_{W_{2n}}Q^2
=2\sum_{j=0}^{n-1}(n-j)^2d_jd_{2n-j},
\qquad d_j=\dim V_j.
}
\tag{22}
\]

This is an actual integer-spectrum subtraction. A direct modular identity even gives a factor twenty-four: writing \(Z=P_V(j)\),

\[
(\Theta Z)^2
=c_4j(j-1728)\bigl(P'_V(j)\bigr)^2,
\qquad
\operatorname{CT}(\Theta Z)^2=-\operatorname{Tr}_{W_{2n}}Q^2.
\tag{23}
\]

The polynomial in \(j\) on the right has no constant term, and \(\operatorname{CT}(c_4j^m)\in24\mathbb Z\) for every \(m>0\). Thus \(24\mid\operatorname{Tr}Q^2\), equivalently twelve divides the sum in (22). This strengthening is still a consequence of the same scalar modular input.

Equations (20)–(23) leave \(\operatorname{Tr}o(R_p)\) itself unrestricted modulo twelve beyond its already identified value \(n^2D^2\). They do not supply the remaining divisibility of that trace, and when \(n\) is even the factor \(n^2\) also loses information relative to \(nD^2\).
