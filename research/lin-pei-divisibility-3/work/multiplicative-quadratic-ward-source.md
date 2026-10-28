# A multiplicative Ward lift and its creator ordering defect

Research date: 2026-10-28. This note records a bounded exploratory construction on the original sphere endpoint maps. Its second-order multiplicative lift has an exact determinant identity. For the complete diagonal-pole cell, its matrix defect has an explicit original current primitive; the same is true for a repeated-label merge. On the critical creator sum, the next ordering defect is the concrete Steinberg commutator \(\{1+t,1+t\}^{\binom D2}\).

The ordering symbol is nonzero over the universal dyadic coefficient ring. However, its natural specialization \(t\mapsto2\pmod4\) cannot be the universal physical evaluator: the resulting sign symbol vanishes after a permitted coefficient extension containing \(i\), while a nonzero original marked class in \(R/2R\) survives that faithfully flat extension. No map from the full VOA current complex to the Steinberg group, no physical regulator of the unspecialized symbol, and no selected vanishing are constructed here.

All new conclusions are author derivations awaiting independent review. The unit [ENTRY.md](../ENTRY.md) was read in full, including on finalization, and [input/README.md](../input/README.md) was read. The accepted inputs are the [full exterior correction](quadratic-exterior-descent.md), the [complete collision source](exterior-collision-relation.md), and the [selected half-rotation extension](selected-half-rotation-extension.md). The original literal duals and physical form are retained. No descendants, family survey, proof audit, or change of shared status is part of this calculation.

## The actual endpoint lift

Let \(R\) be the dyadic DVR, let \(S\) be the actual conformal seed, and put
\[
R_3=R[t]/(t^3).
\]
For an original current generator
\[
q=[a;m;\varphi;v],\qquad
A=a_m:S_r\longrightarrow S_s,\qquad
B=v\otimes\varphi:S_s\longrightarrow S_r,
\]
write
\[
U=AB,\qquad V=BA,\qquad R_q=U-V=d_1q.
\tag{1}
\]
When \(r\ne s\), the two products occupy their original, distinct physical grade blocks. When \(r=s\), both occupy that single block, and (1) is the genuine commutator. A finite direct sum \(H\) contains the relevant original grades; adding unused grades acts by the identity below.

For \(\lambda\in R\), define
\[
\boxed{
g_{\lambda q}(t)
=(1+\lambda tU)(1+\lambda tV)^{-1}
=1+\lambda tR_q+\lambda^2t^2\kappa_q,
\qquad
\kappa_q=V^2-UV.
}
\tag{2}
\]
Every entry is composed from the actual mode and original rank-one endpoint. In particular, a same-grade row is not replaced by two copies of its physical grade.

Sylvester's determinant identity gives
\[
\det(1+\lambda tAB)=\det(1+\lambda tBA),
\qquad \det g_{\lambda q}=1.
\tag{3}
\]
This identity can be proved by the two Schur complements of the block matrix with diagonal identity blocks and off-diagonal blocks \(\lambda tA\) and \(-B\). Consequently
\[
\boxed{\operatorname{Tr}\kappa_q=-e_2(R_q).}
\tag{4}
\]
For a same-grade row, put \(t_j=\varphi(A^jv)\), with \(t_0=\varphi(v)\). Formula (4) is the actual identity
\[
\operatorname{Tr}(V^2-UV)=t_1^2-t_0t_2.
\tag{5}
\]
For distinct grades, \(UV=0\) as a product of these two physical endpoint blocks. This is an endpoint identity only; it does not say that the complete mode \(a_m\) has square zero.

The same construction is trivial in stable \(K_1(R_3)\). One direct elementary factorization, for rectangular maps \(x,y\) with \(u=1+xy\), \(v=1+yx\), is
\[
\begin{pmatrix}u&0\\0&v^{-1}\end{pmatrix}
=
\begin{pmatrix}1&x\\0&1\end{pmatrix}
\begin{pmatrix}1&0\\y&1\end{pmatrix}
\begin{pmatrix}1&-u^{-1}x\\0&1\end{pmatrix}
\begin{pmatrix}1&0\\-vy&1\end{pmatrix}.
\tag{6}
\]
Take \(x=\lambda tA\), \(y=B\). For a same-grade row, formal stabilization proves the equality of the two stable \(K_1\)-classes; it is not a replacement of the original one-block matrix (2), nor a new physical module.

## The exact second characteristic comparison

