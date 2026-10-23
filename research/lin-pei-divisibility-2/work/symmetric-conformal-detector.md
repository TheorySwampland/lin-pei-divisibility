# Symmetric conformal detector

Status: the universal induced vacuum has a canonical cocommutative coalgebra, giving an integral symmetric detector on its actual state-product kernel. Composing that detector with the first vertex product and selected coevaluation gives an exact trace formula with leading coefficient two and explicit lower-weight corrections. The detector is well-defined on the actual torsion coefficient module, but has a scalar-current mismatch and a computable noncentral Ward defect. It is not yet a functional on the required coinvariants or a cyclic comparison. Written 2026-10-23.

## Scope

The [entry](../ENTRY.md) was read in full. Keep the actual ideal \(I=A\cap\nu^{-1}U\), main module \(M=Q_\nu=U/C\), auxiliary module \(A^\circ=R\mathbf1\oplus I_{>0}\), and separated-mark coefficient ring

\[
S=R[Q,t,t^{-1},(t-1)^{-1}]/Q^{N}.
\tag{1}
\]

All tensors are over \(S\) after coefficient extension. Use the compatible current algebras \(\mathfrak g_1\subseteq\mathfrak g_2\), retaining the separate actions at the main and auxiliary marks. The [induced vacuum construction](induced-vacuum-kernel.md) gives

\[
N=U(\mathfrak g_2)\otimes_{U(\mathfrak g_1)}S,
\qquad v=1\otimes1,
\qquad p:N\twoheadrightarrow A^\circ,
\qquad K=\ker p.
\tag{2}
\]

For \(a,b\in I_{>0}\), let \(D_a,D_b\) be the actual Cauchy currents. Write their main and auxiliary actions as \(X_a,Y_a\), and put

\[
c=Y_ba=c_0\mathbf1+c_+,
\qquad
r_{b,a}=(D_bD_a-D_{c_+}-c_0)v\in K.
\tag{3}
\]

The known map from first relative current homology onto \((M\otimes K)_{\mathfrak g_2}\) retains a Shapiro comparison defect. None of the constructions below removes that defect.

## A canonical symmetric detector

The enveloping Hopf coproduct descends to \(N\). Indeed, the left ideal \(U(\mathfrak g_2)\mathfrak g_1\) is a coideal because every \(J\in\mathfrak g_1\) is primitive. Thus \(N\) is an actual cocommutative coalgebra with

\[
\Delta_N(v)=v\otimes v,
\qquad
\Delta_N(Jv)=Jv\otimes v+v\otimes Jv.
\tag{4}
\]

This uses neither PBW nor a flatness hypothesis. The coproduct is a current-module map for the diagonal action. Consequently

\[
\boxed{
\Theta=(p\otimes p)\Delta_N\big|_K:
K\longrightarrow A^\circ\otimes A^\circ
}
\tag{5}
\]

is a canonical \(\mathfrak g_2\)-module map, and its image is fixed by interchange of the two factors. On the actual quadratic relation (3), direct expansion gives

\[
\boxed{
\Theta(r_{b,a})=b\otimes a+a\otimes b+c_0\mathbf1\otimes\mathbf1.
}
\tag{6}
\]

The scalar sign and multiplicity matter: the coproduct of the word contributes \(c\otimes\mathbf1+\mathbf1\otimes c\), whereas the scalar term subtracted in (3) contributes only one copy of \(c_0\mathbf1\otimes\mathbf1\).

Thus there is an unconditional induced map

\[
(M\otimes K)_{\mathfrak g_2}
\longrightarrow
(M\otimes A^\circ\otimes A^\circ)_{\mathfrak g_2}.
\tag{7}
\]

The two auxiliary factors on the right carry the same local current action at the same mark. Formula (7) is not an identification with a geometric three-mark configuration or fusion. Cocommutativity supplies an interchange symmetry; it does not supply cyclic rotation involving the main factor.

## An actual conformal contraction

Let \(s\in R\) satisfy \(s\omega\in I\), and put \(b=s\omega\). The choice \(s\in I_0\) is always sufficient, but can destroy the selected torsion normalization. No unit choice of \(s\), and no cancellation of \(s\), is assumed.

Choose invariant dual bases \(p_i\in A_n\), \(w_i\in U_n\). The original-row premise makes each \(p_i\) an allowed label in \(I_n\). Consider the finite element

\[
\zeta_n(s)=\sum_i \overline w_i\otimes r_{s\omega,p_i}
\in M\otimes K.
\tag{8}
\]

The element is independent of the chosen dual bases: the relation is linear in its second state input, so (8) is the image of the canonical coevaluation tensor.

Apply (5), then the actual first product

\[
\mu_1(x\otimes y)=x_1y,
\tag{9}
\]

