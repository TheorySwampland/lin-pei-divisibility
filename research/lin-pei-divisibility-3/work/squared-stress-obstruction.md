# The squared evaluated stress obstruction

The ninth-batch target is
\[
nf_V^2\nu=0
\quad\Longleftrightarrow\quad
\mathcal T_2=\frac{nD^2}{12}\in R,
\qquad D=\dim V_n,
\]
with the actual vacuum square \(f_V^2\). The stress extension still has class \(n\nu\), not \(2n\nu\). The latter is the diagonal stress anomaly of \(V\otimes V\) and loses a factor two.

Two new full-source relations are constructed below. Multiplying the actual primal kernel by stress gives a complete covariance and central-contact formula. Independently, the original literal holomorphic circle witness lifts to the cross-stress state \(\omega\otimes\omega\) with one clearing factor, rather than its square. The companion [doubled primary calculation](squared-stress-primary-source.md) constructs an integral weight-four primary and computes its evaluated terminal coefficient. These are author derivations awaiting independent review. No universal source lift, full genus-two Fourier integrality, or new integral physical pairing is assumed.

## Normalization and the actual kernel

Use the full-coordinate primal seed over a DVR \(R\) above two or three, with
\[
P(q)=\sum_{m\ge0}d_mq^m,\qquad
\phi(q)=\prod_{r\ge1}(1-q^r)^{24n},\qquad
f=f_V=\phi P,\qquad \Theta=q\partial_q.
\]
The raw primal evaluator is \(\mathsf Z\), with \(\mathsf Z(\mathbf1)=P\) and
\(\mathsf Z(\omega)=\Theta P\). All mode and Hasse relations are those of the actual full current source.

