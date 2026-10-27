# Contracted tail extraction bound

Author derivation, batch 46. The [entry](../ENTRY.md) and new next step were read in full. The actual four-branch carrier in [the contracted fractional source](charged-contracted-fractional-carrier.md) has a smaller simultaneous integral extraction bound than the general Kummer presentation. Its rational branch is the correlated Taylor subtraction. Keeping that dependence gives a direct three-family tail matrix and saves \(2(n-s)\) initial coefficients, also after the complete constant/source augmentation.

The new bound is sharp for this scalar matrix at two and three. Its sharpness examples do not assert that the prescribed VOA coevaluation realizes those scalar specializations. The isolated coefficient \(Q=0\) and the whole shifted family remain different objects.

## Actual correlated coefficient

Retain the fixed source, complete original top coevaluations, and actual operator/singular-state tuple \(\mathcal W_{\beta,r}^s\) of the [contracted carrier](charged-contracted-fractional-carrier.md#complete-deck-residual-tuple). Put

\[
t=n-s>0,\qquad m>\max(2n,3)\text{ prime},\qquad
\delta_{+1}=-\frac tm,\quad
\delta_{-1}=\frac tm-1,\quad
\delta_{-2}=\frac{2t}{m}-1.
\tag{1}
\]

At two and three, \(m\) is a unit. For \(c\in\{+1,-1,-2\}\), collect the complete actual coefficient

\[
\boxed{
A_{c,k}
=\sum_{\substack{\beta:\,c_\beta=c\\0\le r\le R_\beta\\0\le i\le R_\beta-r\\q_\beta+1+r+i=k}}
a_\beta\binom{2h-r}{i}\mathcal W_{\beta,r}^s.
}
\tag{2}
\]

All original sums and equal-output cancellations occur in (2). No independence of these actual tuples is assumed. The complete generating family is exactly

\[
\boxed{
\mathscr X_s(x)
=\sum_{c}\sum_{k=1}^{K}A_{c,k}H_{c,k}(x),\qquad
H_{c,k}(x)
=\sum_{Q\ge0}\binom{\delta_c}{Q+k}x^Q.
}
\tag{3}
\]

The established \(K\le10h\) is valid. If the actual summed coefficients in (2) vanish above a smaller index, that smaller \(K\) may be used. This requires their actual cancellation; it is not inferred from a selected action or trace.

Let \(R\) be any coefficient ring over \(\mathbb Z[1/m]\), and let \(Y\) be the actual retained \(R\)-module, including any coupled source rows. Set

\[
\boxed{B=(m-1)K-t+1.}
\tag{4}
\]

Then

\[
\boxed{
\sum_{Q\ge0}R[x^Q]\mathscr X_s
=\sum_{0\le Q<B}R[x^Q]\mathscr X_s
=\sum_{c,k}RA_{c,k}.
}
\tag{5}
\]

This improves the previous bound \((m-1)K+t+1\) by exactly \(2t\). It concerns the complete tuple before evaluation, or the complete evaluated tuple if that evaluation is deliberately applied first. Those modules can have different actual relations and conductors.

## Direct integral inverse

The scalar matrix for (3) is

\[
\boxed{
\mathsf H_{Q;(c,k)}=\binom{\delta_c}{Q+k},
\qquad 0\le Q<B,\quad 1\le k\le K.
}
\tag{6}
\]

It has \(3K\) columns. It admits a left inverse over \(\mathbb Z[1/m]\), so the same extraction works simultaneously at two and three. The rational Taylor branch is not an additional independent column.

Here is the improved rank argument. Reduce modulo any prime \(p\nmid m\), and suppose a nonzero scalar combination \(X\) of the columns has its first \(B\) coefficients zero. Multiplication by \(x^K\) gives

\[
F(x)=x^KX(x)
=P_{\mathrm{rat}}(x)
+\sum_cP_c(x)(1+x)^{\delta_c},
\qquad
\deg P_{\mathrm{rat}},\deg P_c\le K-1.
\tag{7}
\]

For each \(c\), \(P_c=\sum_k a_{c,k}x^{K-k}\). The rational polynomial is its exact Taylor subtraction, so it is zero when all the \(P_c\) are zero. The four rational-function branches in (7) are independent: their exponents have distinct residues modulo \(\mathbb Z\), namely \(0,-t/m,t/m,2t/m\), in the degree-\(m\) Kummer extension. Thus \(F\ne0\).

At \(x=-1\), the most negative exponent is
\(\delta_{-1}=-(m-t)/m\). Every conjugate of \(F\) therefore has valuation at least \(-(m-t)/m\). Its norm has a pole of order at most \(m-t\). At infinity, all three fractional exponents are negative, while every polynomial in (7) has degree at most \(K-1\). The norm has pole order at infinity at most \(m(K-1)\). Consequently

\[
\boxed{
N_F(x)=(1+x)^{m-t}\operatorname{Norm}(F)
\in\mathbb F_p[x]\setminus\{0\},
\qquad \deg N_F\le mK-t.
}
\tag{8}
\]

There are no other finite poles. At \(x=0\), every conjugate factor is regular. The selected factor has order at least \(K+B=mK-t+1\), contradicting (8). This proves full column rank of (6) modulo every \(p\nmid m\). The proof uses the actual smallest fractional exponent and the correlated Taylor degree, rather than clearing each power of a chosen Kummer basis separately.

For an explicit finite inverse, let \(\mathsf H_I\) run over square maximal row minors and let \(E_I\) select those rows. Their determinants generate the unit ideal of \(\mathbb Z[1/m]\); this follows from the proved rank at every remaining prime. Compute finite Bézout coefficients \(b_I\) and set

\[
\boxed{
\sum_Ib_I\det\mathsf H_I=1,\qquad
\mathsf H^\dagger
=\sum_Ib_I\operatorname{adj}(\mathsf H_I)E_I,
\qquad \mathsf H^\dagger\mathsf H=I.
}
\tag{9}
\]

This is a smaller direct matrix than the four-polynomial matrix in [the joint extraction](joint-fractional-source-carrier.md#joint-coefficient-span). It uses only unit powers of \(m\), with no saturation or new source denominator. Applying (9) to the actual tuple coefficients proves (5), even when those tuples satisfy additional relations or contain torsion source components.

## Complete constant augmentation

Let \(T\) be the fixed complete physical, exterior, endpoint, canonical comparison, first and secondary source tuple of [the previous augmentation](joint-fractional-source-carrier.md#physical-comparison-and-original-row). Keep its original normalization, including \(\sigma_1=c^2(\mathcal P+\mathcal O)\) and \(\sigma_2=c^2\Psi\). Append it as a constant:

\[
\mathscr X_s^{\mathrm{aug}}(x)=(\mathscr X_s(x),T).
\tag{10}
\]

The direct scalar matrix is (6) with the additional column \(\mathbf1_{Q=0}\). Its integral extraction bound is

\[
\boxed{B_{\mathrm{aug}}=(m-1)K+m-t+1.}
\tag{11}
\]

Indeed a scalar combination of these columns adds a constant to \(X\), hence a term \(a_0x^K\) to (7). The rational degree rises only to \(K\); the branch-point pole remains at most \(m-t\). The nonzero cleared norm has degree at most \(m(K+1)-t\). Vanishing of the first \(B_{\mathrm{aug}}\) coefficients again gives an impossible larger order at zero. The same Bézout-adjugate construction supplies a left inverse over \(\mathbb Z[1/m]\).

Thus the first \(B_{\mathrm{aug}}\) coefficients span exactly the full module generated by \((A_{c,k},0)\) and \((0,T)\). The previous augmented bound was \((m-1)K+m+t+1\), so this also saves \(2t\). No shifted physical-square family is introduced. Every allowed coupled source column is still tested in its actual augmented module; the improved scalar inverse does not establish membership in that module.

## Sharp scalar specialization

The following exact specializations explain why a still smaller universal initial cutoff needs additional relations among the actual \(A_{c,k}\). They preserve the full Taylor subtraction and use one of the prescribed branches,
\(\delta=\delta_{-1}=t/m-1\).

First suppose

\[
q=p^r=mK-t.
\tag{12}
\]

In characteristic \(p\), one has

\[
\begin{aligned}
(1+x)^\delta
&=(1+x)^{K-1}(1+x^q)^{-1/m},\\
H_{-1,K}(x)
&=\frac{(1+x)^{K-1}\bigl((1+x^q)^{-1/m}-1\bigr)}{x^K}.
\end{aligned}
\tag{13}
\]

Its first nonzero coefficient is \(-1/m\) at index
\(q-K=(m-1)K-t=B-1\). Thus even the single scalar column \(H_{-1,K}\) has zero first \(B-1\) coefficients modulo \(p\), while its whole coefficient module is nonzero. No smaller universal bound can replace (4) in this case.

For the constant augmentation, instead suppose

\[
q=p^r=m(K+1)-t.
\tag{14}
\]

Then

\[
\boxed{
H_{-1,K}(x)-1
=\frac{(1+x)^K\bigl((1+x^q)^{-1/m}-1\bigr)}{x^K}
\quad\text{in characteristic }p.
}
\tag{15}
\]

Its first nonzero coefficient is \(-1/m\) at index
\(q-K=B_{\mathrm{aug}}-1\). Equivalently, for the actual scalar tuple \((H_{-1,K}(x),1)\), all earlier coefficient rows span only its constant row \((1,1)\) modulo \(p\); the last indicated row is needed to recover both coordinates. This includes the constant source row and proves the sharpness of (11) for this scalar shape.

At two, take \(m=5,t=1,q=64\): equation (12) has \(K=13\), requiring \(B=52\), while (14) has \(K=12\), requiring \(B_{\mathrm{aug}}=53\). At three, \(m=5,t=1,q=9\) gives respectively \(K=2,B=8\) and \(K=1,B_{\mathrm{aug}}=9\). These follow directly from the exact formal identities (13) and (15); no VOA-family calculation is involved.

The examples are scalar specializations of the structural tail matrix. They do not exhibit a functional on the prescribed VOA tuple realizing them, and they do not assert nonvanishing of the complete physical defect. Their relevance is precise: the correlated Taylor shape and constant/source augmentation alone cannot improve the stated bounds in general. A further reduction for the actual contracted source must use its additional coevaluation or state/operator relations. The original value \(Q=0\), the whole shifted family, and the complete augmented source retain their distinct conductor questions.