and pair with the original main state. Vacuum factors in (6) contribute zero to (9). Skew symmetry gives the full nonprimary formula

\[
(p_i)_1\omega
=\sum_{j\ge0}(-1)^jT^{(j)}L_jp_i.
\tag{10}
\]

Since \(\omega_1p_i=L_0p_i=np_i\),

\[
\boxed{
\mu_1\Theta(r_{s\omega,p_i})
=s\left(2np_i+\sum_{j\ge1}(-1)^jT^{(j)}L_jp_i\right).
}
\tag{11}
\]

All descendants are retained. The sum is finite on \(A_n\), and every operator \(T^{(j)}L_j\) preserves its integral lattice.

There is an exact trace evaluation of the descendant correction. Write \(d_m=\operatorname{rank}_R A_m\), with \(d_m=0\) for \(m<0\), and define

\[
a_j(n)=\operatorname{Tr}_{A_n}(T^{(j)}L_j),
\qquad a_0(n)=nd_n.
\tag{12}
\]

For \(j\ge1\), rectangular cyclicity of finite free matrix traces and the Virasoro relation \([L_j,T]=(j+1)L_{j-1}\) give

\[
\begin{aligned}
L_jT^{(j)}&=\sum_{m=0}^j\binom{j+1}{m+1}T^{(m)}L_m,\\
a_j(n)&=\sum_{m=0}^j\binom{j+1}{m+1}a_m(n-j).
\end{aligned}
\tag{13}
\]

No central Virasoro term occurs in commuting with \(L_{-1}\). Introduce a formal bookkeeping variable \(q\), distinct from the sewing variable \(Q\), and put \(F_j(q)=\sum_{n\ge0}a_j(n)q^n\). The triangular recurrence (13) yields

\[
\boxed{
F_j(q)=(j+1)\left(\frac q{1-q}\right)^jF_0(q).
}
\tag{14}
\]

For example, multiply the recurrence by \(1-q^j\) and use

\[
\sum_{m=0}^{j-1}\binom{j+1}{m+1}(m+1)x^m
=(j+1)\bigl((1+x)^j-x^j\bigr),
\qquad x=q/(1-q).
\]

All inverted series in this calculation have constant term one. It does not divide by \(j\), \(j+1\), two, or three. Summing (14) with signs gives

\[
\sum_{j\ge0}(-1)^jF_j(q)=(1-q)^2F_0(q).
\tag{15}
\]

Therefore the canonical symmetric coevaluation contraction is

\[
\boxed{
\sum_iB\bigl(w_i,\mu_1\Theta(r_{s\omega,p_i})\bigr)
=s\left(2nd_n-2(n-1)d_{n-1}+(n-2)d_{n-2}\right).
}
\tag{16}
\]

The leading factor two is real. Dividing it away at residue characteristic two is not justified. At residue characteristic three it is a unit, but (16) still needs a descended pairing and a relation forcing its value before it implies any selected divisibility. The formula is independent of the regular Cauchy coefficients: those coefficients cancel from the coproduct computation (6), except for the scalar term already killed by \(\mu_1\).

## The scalar-current mismatch

For \(r\mathbf1\in I_0\), the scalar Cauchy current \(D_{r\mathbf1}\) has main action \(-r\) and auxiliary action \(+r\). On the target of (7), its diagonal action is therefore

\[
-r+r+r=r.
\tag{17}
\]

The mismatch is visible already in the linear kernel relation:

\[
(D_{r\mathbf1}-r)v\in K,
\qquad
\Theta((D_{r\mathbf1}-r)v)=r\mathbf1\otimes\mathbf1.
\tag{18}
\]

It follows that an invariant \(S\)-valued linear functional on the target of (7) is zero: \(I_0\) contains a nonzero element of the DVR, which acts injectively on \(S\). This same scalar-current obstruction already applies with \(U\) in place of its torsion quotient \(M\). A torsion-valued functional is not excluded, but its image must be annihilated by \(I_0\). In particular, interpreting the ordinary scalar in (16) as a three-point Ward invariant is invalid.

This also explains why the same-mark diagonal tensor cannot silently be replaced by fusion. The copied auxiliary action carries two scalar residues while the main action carries only one opposite residue. A genuine geometric comparison would have to modify or account for that discrepancy.

## The candidate linking and its exact Ward defect

There is nevertheless a well-defined torsion-valued linear detector on the actual coefficient module:

\[
\boxed{
\Phi(u\otimes k)=\nu B(u,\mu_1\Theta(k))\bmod R.
}
\tag{19}
\]

Here and below the target is extended coefficientwise over \(S\). Indeed, \(\mu_1(A^\circ\otimes A^\circ)\subseteq I\): a vacuum input gives zero, and products of the positive ideal inputs remain in \(I\). If a lift of \(u\in U/C\) changes by \(c\in C\), then