For a specified ordered presentation \(q=\sum_i\lambda_iq_i\), set
\[
g(q)=\prod_i g_{\lambda_iq_i}
=1+tR+t^2K(q),
\qquad R=\sum_i\lambda_iR_i,
\]
where
\[
\boxed{
K(q)=\sum_i\lambda_i^2\kappa_i
+\sum_{i<j}\lambda_i\lambda_jR_iR_j.
}
\tag{7}
\]
The order in the second sum is retained. Formula (3) implies the exact equality
\[
\operatorname{Tr}K(q)=-e_2(R).
\tag{8}
\]
If \(C=F+4E\) is the accepted corrected critical operator, multiply its literal first-order matrix by this lift:
\[
(1+tC)g(q)=1+t(C+R)+t^2\ell_C(q),
\qquad \ell_C(q)=K(q)+CR.
\tag{9}
\]
Since \(\operatorname{Tr}R=0\), comparison of determinants gives
\[
\boxed{
e_2(C+R)-e_2(C)+\operatorname{Tr}\ell_C(q)=0.
}
\tag{10}
\]
Thus the multiplicative construction has an exact integral correction, without dividing Newton's identity by two.

Let \(\mathcal G_C(q)\) and \(\mathcal H_C(q)\) be the original exterior correction and its specified integral return. Their accepted identity and (10) give
\[
\boxed{
\operatorname{Tr}\mathcal G_C(q)
-\operatorname{Tr}\ell_C(q)=2\mathcal H_C(q).
}
\tag{11}
\]
This is a trace comparison between two specified source constructions. It does not identify the one-copy endomorphism \(\ell_C(q)\) with the physical exterior operator. In particular it cannot remove the factor two in the original antisymmetric pairing.

For the canonical critical creator chain \(h_n\), with \(P=S_n\) of rank \(D\), the original creators share one vacuum. Their product is exactly
\[
\boxed{
g(h_n)=(1+t)I_P\ \oplus\ (1+t)^{-D}I_{S_0}.
}
\tag{12}
\]
Hence
\[
K(h_n)=\binom{D+1}{2}I_{S_0},
\quad
\operatorname{Tr}\ell_C(h_n)
=fD+\binom{D+1}{2}+4\operatorname{Tr}(ER),
\tag{13}
\]
where \(f=n(2n+1)\), \(R=I_P-DI_{S_0}\). The exterior formula is
\[
\operatorname{Tr}\mathcal G_C(h_n)
=D(f+D)-\binom D2=fD+\binom{D+1}{2}.
\tag{14}
\]
The equality of the two displayed integer expressions records the common vacuum return. The exterior carrier itself remains \((f+D)I\) on \(S_0\wedge P\) and \(-I\) on \(\Lambda^2P\).

## The complete diagonal collision telescopes

