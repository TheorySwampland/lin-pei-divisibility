# A genus three Fourier moment for Lin–Pei divisibility

Every VOA in the specified class has a canonically normalized complex genus-three Siegel modular form. A finite Fourier moment of this form equals

\[
\frac{n^2}{144}
\left(\operatorname{CT}(E_2Z_V)\right)^3.
\]

Its integrality is equivalent to the full Lin–Pei assertion, including the second factor of two for odd \(n\). The derivation below identifies the exact period derivative and normalization. Universal integrality of the entire genus-three Fourier expansion is false: a known strongly rational holomorphic \(c=72\) VOA supplies a counterexample to that stronger premise.

The arithmetic integrality of the selected moment is still unproved. The argument is a new derivation, without an independent proof review.

## Canonical complex realization

Let \(V\) be strongly rational and holomorphic, with \(c=24n\), \(n\ge1\), and let

\[
Z_V(q)=\sum_{m\ge0}d_mq^{m-n},
\qquad
f_V=\Delta^n Z_V\in M_{12n}(\mathrm{SL}_2(\mathbb Z))_{\mathbb Z}.
\tag{1}
\]

Carpi–Codogni, [arXiv:2605.26972v1](https://arxiv.org/html/2605.26972v1), Theorem 1.1 and §10, gives the normalized genus-three vacuum section in \(\lambda_3^{12n}\), with group-like separating restriction, without assuming unitarity. Cléry–Faber–van der Geer, [arXiv:1908.04248v2, Lemma 7.1](https://arxiv.org/html/1908.04248v2#S7), identifies every even genus-three Teichmüller modular form with a Siegel modular form. The scalar weight \(12n\) is even. Applying these results gives a unique Siegel form whose Torelli pullback is this vacuum section; it satisfies

\[
F_{V,3}\in M_{12n}(\mathrm{Sp}_6(\mathbb Z))_{\mathbb C},
\qquad
F_{V,3}(\operatorname{diag}(\tau_1,\tau_2,\tau_3))
=f_V(\tau_1)f_V(\tau_2)f_V(\tau_3).
\tag{2}
\]

Uniqueness uses the density of the genus-three Torelli image. The normalization is the Hodge normalization, obtained by dividing the VOA partition function by the rank-one Heisenberg partition function to the power \(c\), and then using period coordinates. At genus one this is exactly (1). No Fourier integrality is asserted in (2).

## Triangle derivative

The following calculation applies to any scalar form \(F\) of positive even weight \(k\) in genus three. Write its period matrix as

\[
\Omega=
\begin{pmatrix}
\tau_1&z_{12}&z_{13}\\
z_{12}&\tau_2&z_{23}\\
z_{13}&z_{23}&\tau_3
\end{pmatrix},
\qquad
w_{ij}=2\pi i z_{ij},
\qquad
D_i=\frac1{2\pi i}\frac{\partial}{\partial\tau_i}.
\]

Define the Taylor coefficients along the totally decomposable locus by

\[
F_0=F|_{w=0},\qquad
Q_{ij}=[w_{ij}^2]F,\qquad
C=[w_{12}w_{13}w_{23}]F.
\tag{3}
\]

Sign changes of the three homology bases imply that the terms through total off-diagonal degree three are precisely

\[
F=F_0+\sum_{i<j}Q_{ij}w_{ij}^2
+Cw_{12}w_{13}w_{23}+O(w^4).
\tag{4}
\]

**Proposition.** Put

\[
H_{ij}=Q_{ij}-\frac1kD_iD_jF_0.
\tag{5}
\]

Then \(H_{ij}\) is modular of weight \(k+2\) in variables \(i,j\) and weight \(k\) in the remaining variable. Moreover,

\[
\boxed{
G=C-\frac2k
\left(D_1H_{23}+D_2H_{13}+D_3H_{12}\right)
-\frac2{k^2}D_1D_2D_3F_0
}
\tag{6}
\]

is modular of weight \(k+2\) in each of the three variables. All these functions are holomorphic at their separate elliptic cusps.

**Proof.** Embed \(\gamma=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\) in the first symplectic coordinate, and write

\[
s=c\tau_1+d,\qquad r=\frac{c}{2\pi i s}.
\]

The period action is

\[
\begin{aligned}
\tau_1'&=\frac{a\tau_1+b}{s},&
w_{12}'&=\frac{w_{12}}s,&
w_{13}'&=\frac{w_{13}}s,\\
\tau_2'&=\tau_2-\frac r{2\pi i}w_{12}^2,&
\tau_3'&=\tau_3-\frac r{2\pi i}w_{13}^2,&
w_{23}'&=w_{23}-rw_{12}w_{13}.
\end{aligned}
\tag{7}
\]

The automorphy factor is \(s^k\). Comparing (4) on the two sides of \(F(\gamma\Omega)=s^kF(\Omega)\) gives

\[
\begin{aligned}
Q_{12}(\gamma\tau_1,\tau_2,\tau_3)
&=s^{k+2}(Q_{12}+rD_2F_0),\\
Q_{13}(\gamma\tau_1,\tau_2,\tau_3)
&=s^{k+2}(Q_{13}+rD_3F_0),\\
Q_{23}(\gamma\tau_1,\tau_2,\tau_3)
&=s^kQ_{23},\\
C(\gamma\tau_1,\tau_2,\tau_3)
&=s^{k+2}(C+2rQ_{23}).
\end{aligned}
\tag{8}
\]

The last anomaly comes from
\((w_{23}-rw_{12}w_{13})^2\); the other coordinate changes contribute no triangle monomial.

For a weight-\(k\) modular function \(h\),

\[
(D_1h)(\gamma\tau_1)
=s^{k+2}(D_1h+krh).
\tag{9}
\]

Equations (8) and (9) prove (5), and their cyclic versions give its stated weights. Under the first modular action, the anomalies subtracted in (6) are

\[
2rH_{23}+\frac{2r}{k}D_2D_3F_0
=2rQ_{23}.
\]

They cancel exactly the last line of (8). The same argument works for the second and third actions. Holomorphy at the separate cusps follows from the nonnegative diagonal indices in the Siegel Fourier expansion, and is preserved by these derivatives and differences. ∎

## Constant term identity

Now take \(k=12n\), \(F=F_{V,3}\), and define

\[
\mathcal B_V=\operatorname{CT}(E_2Z_V)
=d_n-24\sum_{r=1}^n\sigma_1(r)d_{n-r}.
\tag{10}
\]

In particular, \(\mathcal B_V\in\mathbb Z\) and
\(\mathcal B_V\equiv d_n\pmod{24}\).

A weakly holomorphic elliptic modular form of weight two has zero constant coefficient: its differential is regular away from the cusp on the compact modular curve, and the residue theorem kills the sole possible residue. Divide (6) by

\[
\mathscr D_n=\Delta(\tau_1)^n\Delta(\tau_2)^n\Delta(\tau_3)^n
\]

and take the constant term in all three variables. The \(G\) contribution vanishes by its weight two in any variable after division. Each \(D_iH_{jk}\) contribution vanishes by weight two in variable \(j\) or \(k\); differentiation in the remaining variable does not change that residue statement.

By (2), the remaining term factors into three one-variable constant terms. Since \(D\Delta=E_2\Delta\),

\[
\Delta^{-n}Df_V=DZ_V+nE_2Z_V,
\qquad
\operatorname{CT}(\Delta^{-n}Df_V)=n\mathcal B_V.
\]

Consequently,

\[
\boxed{
\operatorname{CT}_{q_1,q_2,q_3}
\frac{C}{\mathscr D_n}
=\frac{n\mathcal B_V^3}{72}.
}
\tag{11}
\]

Only the total diagonal restriction (2) was used. No separate genus-two lift, full genus-three Fourier integrality, or integral OPE lattice is needed for this complex identity.

## The exact selected normalization

Define

\[
\boxed{
\mathcal I_n(F)=
\operatorname{CT}\frac{nC}{2\mathscr D_n}.
}
\tag{12}
\]

For the actual form,

\[
\boxed{
\mathcal I_n(F_{V,3})
=\frac{n^2\mathcal B_V^3}{144},
\qquad
\mathcal I_n(F_{V,3})\in\mathbb Z
\ \Longleftrightarrow\
12\mid n\,d_n.
}
\tag{13}
\]

To prove the equivalence, first replace \(d_n\) by \(\mathcal B_V\), since their difference is divisible by twelve. At two, for nonzero \(\mathcal B_V\), put \(a=v_2(n)\), \(b=v_2(\mathcal B_V)\). Then

\[
2a+3b\ge4\quad\Longleftrightarrow\quad a+b\ge2.
\]

Indeed, the three pairs with \(a+b<2\) all violate the first inequality, while each pair with \(a+b\ge2\) satisfies it. At three the corresponding equivalence is

\[
2v_3(n)+3v_3(\mathcal B_V)\ge2
\quad\Longleftrightarrow\quad
v_3(n)+v_3(\mathcal B_V)\ge1.
\]

No other prime occurs in \(144\). If \(\mathcal B_V=0\), both sides of (13) hold directly.

The scalar in (13) has the same integrality condition as the critical-order route's \(n^2d_n^3/144\). They are not identified as equal scalars: (10) retains the complete descendant correction forced by Hodge normalization.

## Finite Fourier expression

Write

\[
F(\Omega)=\sum_{T\ge0}a_F(T)
q_1^{m_1}q_2^{m_2}q_3^{m_3}
\exp(r_{12}w_{12}+r_{13}w_{13}+r_{23}w_{23}),
\]

where \(T_{ii}=m_i\), \(2T_{ij}=r_{ij}\in\mathbb Z\). Also put

\[
\Delta(q)^{-n}=q^{-n}\sum_{s\ge0}e_s q^s,
\qquad e_s\in\mathbb Z.
\]

Equation (12) is the finite functional

\[
\boxed{
\mathcal I_n(F)=\frac n2
\sum_{\substack{T\ge0\\0\le m_1,m_2,m_3\le n}}
e_{n-m_1}e_{n-m_2}e_{n-m_3}
r_{12}r_{13}r_{23}\,a_F(T).
}
\tag{14}
\]

The positive-semidefinite inequalities bound all three \(r_{ij}\), so this sum is finite. This is a concrete selection of the original normalized Fourier coefficients, with no all-order denominator estimate.

For even \(k\), the four effective sign changes of the three homology bases preserve \(a_F(T)\) and the edge product. They act freely when all three \(r_{ij}\) are nonzero. Every other term contributes zero. Grouping (14) by these orbits replaces its coefficient \(n/2\) by \(2n\). In particular, for a form with integral Fourier coefficients,

\[
C\in4\mathbb Z[[q_1,q_2,q_3]].
\tag{15}
\]

For the actual complex form, the needed assertion is only that the weighted sum (14) is integral. If

\[
\mu_n(F)=\operatorname{CT}\frac{C}{4\mathscr D_n},
\]

then its exact formulation is \(\mu_n(F_{V,3})\in(2n)^{-1}\mathbb Z\). Requiring \(\mu_n\) itself to be integral is stronger.

## Why full Fourier integrality is false

If \(F_{V,3}\) had integral Fourier coefficients, (11) and (15) would imply

\[
\frac{n\mathcal B_V^3}{288}\in\mathbb Z.
\tag{16}
\]

This is strictly stronger than Lin–Pei. Gemünden–Keller, [arXiv:1909.09626v1, Theorem 1.1](https://arxiv.org/pdf/1909.09626v1), constructs a strongly rational holomorphic VOA with

\[
c=72,\qquad d_1=0,\qquad d_2=12,\qquad d_3=200.
\]

For this actual target VOA, \(n=3\) and

\[
\mathcal B_V=200-24(12+4)=-184.
\]

Therefore

\[
\begin{aligned}
\operatorname{CT}\frac C{\mathscr D_3}
&=-\frac{778688}{3},\\
\mu_3(F_{V,3})
&=-\frac{194672}{3},\\
\mathcal I_3(F_{V,3})
&=-389344\in\mathbb Z.
\end{aligned}
\tag{17}
\]

Thus the canonical genus-three Siegel form of this VOA cannot have integral Fourier coefficients. More strongly, no integral genus-three Siegel form with the same total diagonal restriction can exist. This example is used only to reject the proposed universal integrality premise; it is not a new family check of Lin–Pei.

The formal characters \(j^n+6\) from the genus-two note also have no integral genus-three lift with the required total diagonal restriction when \(n\) is odd. Their \(\mathcal B\) has valuation one at two, so the right side of (16) has negative dyadic valuation. Genus three therefore detects precisely a defect that survives the integral genus-two comparison, but demanding all Fourier coefficients to be integral would exclude an actual VOA as well.

## Remaining source question

The general analytic and modular construction now supplies the exact finite functional (14). The remaining assertion is that the actual VOA OPE and sewing data make this selected sum integral after its original factor \(n/2\). Full coefficientwise integral descent cannot supply that assertion universally, by (17).

The two viable interfaces are a direct arithmetic argument for the selected Fourier moment, or a complete Ward/sewing comparison with the corrected critical trace. Such a comparison must preserve (10), all inverse-Gram coevaluations, the Heisenberg normalization, and the conversion from sewing parameters to period coordinates. Identifying an unnormalized genus-three graph does not establish (13).