\[
\nu B(c,\mu_1\Theta(k))
=B(\nu c,\mu_1\Theta(k))\in R,
\tag{20}
\]

because \(\nu C\subseteq U=A^\#\) and the second argument belongs to \(I\subseteq A\). Thus (19) is defined on \(M\), rather than only on a chosen lift in \(U\).

It has not been shown to descend to (7). For a current \(J\), write \(X_J\) and \(Y_J\) for its individual marked actions. Equivariance of \(\Theta\) gives its exact defect:

\[
\boxed{
\begin{aligned}
\Phi\bigl(J\cdot(u\otimes k)\bigr)
=\nu\bigl(&B(X_Ju,\mu_1\Theta(k))\\
&+B(u,\mu_1(Y_J\otimes1+1\otimes Y_J)\Theta(k))\bigr)\bmod R.
\end{aligned}
}
\tag{21}
\]

The first vertex product is not a homomorphism for arbitrary current modes. Formula (21) keeps exactly the missing condition.

For a concrete noncentral example, take an allowed old conformal current \(J=s'\omega z\,dz\), so that both marked actions are \(s'(T+L_0)\). Every nonzero tensor in (6), after the scalar term is discarded, has auxiliary total weight \(n+2\). Its image under \(\mu_1\) has weight \(n\). On the selected coevaluation in (8), translation terms have the wrong weight to pair. Hence the summed defect (21) is

\[
\boxed{
\Phi(J\cdot\zeta_n(s))
=\nu s'(2n+2)s
\left(2nd_n-2(n-1)d_{n-1}+(n-2)d_{n-2}\right)\bmod R.
}
\tag{22}
\]

This is an actual Ward condition for the proposed detector, not a claim that its displayed value is nonzero for every target. Scalar-current invariance alone does not establish it. If the chosen \(s\) already belongs to \(I_0\), then \(\nu s\in R\), so (16) evaluated through (19) is zero for that elementary normalization reason. A nontrivial selected value cannot be obtained by silently cancelling such an \(s\).

## The full conformal Cauchy coefficient

There is a separate exact ordered contraction which retains the selected coefficient once. Set

\[
\mathsf D=t\partial_t,\qquad
S_1(Q)=\sum_{r\ge1}\frac{rQ^r}{1-Q^r},
\qquad E(t,Q)=-\mathsf D Z(t,Q)-2S_1(Q).
\tag{23}
\]

For the auxiliary Cauchy coefficient

\[
f_2(v)=(1+v)\bigl(Z(1+v,Q)-Z(t(1+v),Q)\bigr),
\]

the relevant terms are

\[
\begin{aligned}
f_{2,0}&=2-Z(t,Q),\\
f_{2,1}&=1-2S_1(Q)-(1+\mathsf D)Z(t,Q)\\
&=\frac1{(t-1)^2}
+\sum_{r\ge1}\frac{Q^r}{1-Q^r}
\bigl((r+1)t^r+(r-1)t^{-r}-2r\bigr).
\end{aligned}
\tag{24}
\]

The actual finite action on each selected state is

\[
Y_{s\omega}p_i
=s\left(L_{-2}p_i+\sum_{m\ge0}f_{2,m}L_{m-1}p_i\right).
\tag{25}
\]

Only after pairing with the grade-\(n\) dual may the off-grade terms be removed. This gives

\[
\boxed{\sum_iB(w_i,Y_{s\omega}p_i)
=s\,nd_n f_{2,1}(t,Q).}
\tag{26}
\]

Equation (26) evaluates the actual product term \(c\) in (3), rather than defining an ordered functional on \(K\). Discarding the word term of the relation would change the object being evaluated.

The involution identities \(Z(t^{-1})=1-Z(t)\) and \((\mathsf D Z)(t^{-1})=(\mathsf D Z)(t)\) give, without halves,

\[
\begin{aligned}
f_{2,1}(t)-f_{2,1}(t^{-1})&=1-2Z(t),\\
f_{2,1}(t)+f_{2,1}(t^{-1})&=1+2E(t).
\end{aligned}
\tag{27}
\]

The main \(L_0\) coefficient is \(-f_{2,1}(t^{-1})\). In particular a two-mark diagonal contraction also carries the main contribution; the auxiliary expression (26) alone is not that diagonal Ward contraction.

The new binary datum is therefore the module map (5), its explicit selected contraction (16), and its Ward defect (21). A further comparison would need to account for the copied scalar action, make a state-dependent torsion pairing descend, and install the appropriate cyclic structure in the actual sewing model. The current Chevalley cone has no specified Connes operator, and its Shapiro defect remains separate throughout.