The preceding batch constructed the regular global kernel section
\[
\mathcal K_V
=f(\omega-nb_2\mathbf1)-\mathcal D_{12n}f\,\mathbf1.
\]
In the minimal Tate frame it is
\[
\mathcal K_V=\phi K,\qquad
K=P\omega-(\Theta P)\mathbf1,\qquad
\mathsf Z(K)=0.
\tag{1}
\]
Here \(\mathcal D_k=\Theta-(k/12)E_2\) is the Serre derivative. The integral Weierstrass formula and full coordinate law are retained from [evaluated-stress-descent.md](evaluated-stress-descent.md#an-integral-kernel-section-on-the-full-weierstrass-chart).

The product of two primal vacuum maps already supplies \(f^2\). It does not supply an integral value on the divided stress. On \(V\otimes V\), the correct selected insertion is
\[
\frac{\omega\otimes\mathbf1}{12},
\qquad
\sigma_{V\otimes V}\!\left(\frac{\omega\otimes\mathbf1}{12}\right)
=\frac{f\,\mathcal R f}{12},
\]
where \(\mathcal Rf\) is the actual Weierstrass stress value. Replacing it by
\((\omega\otimes\mathbf1+\mathbf1\otimes\omega)/12\) doubles the anomaly. The physical two-marked Ward/cap comparison is developed separately by the sewing branch; no identification of its two original dual marks is made here.

## Exact multiplication of the kernel

Put
\[
S_j(q)=\sum_{r\ge1}\frac{r^j q^r}{1-q^r}.
\]
The actual logarithmic Ward operator is
\[
\nabla_{\mathrm{raw}}
=\Theta_{\mathrm{coeff}}+
L_{-2}+2L_{-1}+L_0-\sum_{j\ge0}\kappa_jL_{j-1}.
\]
Its coefficients on the stress state satisfy
\[
\kappa_1=2S_1,\qquad
\kappa_3=\frac{S_3-S_1}{3}.
\]
The latter is integral because \(r^3-r\) is divisible by three for every integer \(r\). Since \(L_1\omega=0\) and \(L_2\omega=12n\mathbf1\), the complete state formula is
\[
\mathcal A(q)\omega
=\omega_{-1}\omega+2T\omega
+(2-4S_1)\omega-4n(S_3-S_1)\mathbf1.
\tag{2}
\]
The full Ward intertwiner and \(o(T\omega)=-2o(\omega)\) therefore give
\[
\boxed{
\mathsf Z(\omega_{-1}\omega)
=\Theta^2P+(2+4S_1)\Theta P
+4n(S_3-S_1)P.
}
\tag{3}
\]
Every term in (3) comes from the actual operator (2); the last term is the original central return.

Multiplication of (1) by the actual mode \(\omega_{-1}\) now gives
\[
\boxed{
\begin{aligned}
\mathsf Z(\omega_{-1}K)
={}&P\Theta^2P-(\Theta P)^2\\
&+(2+4S_1)P\Theta P
+4n(S_3-S_1)P^2.
\end{aligned}
}
\tag{4}
\]
Thus this product is not another evaluator-kernel relation. The expression is the actual two-copy trace of the integral state
\[
(\omega_{-1}\omega)\otimes\mathbf1-\omega\otimes\omega.
\tag{5}
\]
It is not a replacement of a physical two-point contraction by an abstract product of traces.

There is an exact state-level correction to the multiplication:
\[
\begin{aligned}
\omega_{-1}K-\nabla_{\mathrm{raw}}K
={}&-2P\,T\omega
-\bigl((2-4S_1)P+\Theta P\bigr)\omega\\
&+\bigl(\Theta^2P+4n(S_3-S_1)P\bigr)\mathbf1.
\end{aligned}
\tag{6}
\]
The Ward derivative of \(K\) remains in the kernel; evaluating the complete right side yields (4). Formula (6) identifies the actual descendant and vacuum terms that must accompany any use of primal multiplication.

At the squared critical degree, the covariance part has no middle contribution:
\[
[q^{2n}]\bigl(P\Theta^2P-(\Theta P)^2\bigr)
=4\sum_{a=0}^{n-1}(n-a)^2d_a d_{2n-a}.
\tag{7}
\]
The original \(D^2\) term instead occurs in the remaining contact \(2P\Theta P\), with coefficient \(2nD^2\), together with the explicitly retained off-critical and Eisenstein terms. Discarding the latter does not produce an evaluated boundary for \(nf^2\nu\).

The same failure is already visible in the positive mode:
\[
K_3K=12nP^2\mathbf1.
\tag{8}
\]
Both inputs have zero one-point evaluation, but their third product retains the central return. A current coinvariant kernel is not a mode ideal. The multipoint Ward comparison must retain these returns.

## A literal one-factor holomorphic witness

Let
\[
\alpha\omega=\sum_i u_i\circ v_i,\qquad
0\ne\alpha\in R,
\tag{9}
\]
be the original complete integral holomorphic state witness, with its clearing factor retained. For homogeneous \(u\) of weight \(h\),
\[
u\circ v=\operatorname{Res}_z(1+z)^h z^{-2}Y(u,z)v.
\]
In the actual tensor VOA,
\[
Y(u\otimes\mathbf1,z)(v\otimes\omega)
=Y(u,z)v\otimes\omega.
\]
Hence the original witness lifts literally to
\[
\boxed{
\alpha(\omega\otimes\omega)
=\sum_i(u_i\otimes\mathbf1)\circ(v_i\otimes\omega).
}
\tag{10}
\]
There is no extra circle contact in (10), because the first tensor insertion is the vacuum in the second factor. In particular, the source requires one \(\alpha\), not \(\alpha^2\).

Taking the full trace on \((V\otimes V)_{2n}\), with every grade summand retained, gives
\[
\boxed{
\alpha\sum_{a+b=2n}ab\,d_a d_b
=\sum_i\sum_{a+b=2n}
b\,d_b\,\operatorname{Tr}_{V_a}o(u_i\circ v_i).
}
\tag{11}
\]
The original nonzero-mode returns are inside the right-hand traces. Only zero energy shift in the second factor contributes to this closed trace. Formula (11) does not assert that a circle product has zero trace on an excited grade.

The middle term on the left is \(\alpha n^2D^2\). Its remaining terms are
\(2\alpha\sum_{a<n}a(2n-a)d_a d_{2n-a}\).
Thus the actual multiplication has improved the clearing cost but has not removed either \(\alpha\) or the off-critical contribution. A scalar division by \(\alpha\) is not supplied by holomorphicity of the generic fiber.

## An integral primary for the actual square

The [companion calculation](squared-stress-primary-source.md) starts with the literal anti-diagonal state
\[
p=\omega\otimes\mathbf1-\mathbf1\otimes\omega.
\]
It is primary of weight two for the total Virasoro action of \(V\otimes V\), has zero one-point trace, and has the complete singular OPE
\[
p_3p=24n\mathbf1,\qquad p_2p=0,\qquad
p_1p=2\Omega,\qquad p_0p=T\Omega.
\tag{12}
\]
Its square is invariant under factor exchange and need not have zero trace.

Let \(A^{(i)}\) and \(B^{(i)}\) be the states \(L_{-2}^2\mathbf1\) and
\(L_{-4}\mathbf1\) in the \(i\)-th copy. The full positive-mode projection gives the integral primary
\[
\boxed{
R_p=30n(A^{(1)}+A^{(2)})
-(60n+11)(\omega\otimes\omega)
-18n(B^{(1)}+B^{(2)}).
}
\tag{13}
\]
This is one quarter of \((120n+11)\) times the usual primary projection of \(p_{-1}p\). The displayed expression proves the factor-four cancellation in the actual tensor order. The remaining primary-projector denominator \(120n+11\) is a unit at both two and three.

The physical norm is
\[
B(R_p,R_p)=(12n)^2(120n+11)(60n+11).
\tag{14}
\]
The two parenthesized factors are local units. Nevertheless \(R_p/(12n)\) is not integral in the product order: its \((2,2)\) component is a unit times
\((\omega\otimes\omega)/(12n)\), and the conformal tensor is primitive. Thus (13) supplies integral primary projection without an integral unit-norm physical cap.

There is a literal decomposition retaining the full original circle witness:
\[
\begin{aligned}
R_p={}&30n\sum_{i=1}^2\omega_i*\omega_i+6n\Omega
-(60n+11)(\omega\otimes\omega)\\
&-33n\sum_{i=1}^2\omega_i\circ\mathbf1
-9n\sum_{i=1}^2(T\omega_i)\circ\mathbf1.
\end{aligned}
\tag{15}
\]
The special descendant circle rows in (15) have zero one-point trace. Multiplying (15) by the original \(\alpha\), equations (9)–(10) replace the cross term by its literal circle sum and the star term by
\(\sum_\ell(u_\ell\circ v_\ell)*\omega\) in its copy. These are actual finite state sums, but the star rows are not declared integral Ward boundaries or zero elliptic traces. Their full evaluation is
\[
\mathsf Z(\omega*\omega)
=\Theta^2P+4S_1\Theta P+4n(S_3-S_1)P.
\tag{16}
\]
Keeping (16) recovers the complete primary trace, rather than removing the square coefficient.

## The surviving evaluated primary coefficient

Put \(k=12n\), and let \(F_p=\phi^2\mathsf Z_{V\otimes V}(R_p)\). The complete source calculation gives
\[
\boxed{
F_p
=60n f\,\mathcal D_{k+2}\mathcal D_k f
-(60n+11)(\mathcal D_k f)^2+n^2c_4f^2.
}
\tag{17}
\]
The second Serre derivative is multiplied by \(60n\), so its possible denominator six is cleared. More fundamentally, (13) and the actual evaluator prove integrality before modular rewriting.

Write
\[
f=\sum_{i=0}^n a_i c_4^{3(n-i)}\Delta^i,\qquad
F_p=\sum_{i=0}^{2n}r_i c_4^{3(2n-i)+1}\Delta^i.
\]
The exact last coefficient is
\[
\boxed{r_{2n}=n^2a_n^2-69120n\,a_na_{n-1}.}
\tag{18}
\]
The neighboring term comes from the second derivative of \(c_4^3\Delta^{n-1}\) and cannot be dropped in an exact equality. It is divisible by twelve.

Consequently the actual primary image has the cohomology relation
\[
\boxed{
\frac{F_p}{c_4}\nu=n^2f^2\nu.
}
\tag{19}
\]
The scalar modular quotient \(F_p/c_4\) is integral. Its vanishing after multiplication by \(\nu\) has not been proved. The statement \(F_p\nu=0\) alone only uses \(c_4\nu=0\), and cancellation of \(c_4\) in this torsion module is invalid. If \(n\) is a local unit, (19) reaches exactly the square obstruction up to that unit. If \(v_2(n)=1\), the extra factor \(n\) can erase the remaining binary condition.

This gives an explicit full-source primary whose normalized trace retains the desired coefficient. The source projection, norm and circle witness are now fixed. Its modular integrality alone adds no constraint: the expression (17) is an integral cuspidal form for every integral weight-\(12n\) vacuum form, because the derivative denominators are cleared as above. An additional relation must control this actual primary or its retained starred circle rows.

## A complete critical spectral subtraction

On \(W_{2n}=(V\otimes V)_{2n}\), the operator
\[
Q=\frac{L_0^{(1)}-L_0^{(2)}}2
\]
has the integer eigenvalue \(j-n\) on \(V_j\otimes V_{2n-j}\). The companion note proves the full operator identity
\[
\boxed{
o(R_p)
=n^2I+(120n+11)Q^2
+60n\mathcal N-(60n+11)\mathcal C,
}
\tag{20}
\]
where
\[
\mathcal N=\sum_{r>0}
(L_{-r}^{(1)}L_r^{(1)}+L_{-r}^{(2)}L_r^{(2)}),
\]
\[
\mathcal C=\sum_{r>0}
(L_{-r}^{(1)}L_r^{(2)}+L_r^{(1)}L_{-r}^{(2)}).
\]
All sums are finite on this grade. The cross return \(\mathcal C\) changes the individual factor grades, so its ordinary trace is zero. It remains part of the actual operator and must be retained in a physical cap comparison.

There is a useful completed scalar subtraction:
\[
\boxed{
24\mid\operatorname{Tr}_{W_{2n}}Q^2
=2\sum_{j=0}^{n-1}(n-j)^2d_jd_{2n-j}.
}
\tag{21}
\]
For its exact modular derivation, write \(Z=P_V(j)\) and use
\[
(\Theta Z)^2
=c_4j(j-1728)(P'_V(j))^2,\qquad
\operatorname{CT}(\Theta Z)^2=-\operatorname{Tr}Q^2.
\]
The polynomial has no constant term, and
\(\operatorname{CT}(c_4j^m)\in24\mathbb Z\) for \(m>0\). Thus the off-critical covariance in (7) is divisible by forty-eight. This is an actual integer-spectrum subtraction, but it contains no middle \(D^2\) contribution.

One can now subtract every descendant contact explicitly. Define the integral, \(q\)-dependent primal tensor state
\[
\mathcal Y(q)
=A^{(1)}-\omega\otimes\omega
-4S_1\omega_1-4n(S_3-S_1)\mathbf1.
\tag{22}
\]
Equations (3)–(4) give
\[
\mathsf Z_{V\otimes V}(\mathcal Y)
=P\Theta^2P-(\Theta P)^2+2P\Theta P.
\]
Put \(E=[q^{2n}]P^2\). The existing character identity gives
\(E-D^2\in24\mathbb Z\), while (21) controls the covariance. Therefore
\[
\boxed{
\frac1{24}[q^{2n}]\mathsf Z_{V\otimes V}(\mathcal Y)
-\frac{nD^2}{12}
=\frac{\operatorname{Tr}Q^2}{12}
+\frac{n(E-D^2)}{12}\in2\mathbb Z.
}
\tag{23}
\]
This identifies all terms removed from the weaker selected scalar by an actual primal multiplication calculation. It does not assert that \(\mathcal Y/24\) is integral or that its selected trace is integral. The latter is precisely the remaining arithmetic content.

## The central cube contact

The ninth-batch [restricted conformal-tail construction](restricted-conformal-tail.md) supplies a new actual relation: in characteristic three the state
\(C_3=L_{-2}^3\mathbf1\) is central in the full special-fiber vertex algebra, and its positive central ideal has zero primal trace. The following bounded calculation tests that relation on the actual primary (13). It retains the ordinary-state lift over \(R\) and computes the entire first divided contact, rather than inferring a second factor of three from centrality modulo three.

First let \(b\) be any actual integral primary of weight four in a VOA of total central charge \(48n\), and put
\[
a=(L_{-2}^3\mathbf1)_{-1}(L_{-2}b).
\]
Every mode here belongs to that total Virasoro algebra. Write
\(L_{[r_1,\ldots,r_s]}=L_{-r_1}\cdots L_{-r_s}\).
The complete normal-product expansion is
\[
\boxed{
a=L_{[2,2,2,2]}b+3\mathcal R_n b,
}
\tag{24}
\]
where
\[
\begin{aligned}
\mathcal R_n={}&
2L_{[3,2,2,1]}+8L_{[3,3,2]}+L_{[4,2,1,1]}
+12L_{[4,2,2]}+8L_{[4,3,1]}\\
&+6(4n+3)L_{[4,4]}+20L_{[5,2,1]}
+48(n+1)L_{[5,3]}+6L_{[6,1,1]}\\
&+4(12n+23)L_{[6,2]}
+2(24n+43)L_{[7,1]}
+12(40n+29)L_{[8]}.
\end{aligned}
\tag{25}
\]
Some coefficients in (25) are units modulo three. Thus their effect cannot be discarded after dividing (24) by three.

For completeness, (24) is obtained by the literal normal-product formula
\[
(\omega_{-1}u)_m
=\sum_{j\ge0}L_{-2-j}u_{m+j}
+\sum_{j\ge0}u_{m-1-j}L_{j-1}.
\tag{26}
\]
Apply (26) twice and normal-order using the Virasoro bracket, with
\(L_0b=4b\) and \(L_jb=0\) for \(j>0\). Every sum is finite on the indicated level. The thirteen resulting level-eight PBW terms give (24)–(25); no cross-factor projection is involved.

Use the good CM model and notation of [cm-primary-evaluation-ideal.md](cm-primary-evaluation-ideal.md#good-coordinate-correction). Write
\[
F_b=c_4G,\qquad
G=\lambda_0\Delta^{2n}+c_4^3H,\qquad
G_0=G(E,\eta),\quad H_0=H(E,\eta).
\]
The geometric convention is \(c_6(E,\eta)=-96\beta\), \(\beta^2=-3\). In the additive coordinate put
\[
U=\Phi(L_{-2}b)=-32\beta G_0,\qquad
V=\Phi(L_{-2}^4b)
=-\frac{2048}{7}(2n+5)G_0+2^{23}\cdot27H_0.
\]
At this weight the only relevant nonzero outgoing Weierstrass coefficient is
\(\mathcal E_6=c_6/30240=-\beta/315\). The ordinary residue Ward relation gives, for \(3\le m\le7\),
\[
\Phi(L_{-m}u)=-\gamma_m\mathcal E_6\,\Phi(L_{6-m}u),
\qquad
(\gamma_3,\gamma_4,\gamma_5,\gamma_6,\gamma_7)=(5,-10,10,-5,1),
\]
with higher terms annihilating the states of the retained level. Translation residues handle a leftmost \(L_{-1}\). Applied to (24), these identities give the complete additive value
\[
\Phi(a)=V+(8640n+9360)\mathcal E_6U.
\tag{27}
\]

The good-coordinate change contributes
\[
v_6L_6+\frac{v_2v_4}{2}(L_2L_4+L_4L_2)
+\frac{v_2^3}{6}L_2^3,
\qquad
v_2=\frac{\beta}{3},\quad
v_4=-\frac12,\quad
v_6=-\frac{43\beta}{126}.
\]
These are the exact finite terms that can reach the nonzero level-two value \(U\). The level-zero value of \(b\) and all other relevant additive CM weights vanish. Combining this correction with (27) gives the actual good-coordinate primal evaluation
\[
\boxed{
\ell(a)
=-6144(96n^3+3888n^2+7483n+2891)G_0
+2^{23}\cdot27H_0.
}
\tag{28}
\]
All rational auxiliary-coordinate denominators have canceled in (28).

The accepted fourth-descendant formula, with central parameter \(2n\), is
\[
\ell(L_{-2}^4b)
=-6144(96n^3+396n^2+508n+201)G_0
+2^{23}\cdot27H_0.
\]
Their exact divided difference is
\[
\boxed{
\frac{\ell(a)-\ell(L_{-2}^4b)}3
=-2048(3492n^2+6975n+2690)G_0
\equiv-G_0\pmod{3R}.
}
\tag{29}
\]
In particular,
\[
\frac{\ell(L_{-2}^4b)}3\equiv nG_0,\qquad
\frac{\ell(a)}3\equiv(n-1)G_0\pmod{3R}.
\tag{30}
\]

For \(b=R_p\), equations (18) and \(\Delta(E,\eta)=16\) give
\[
G_0\equiv n^2a_n^2\pmod{3R}.
\]
The isolated divided fourth descendant therefore detects
\(n^3a_n^2\equiv na_n^2\), the ternary square obstruction. The full central-cube product has the different value in (30). Centrality and zero trace modulo three give the already present first factor of three; they do not justify deleting the correction (29) or dividing the zero relation once more.

Even when \(n\equiv1\pmod3\), so (28) has an extra factor of three, its outgoing correction still has residue \(-G_0\). Thus the actual new central relation has been intersected with the integral primary source, but it does not yield an additional congruence on \(a_n\) in this calculation.

## Scope of the derived lift and the remaining boundary

The [mixed-characteristic current construction](derived-current-bockstein.md) supplies a compatible derived representative of the same square contact. With \(d\varepsilon=12\), the actual chart relation
\(\delta\omega_i=12n r_{ij}[\mathbf1]\) gives the closed Koszul/Čech element
\[
\{\omega_i\}-n\varepsilon\{r_{ij}[\mathbf1]\}.
\]
Using only \(\omega\otimes\mathbf1\) in the doubled source evaluates this element against the actual vacuum square \(f^2\). Its secondary class is \(nf^2\nu\). The derived central homotopy is constructed, but its existence does not make that secondary class zero or justify an integral divided-stress lift.

The new conclusions of this branch are the complete multiplication defect (4)–(8), the one-factor holomorphic lift (10), the integral primary and its retained star witness (13)–(19), the actual spectral subtraction (20)–(23), and the completed central-cube contact (24)–(30). These improve the source and identify exactly which descendant and off-critical terms are already integral. The new full-center relation retains the unit correction (29) after the first division by three.

No evaluated boundary for \(nf^2\nu\) has been constructed. The original clearing factor, the primary trace divided by its annihilating modular factor, and the physical cap normalization remain genuine interfaces. The two-marked sewing branch retains the original mixed coevaluation and both endpoint corrections; none of the computations here replaces that comparison by a product of independent scalar traces.