Use the original two-current cell and all five residue families from [the collision note](exterior-collision-relation.md#the-complete-diagonal-pole-cell). Its three nonzero endpoint rows are
\[
q=-q_0+q_1+q_2+q_{\mathrm{vac}},
\]
where
\[
q_0=[N;-1;\varphi;\mathbf1],\quad
q_1=[b;-1;\varphi a_{-1};\mathbf1],\quad
q_2=[a;-1;\varphi;b],\quad N=a_{-1}b.
\]
The retained vacuum-right terms \(q_{\mathrm{vac}}\) have both endpoint products zero and therefore map to the identity under (2); they have not been deleted from the original differential.

Put
\[
X=N\otimes\varphi\quad\text{on }S_n,\qquad
Y=b\otimes(\varphi a_{-1})\quad\text{on }S_k,\qquad
\rho=\varphi(N).
\]
Then
\[
R_0=X-\rho I_{S_0},\quad
R_1=Y-\rho I_{S_0},\quad
R_2=X-Y,
\]
and the actual block matrices satisfy, before truncation whenever the displayed inverses are interpreted formally,
\[
\boxed{g_{q_1}(t)g_{q_2}(t)=g_{q_0}(t).}
\tag{15}
\]
This uses the same \(X\), \(Y\), and vacuum block in all three factors. Thus an inverse-oriented edge convention has exactly zero matrix defect.

The polynomial rule (2), in contrast, sends the coefficient \(-1\) to \(g_{q_0}(-t)\), which must not be silently replaced by \(g_{q_0}(t)^{-1}\). Since \(X^2=\rho X\), it gives
\[
\boxed{
g_{-q_0}(t)g_{q_1}(t)g_{q_2}(t)
=1-t^2\rho R_0\pmod{t^3}.
}
\tag{16}
\]
The second-order coefficient has the literal original sphere primitive
\[
\boxed{c_{-\rho R_0}=d_1(-\rho q_0).}
\tag{17}
\]
No arbitrary matrix homotopy or replacement current algebra is needed. This does not fill the distinct physical exterior correction \(f(T_0-T_2)\); its off-grade-pair contacts in the collision note remain.

## The repeated-label defect has an original creator primitive

Consider the actual linear relation
\[
[a;m;\varphi;v_1]+[a;m;\varphi;v_2]
=[a;m;\varphi;v_1+v_2],
\]
with the positive-shift mode \(A:S_q\to S_p\). Put
\[
\psi=\varphi A,\qquad t_i=\psi(v_i),\qquad
U_i=Av_i\otimes\varphi,\qquad V_i=v_i\otimes\psi.
\]
Comparing the split product with the merged factor, (7) gives
\[
\boxed{
K_{\mathrm{split}}-K_{\mathrm{merge}}
=U_1U_2-V_2V_1
=t_2U_1-t_1V_2.
}
\tag{18}
\]
It is traceless. More strongly, its literal mixed tensor has the actual sphere primitive
\[
\boxed{
\begin{aligned}
c_{K_{\mathrm{split}}-K_{\mathrm{merge}}}
=d_1\bigl(&t_2[Av_1;-1;\varphi;\mathbf1]\\
&-t_1[v_2;-1;\psi;\mathbf1]\bigr).
\end{aligned}}
\tag{19}
\]
The two vacuum returns are \(-t_1t_2\) and \(+t_1t_2\). This calculation uses the actual state \(Av_1\), actual dual precomposition \(\psi\), and genuine creation modes. It makes no assertion that the complete mode \(A^2\) vanishes. The exterior merge contact \((\varphi\wedge\varphi A^2)\otimes(v_1\wedge v_2)\) therefore remains a separate physical source term.

More generally, a finite grade-preserving traceless endpoint matrix \(Z\) has the canonical original creation chain
\[
\Gamma(Z)=\sum_j[Ze_j;-1;\epsilon^j;\mathbf1],
\qquad d_1\Gamma(Z)=c_Z.
\tag{20}
\]
The sum is basis independent by the original coevaluation. Whenever an actual relation has first-order row zero, (8) makes its second-order matrix coefficient traceless, and (20) supplies an endpoint-level primitive. This is why these second-order matrix defects alone do not recover the undoubled exterior obstruction.

The full Hasse identity \((T^{[r]}a)_m=(-1)^r\binom mr a_{m-r}\) acts on (2) through the same actual mode and its prescribed scalar. The lift respects a literal equality of modes. Additive presentation changes require corrections such as (19); an unproved all-degree map on the full current complex is not inferred from these examples.

## The shared vacuum creates a higher ordering symbol

Let \(u=1+t\in R_3^\times\). For the original critical creator labeled by \(u_i\in P\) and its literal dual \(\varphi_i\), matrix (2) is
\[
g_i=u\text{ on }Ru_i,\qquad
g_i=u^{-1}\text{ on }S_0,\qquad
g_i=1\text{ on the other critical basis lines}.
\tag{21}
\]
These matrices commute. Choose any lifts \(\widetilde g_i\) in the stable Steinberg group. The kernel \(K_2(R_3)\) is central, so the commutator of two such lifts is independent of those choices.

Using the commuting-diagonal definition of the Steinberg symbol, with the common vacuum placed first, gives
\[
\boxed{
[\widetilde g_i,\widetilde g_j]
=\{u^{-1},u^{-1}\}=\{u,u\}=:\sigma_R.
}
\tag{22}
\]
The first equality is an actual three-line calculation on \(S_0\oplus Ru_i\oplus Ru_j\). Bilinearity follows from central commutator identities. Exchanging the two critical lines proves skew symmetry, hence \(\sigma_R^2=1\). Therefore reversing the complete creator order changes the lifted product by
\[
\boxed{
\sigma_R^{\binom D2}.
}
\tag{23}
\]
The commutator does not depend on a choice of elementary factorization of (21). The vacuum shared by the original creators is essential; separate vacuum copies would remove the common diagonal coordinate and this commutator.

Equation (23) is a genuine higher ordering defect of these specified finite endpoint automorphisms. It is not yet a class of the full chiral sphere complex. In particular, (17), (19), and (20) do not supply Steinberg lifts of their current primitives or higher coherence through every original two- and three-current relation.

## Universal nonvanishing and the detector failure

For the universal ring \(\mathbb Z_{(2)}[t]/(t^3)\), evaluation \(t\mapsto2\) modulo four sends
\[
\sigma_{\mathbb Z_{(2)}}\longmapsto
\{-1,-1\}\in K_2(\mathbb Z/4\mathbb Z).
\tag{24}
\]
This last symbol is nonzero. Here is a finite check from the original Dennis–Stein presentation, rather than an assumption about a physical VOA evaluator.

For a commutative local ring, [van der Kallen–Maazen–Stienstra, *A presentation for some \(K_2(n,R)\)* (1975), §2 and Theorem 1](https://webspace.science.uu.nl/~kalle101/maazenStK.pdf) identifies stable \(K_2\) with the abelian group generated by \(\langle a,b\rangle\), for \(1+ab\) a unit, subject to
\[
\begin{aligned}
\langle a,b\rangle\langle-b,-a\rangle&=1,\\
\langle a,b\rangle\langle a,c\rangle
&=\langle a,b+c+abc\rangle,\\
\langle a,bc\rangle
&=\langle ab,c\rangle\langle ac,b\rangle.
\end{aligned}
\tag{25}
\]
Over \(\mathbb Z/4\), assign value one in \(\mathbb F_2\) precisely to
\[
\langle1,2\rangle,\qquad
\langle2,2\rangle,\qquad
\langle2,3\rangle,
\tag{26}
\]
and zero to the other nine admissible pairs. Substitution in (25) verifies a homomorphism. The finite verification has twelve generators and 108 relation instances; it was also performed by a direct Python enumeration through \(\texttt{uv run}\).

With the plus-sign convention in (25), expansion of the elementary definition gives \(\langle a,b\rangle=\{-a,1+ab\}\) when \(a\) is a unit, up to reversing the convention for all symbols. At \((a,b)=(1,2)\), both conventions give the same order-two symbol \(\{-1,-1\}\). Formula (26) detects it. Thus (24) proves that the universal symbol in (22) has exact order two. This is a coefficient-ring calculation, not a VOA-family example or a counterexample to divisibility.

For an arbitrary allowed dyadic coefficient ring, the specialization (24) has an unavoidable limitation. Pass to a finite DVR extension \(R'\) containing an element \(i\) with \(i^2=-1\). In \(K_2(R'/4R')\), bilinearity gives
\[
\boxed{
\{-1,-1\}
=\{i^2,-1\}
=\{i,-1\}^2
=\{i,(-1)^2\}=1.
}
\tag{27}
\]
Such a coefficient extension preserves the VOA and its character. It is faithfully flat, so a nonzero marked coefficient class in \(R/2R\), or equivalently in \(2R/4R\), is not annihilated by this extension.

Consequently there cannot be a coefficient-natural family of homomorphisms
\[
K_2(R/4R)\longrightarrow R/2R
\]
that sends \(\{-1,-1\}\) to \(1\) at \(R=\mathbb Z_{(2)}\): naturality along adjoining \(i\) would send a zero source element to a nonzero target element. This is a precise obstruction to using the sign specialization as the missing physical evaluator. It does not prove that the unspecialized \(\sigma_R\) vanishes, or that every possible derived quadratic operation fails.

## What this construction establishes

The actual endpoint construction supplies the exact lift (2), the integral characteristic comparison (10)–(11), and genuine current primitives for the collision and merge defects (17), (19). The next ordering defect of the original critical creators is the explicit symbol (23), with universal nonvanishing witnessed by the original local-ring presentation.

The obstruction is not yet the physical selected class \(n^2D^2/24\) in the degree-one target of the selected cone. The full physical cap, its factor two, the stress Gram factor \(12n\), dual conductors, original collision contacts, and both raw torus legs remain outside this finite endpoint \(K\)-theory comparison. Holomorphic input has not been used to annihilate the symbol. A result that merely sets the matrix jets or determinant to zero would discard the very ordering information that (22) retains; a result that uses only the modulo-four sign detector would fail the coefficient test (27).

The universal Lin–Pei target remains open. The bounded new evidence is a concrete higher ordering obstruction together with an explicit failure of its simplest proposed detector, not a selected nullhomotopy or a general derived VOA-to-\(K\)-theory map.
