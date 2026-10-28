# Higher mode completion of the critical OPE

The critical OPE curvature has an actual strict Lie completion by complete creation and opposite-annihilation paths through the vacuum. This construction retains all critical descendants and every automorphism multiplicity. Its original exterior duality produces a concrete Casimir homotopy, but also exposes the arithmetic limitation: the fundamental returned Casimir is \((D-1)I/2\), and the adjoint exterior homotopy has multiplier \(D-2\). On the residual even-\(D\) branch, neither observation removes the selected bit. The actual doubled return has trace \(D(D-1)^2/4\), integral exactly when \(4\mid D\).

The companion [OPE transfer calculation](critical-ope-transfer.md) provides a different actual source map: a midpoint residue descends through relative translation and recovers the critical quasiprimary product with an explicit scalar. It also detects a nonzero stress contact on the boundaries of the uncorrected coefficient map. Neither construction gives an integral alternating index or a null-homotopy of the selected arithmetic obstruction. These are author derivations awaiting independent review.

## The complete vacuum return

Let \(P=V_n\), \(D=\dim P\), and let \(B\) be the original normalized invariant symmetric form. No quasiprimary restriction is imposed on \(P\). For \(b\in P\), the adjoint of its creation mode is the literal finite expression

\[
\boxed{
F_b:=(b_{-1})^\dagger\big|_P
=(-1)^n\sum_{j\ge0}\frac1{j!}
(L_1^jb)_{2n-j-1}\Big|_P.
}
\tag{1}
\]

Each term has target \(V_0\). The formula follows from the invariant-form identity in [Carpi–Kawahigashi–Longo–Weiner, Section 4.3, equations (78)–(80)](https://arxiv.org/html/1503.01260v4#S4.SS3), translated to ordinary VOA mode indices. Only the algebraic bilinear-form identity is used; unitarity is not assumed. Creation and adjunction give exactly

\[
F_b(v)=B(b,v)\mathbf1.
\tag{2}
\]

Thus the complete returned map

\[
E_{a,b}=a_{-1}F_b:P\longrightarrow V_0\longrightarrow P
\tag{3}
\]

is an actual two-step mode operation. It obeys

\[
E_{a,b}^\dagger=E_{b,a},\qquad
E_{a,b}E_{c,d}=B(b,c)E_{a,d}.
\tag{4}
\]

All terms in (1) remain. In particular, replacing \(F_b\) by only the top pole \((-1)^nb_{2n-1}\) is valid for quasiprimary \(b\), but not for an arbitrary descendant in \(P\). The latter replacement would change the original pairing.

The factorials in (1) and the original dual-state conductors below remain part of the source. These are characteristic-zero mode identities; no preservation of an integral seed by every separately displayed adjoint summand is assumed.

Define the actual alternating source map

\[
\boxed{
K:\Lambda^2P\longrightarrow\operatorname{End}(P),
\qquad K(a\wedge b)=E_{a,b}-E_{b,a}.
}
\tag{5}
\]

Every output is skew for the original form. Composition of the complete paths (4) gives

\[
\begin{aligned}
[K_{a,b},K_{c,d}]={}&
B(b,c)K_{a,d}-B(a,c)K_{b,d}\\
&-B(b,d)K_{a,c}+B(a,d)K_{b,c}.
\end{aligned}
\tag{6}
\]

The image is the orthogonal Lie algebra \(\mathfrak g=\mathfrak{so}(P,B)\). Equation (6), rather than an arbitrary matrix choice, is its source realization here. The construction is equivariant under every seed automorphism, with the full exterior representation as its parameter space.

For an operation on the full graded seed, retain the actual vacuum-channel projection \(p_0\) and define \(\widetilde E_{a,b}=a_{-1}p_0F_b\). Since \(F_b\) has degree \(-n\), this extension is exactly (3) on \(V_n\) and is zero on every other grade. The projector is the grade-zero component of the actual grading coaction; it is not obtained by assuming a perfect critical lattice. On the full two-copy exterior grade it gives the actual decomposition

\[
\mathcal A_{2n}
=\bigoplus_{r<n}V_r\otimes V_{2n-r}
\ \oplus\ \Lambda^2P.
\tag{6a}
\]

The diagonal action of these extended vacuum returns is zero on the entire off-critical sum. That sum has dimension \(12\gamma\), as in [the exterior source](dyadic-exterior-correction.md). It is retained as a trivial coefficient module, not deleted as a contractible space. Thus the completed Lie operation on the full physical carrier has that additional kernel. The analogous ordinary positive-flip carrier also retains all its off-critical states; no unproved identification of its pairing with the magnetic twisted pairing is made.

## What this completion does to the OPE curvature

Retain \(Q_n=\ker L_1\cap V_n\), its original orthogonal projector \(\pi_n\), and the critical product \(\mu(a,b)=\pi_n(a_{n-1}b)\) from [the exterior OPE note](critical-exterior-parity.md). Extend \(A_a=\pi_no(a)\pi_n\) by zero on the descendant complement. It is a specified skew endomorphism of the full space \(P\).

For any such actual skew map \(A\), the original dual bases \(u_i,u^i\) of \(P\) satisfy

\[
\boxed{2A=\sum_iK_{Au_i,u^i}.}
\tag{7}
\]

Indeed the two rank-one sums in (5) are respectively \(A\) and \(A^\dagger=-A\). This identity also applies to the full curvature

\[
R(a,b)=[A_a,A_b]-A_{\mu(a,b)}.
\tag{8}
\]

Consequently the higher-state zero modes and descendant returns in the previous expression for \(R\) are genuine elements of the Lie completion (6). Their Jacobi identity is the ordinary commutator identity of complete mode paths. This does not make \(R\) zero: the curvature is retained as an additional operation. The map \(a\mapsto A_a\) is not thereby made a representation of the projected product \(\mu\).

There is a new explicit three-input coherence. Put

\[
J(a,b,c)=\mu(\mu(a,b),c)+\mu(\mu(b,c),a)+\mu(\mu(c,a),b).
\]

Expanding the Jacobi identity of the operators \(A_a\) gives

\[
\boxed{
\sum_{\mathrm{cyc}}
\left([A_a,R(b,c)]-R(\mu(a,b),c)\right)
=A_{J(a,b,c)}.
}
\tag{9}
\]

Every entry is a complete actual mode word through the original critical and descendant spaces. Its ordinary scalar trace is zero, since each term is skew or a commutator. Thus this linear traced coherence supplies no new scalar cancellation of \(\binom D2\). A nontrivial selected quadratic trace must retain the original coevaluation normalization, computed next.

## The physical exterior Gram fixes the factor two

The actual negative-flip embedding is

\[
\iota(a\wedge b)=a\otimes b-b\otimes a.
\]

Its inherited tensor form is

\[
H(a\wedge b,c\wedge d)
=2\left(B(a,c)B(b,d)-B(a,d)B(b,c)\right).
\tag{10}
\]

The complete vacuum returns have the exact trace pairing

\[
\boxed{
\operatorname{Tr}_P(K_{a,b}^\dagger K_{c,d})
=H(a\wedge b,c\wedge d).
}
\tag{11}
\]

Thus the physical factor two is also the original trace normalization of these actual operations. With \(w_{ij}=u_i\wedge u_j\) for \(i<j\), the \(H\)-dual is \(w^{ij}=\tfrac12u^i\wedge u^j\). No perfect exterior form is substituted for (10).

Close one pair of these actual source maps with that physical coevaluation:

\[
\boxed{
\mathcal C_P
=\sum_{i<j}K(w_{ij})^\dagger K(w^{ij})
=-\frac12\sum_{i<j}K_{u_i,u_j}K_{u^i,u^j}.
}
\tag{12}
\]

Using only (4) and the original dual-basis identity gives

\[
\sum_{i<j}K_{u_i,u_j}K_{u^i,u^j}=-(D-1)I_P,
\]

and hence

\[
\boxed{
\mathcal C_P=\frac{D-1}{2}I_P,
\qquad
\operatorname{Tr}_P\mathcal C_P=\binom D2.
}
\tag{13}
\]

These are original mode returns with a specified physical dual closure. They are not inferred by declaring an abstract alternating space perfect.

## The selected doubled return and its integral boundary

Composing the complete returns (12), retaining both physical coevaluations, gives

\[
\boxed{
\operatorname{Tr}_P(\mathcal C_P^2)
=\frac{D(D-1)^2}{4}.
}
\tag{14}
\]

On the residual branch \(D>0\) even, \(D-1\) is a dyadic unit. Therefore the scalar (14) is integral exactly when \(4\mid D\), and its class modulo the dyadic DVR is

\[
\left[\operatorname{Tr}_P(\mathcal C_P^2)\right]
=\left[\frac12\binom D2\right].
\tag{15}
\]

Indeed their difference is \(D(D-1)(D-2)/4\), an integer for even \(D\). Multiplying (15) by odd \(n\) gives the same remaining half-class as the labelled exterior coefficient in [the physical source](physical-grading-sphere-source.md).

There is an unavoidable operator-level limitation for this proposed index. Equation (13) shows that \(\mathcal C_P\) cannot preserve any nonzero finite free dyadic lattice in \(P\) when \(D\) is even: its scalar is a dyadic unit divided by two. This failure persists even if every other Gram conductor is absent. Its trace is nevertheless the integer \(\binom D2\), so trace integrality at the first return does not imply integrality at the second return.

Clearing the physical factor gives \(2\mathcal C_P=(D-1)I_P\). Its trace is \(2\binom D2\), retaining exactly the mod-four coefficient whose annihilation is required. This does not establish an integral parity index. It identifies the missing integral assertion in an actual source construction.

## A genuine Casimir homotopy from the mode paths

The Lie completion gives an actual Chevalley–Eilenberg complex \(C^\bullet(\mathfrak g,M)\) for each of its supplied representations \(M\). Its differential uses the bracket (6) and the action of the same returned mode maps. For \(x_I=K(w_I)\), \(x^I=K(w^I)\), define

\[
\boxed{
h_M=-\sum_I\rho(x_I)\,\iota_{x^I}.
}
\tag{16}
\]

Here \(\iota_xf(x_1,\ldots,x_{k-1})=f(x,x_1,\ldots,x_{k-1})\). The sums use exactly the physical dual in (10). This is a concrete higher map, and the full differential satisfies

\[
\boxed{
dh_M+h_Md
=-\sum_I\rho(x_I)\rho(x^I).
}
\tag{17}
\]

To verify it, use the Cartan identity \([d,\iota_x]=\rho(x)-\sum_a\epsilon^a\iota_{[x,e_a]}\). Commuting \(d\) through \(\rho(x_I)\) supplies \(\sum_a\epsilon^a\rho([e_a,x_I])\). Those two cross sums cancel by invariance of the original dual tensor \(\sum_Ix_I\otimes x^I\). The remaining term is precisely (17). Thus no unspecified higher homotopy is invoked.

For the fundamental coefficient space \(M=P\), equation (17) is \((D-1)I/2\). For the actual exterior coefficient space \(M=\Lambda^2P\), with the induced diagonal action, it is

\[
\boxed{dh_{\Lambda^2P}+h_{\Lambda^2P}d=(D-2)I.}
\tag{18}
\]

Equivalently, on the actual Lie image, the associated complete triple return is

\[
-\frac12\sum_{i<j}
[K_{u_i,u_j},[K_{u^i,u^j},X]]=(D-2)X.
\tag{19}
\]

This applies in particular to every curvature operation (8). It multiplies that operation rather than making it vanish. On the residual branch, \(D-2\) is even, or is zero when \(D=2\). Its scalar inverse is not integral; an integral normalized contraction would require an additional divisibility statement for the complete homotopy, which is not supplied by (18). Rescaling the invariant form to make the Casimir one moves the same denominator into the physical dual tensor.

With the full coefficient module \(\mathcal A_{2n}\) of (6a), the right side is \((D-2)\) times projection to the middle exterior summand and is zero on the retained off-critical sum. In particular even a characteristic-zero contraction of the middle coefficient complex would not make the full carrier acyclic.

The fundamental coefficient complex has a different normalization: formally \(2h_P/(D-1)\) is a contraction. Its factor two can cancel the explicit exterior half when the other original dual conductors are controlled. This observation is not excluded here, but that complex does not identify its cohomology or index with \(\Lambda^2P\), and it does not prove evenness of (13). No blanket assertion that all Casimir contractions are arithmetically obstructed is intended.

## The symmetric coefficient space is also retained

Let \(\sigma\) be the ordinary flip on \(P\otimes P\), and let

\[
Q_B(a\otimes b)=B(a,b)\sum_i u_i\otimes u^i.
\]

The same actual diagonal mode action gives the tensor Casimir

\[
\boxed{
\mathcal C_{P\otimes P}=(D-1)I+\sigma-Q_B.
}
\tag{20}
\]

This follows by expanding each diagonal return and retaining its cross term; \(\sum_{i<j}K_{u_i,u_j}\otimes K_{u^i,u^j}=Q_B-\sigma\). Its exterior restriction is (18), while its positive-flip restriction is

\[
\mathcal C_+=DI-Q_B.
\tag{21}
\]

It vanishes on the original contraction line and acts by \(D\) on its trace-free complement. No symmetric or exterior multiplicity is removed. Over a dyadic lattice the positive-flip space is kept literally as the invariant tensor lattice, rather than being identified with the symmetric quotient by division by two. The original dual in \(Q_B\) remains visible.

The selected exterior trace of the higher homotopy is \((D-2)\binom D2\); it is automatically even when \(D\) is even, regardless of the missing parity of \(\binom D2\). Recovering that parity from this trace would require dividing by its even multiplier. The corresponding symmetric trace also has the full contraction-line correction (21).
In fact, writing \(D=2d\) gives the stronger exact values

\[
\begin{aligned}
\operatorname{Tr}_{\Lambda^2P}\mathcal C_{\Lambda^2P}
&=2d(d-1)(2d-1)\in4\mathbb Z,\\
\operatorname{Tr}_{(P\otimes P)^+}\mathcal C_+
&=2d(d+1)(2d-1)\in4\mathbb Z.
\end{aligned}
\tag{22}
\]

Thus these complete higher traces vanish modulo four in both possible parity cases for \(\binom D2\). Their vanishing does not annihilate the different retained coefficient \(2\binom D2\bmod4\).

## An actual OPE transfer through relative homology

For odd \(n\ge3\), the [companion construction](critical-ope-transfer.md) uses the complete midpoint OPE and the actual relative translation:

\[
\mathcal M_z(a\otimes b)=e^{-zT/2}Y(a,z)b,
\qquad
\mathsf D=T\otimes1-1\otimes T,
\qquad
\boxed{\mathcal M_z\mathsf D=2\partial_z\mathcal M_z.}
\tag{23}
\]

Its literal finite contraction \(h_N\) satisfies \(\mathsf Dh_N=1-\Pi_N\) and \(h_N\mathsf D=1\) on the positive source grades. Therefore the actual corrected OPE map is

\[
\mathcal M_z\Pi_N
=\mathcal M_z-2\partial_z(\mathcal M_zh_N).
\tag{24}
\]

This displays the complete derivative contact introduced by passing to relative homology. It does not declare every selected coefficient unchanged.

There is also a positive residue lift. Put \(n=2k+1\) and

\[
\mathcal R_{2n}(a\otimes b)
=\operatorname{Res}_z\mathcal M_z(a\otimes b)
=\sum_{j\ge0}\frac{(-1/2)^j}{j!}T^ja_jb.
\]

It annihilates \(\mathsf D\)-boundaries. On \(Q_n\otimes Q_n\), the exact descendant calculation gives

\[
\boxed{
\pi_nL_1^{n-1}\mathcal R_{2n}(a\otimes b)
=\lambda_n\mu(a,b),
\qquad
\lambda_n=\frac{(3k)!}{4^kk!}.
}
\tag{25}
\]

Thus \(\lambda_n^{-1}\pi_nL_1^{n-1}\mathcal R_{2n}\) is a genuine binary map from the relative homology, recovering the critical product. It keeps every other component through the displayed finite residue formula. Its dyadic valuation is

\[
v_2(\lambda_n)=s_2(k)-s_2(3k),
\]

so no universal unit normalization is available. With \(A_n=(n-1)!(2n)_{n-1}\), the recovered channel is \((\lambda_n/A_n)T^{n-1}Q_n\), and its original pullback Gram factor is \(\lambda_n^2/A_n\). The original dual therefore carries \(A_n/\lambda_n^2\), in addition to the source Gram factors already retained by \(\Pi_{2n}\).

This lift does not inherit the usual Lie structure on the target quotient \(V/TV\). The recovered channel is itself a translation descendant, and

\[
\boxed{
\lambda_n^{-1}\pi_nL_1^{n-1}T^{n-1}c
=\frac{A_n}{\lambda_n}c\ne0
\quad(c\in Q_n,\ c\ne0).
}
\tag{26}
\]

Consequently the lowering map in (25) does not factor through that Lie quotient. An actual higher Jacobi repair must retain these target chains, not only the residue class.

## A traceful boundary in every target VOA

The transfer has an unconditional boundary obstruction, even when \(Q_n=0\). Define the actual exterior source

\[
e_n=\mathsf D
\left(\omega\otimes T^{2n-5}\omega
+T^{2n-5}\omega\otimes\omega\right).
\tag{27}
\]

For \(w\in(V\otimes V)_{2n}\), retain the selected original trace

\[
\Theta_n(w)
=\operatorname{Tr}_{V_n}
o\!\left([z^{-n}]\mathcal M_z(w)\right).
\]

The full midpoint stress OPE gives

\[
\boxed{
\Theta_n(e_n)
=4n(n-1)(n-1)!(2n-5)!!\,D\ne0.
}
\tag{28}
\]

The derivation retains both \(T\omega\) contacts in the centered stress OPE; their \(z^{-1}\) terms cancel, leaving the literal \(2z^{-2}\omega\) pole that contributes to (28). The output state is a nonzero multiple of \(T^{n-2}\omega\), whose zero mode is \(-n(n-1)!I_P\). Every source and target Gram factor is given explicitly in [the companion stress calculation](critical-ope-transfer.md#an-unconditional-stress-boundary-and-its-critical-trace). The source in (27) is unnormalized; (28) inserts no inverse Gram by implication.

Thus no functional on relative homology can agree with \(\Theta_n\) on every original source state: (27) is a boundary with the nonzero prescribed value (28). The corrected maps change that value to zero by the actual derivative term in (24). The multiplier in (28) is not a dyadic unit, so this is a precise failure of unchanged trace descent, rather than a proof that its selected fractional normalization must vanish. It applies to all target VOAs in the stated range and uses no family survey.

## Scope of this repair

The new source maps are (1), (5), the full three-input relation (9), and the Casimir homotopy (16). They are built from original VOA creation, contragredient annihilation, composition, and the physical exterior coevaluation. They supply an actual strict Lie completion and a concrete higher homotopy, while retaining the original OPE curvature as an operation.

They do not provide a chain comparison that kills that curvature on the original critical carrier. In particular a characteristic-zero contraction of the larger Lie complex cannot be pulled back through the non-Lie map \(a\mapsto A_a\) without further source maps. Its selected doubled trace (14) still detects exactly the missing arithmetic condition. The complete exterior circle contact, its nonunit holomorphic clearing scalar, and the physical-grading vacuum return remain unchanged.

The residue lift (25) is a new actual binary operation, while (26) and (28) specify the target and source contacts that a higher comparison must preserve. Together with the mode Casimir homotopy, they identify both a genuine completion and its exact arithmetic or trace limitations. The universal parity and Lin–Pei divisibility remain unresolved.
