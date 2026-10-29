# The original Gram obstruction to endpoint distribution

Research date: 2026-10-28. Author derivation awaiting review. The [entry](../ENTRY.md) was read in full. The Markdown style skill is applied. This note sharpens the finite endpoint test in [unscaled-selected-period.md](unscaled-selected-period.md), taking its actual sphere extension comparison and conditional vanishing theorem as inputs.

No original selected character has yet been supplied. Every functional below is the genuine vacuum functional of a fixed character, not an ordinary critical trace or a freely chosen scalar. The original mode, grading, physical form, lower dual conductors, vacuum value \(n/2\), central normalization \(B(\omega,\omega)=12n\), and clearing coefficient \(\alpha\) are unchanged.

## The fixed extension

Let \(R\) be the original DVR, \(S\) its actual conformal seed, and \(M\) a torsion coefficient module. Fix a genuine character
\[
\chi:H_1(C_\bullet^{\mathrm{sp}}(S;S^\vee,S))\longrightarrow M
\]
and its creation-normalized extension \(E_\chi\). Assume physical grading, so \(L_0e=0\) for the actual vacuum lift \(e\). Write
\[
t_1=L_{-1}e,\qquad t_a=a_0e,\qquad s(a)=a_1e\quad(a\in S_2).
\]
The last value is identified with its scalar coefficient in \(M\mathbf1\). The accepted full current relations are
\[
t_a=a_1t_1,\qquad 2s(a)=-(L_1a)_1t_1.
\tag{1}
\]

An actual order-two endpoint distribution would provide \(t_2=D_2e\in S_2\otimes_RM\). Its distribution law, conformal covariance and weight-two mode covariance require
\[
2t_2=Tt_1,\qquad L_1t_2=t_1,\qquad L_2t_2=0,
\tag{2}
\]
and
\[
\begin{aligned}
a_0t_2&=T^{[2]}t_a,\\
a_1t_2&=a_0t_1,\\
a_2t_2&=t_a,\\
a_3t_2&=3a_2t_1-3s(a).
\end{aligned}
\tag{3}
\]
These are necessary rows of the full endpoint system. The weight-two rows alone are not claimed sufficient for all state modes.

## The current correction cancels in the original Gram row

The standard invariant form has current sign
\[
x_1y=-B(x,y)\mathbf1\qquad(x,y\in S_1).
\tag{4}
\]
Since \(L_1S_1=0\), the full opposite-field adjoint gives, without assuming quasiprimary weight-two states,
\[
\begin{aligned}
a_2u&=B(L_1a,u)\mathbf1 &&(a\in S_2,\ u\in S_1),\\
a_3x&=\bigl(B(a,x)+B(L_1a,L_1x)\bigr)\mathbf1
&&(a,x\in S_2).
\end{aligned}
\tag{5}
\]
For the second equality, the two surviving adjoint terms are \(a_{-1}\mathbf1=a\) and \((L_1a)_{-2}\mathbf1=TL_1a\). The second term pairs as \(B(x,TL_1a)=B(L_1x,L_1a)\). The divided \(L_1^{[2]}a\) term is zero because \(L_1S_1=0\) on the torsion-free seed.

Apply (5) to (3), and retain \(L_1t_2=t_1\). This gives
\[
B(a,t_2)=2B(L_1a,t_1)-3s(a).
\tag{6}
\]
By (1) and the actual current sign (4), \(B(L_1a,t_1)=2s(a)\). Therefore the entire correction in (6) reduces integrally to
\[
\boxed{\beta_{2,M}(t_2)=s,\qquad
\beta_{2,M}(x)(a)=B(a,x).}
\tag{7}
\]
No coefficient has been canceled in \(M\). In the current-free case the earlier row \(\beta_{2,M}(t_2)=-3s\) agrees with (7), because (1) gives \(2s=0\).

## Gram divisibility makes the first obstruction immune to coefficient enlargement

Suppose the original seed satisfies \(B(S_2,S_2)\subset2R\), as does the supplied simultaneous seed, whose positive-grade form lies in \(12R\). There is then an actual integral lattice map
\[
\widetilde\beta_2=\beta_2/2:S_2\longrightarrow S_2^\vee.
\]
The notation divides the entries of the original integral Gram matrix; it does not divide an element of the torsion module. Tensoring this map with \(M\), equations (2) and (7) give the stronger exact condition
\[
\boxed{s=(\widetilde\beta_2\otimes M)(Tt_1).}
\tag{8}
\]
In particular,
\[
\boxed{t_1=0\quad\Longrightarrow\quad s(a)=0
\text{ for every }a\in S_2.}
\tag{9}
\]
This is valid for every coefficient module, including \(K/R\). Thus enlarging a finite coefficient module into the divisible module \(K/R\) cannot remove a nonzero first dyadic top functional when \(t_1=0\). More directly, every possible \(t_2\) is then killed by two, while \(\beta_{2,M}(t_2)=\widetilde\beta_{2,M}(2t_2)=0\).

For fixed \(t_1\), two solutions of \(2t_2=Tt_1\) differ by an element killed by two, and their original Gram images agree. The prescribed functional in (8) is consequently independent of the choice of a possible half-translate. The remaining annihilator and full-state covariance equations can still obstruct that choice.

There is also a bounded-image consequence. If \(\beta_2\) has entries in \(2^bR\) and the genuine character is killed by \(2^k\), then its reconstructed \(t_1\) is killed by \(2^k\), and (8) gives
\[
2^{\max(k-b+1,0)}s=0.
\tag{8a}
\]
For the supplied \(4R\) Gram divisibility, every character killed by two that admits \(D_2\) has \(s=0\), even if \(t_1\ne0\).

## An exact full-state test at order two

The weight-two obstruction can be placed inside a necessary and sufficient linear test for the entire second distribution. Write the fixed normalized cocycle as \(\xi(a)_m\), and define
\[
R_x(v)=v_{-1}x,\qquad P(v)=v_{-2}t_1,\qquad A_1=R_{t_1}.
\]
For an unknown \(x\in S_2\otimes_RM\), creation covariance forces
\[
A_2=P+R_x.
\tag{10}
\]
There is a compatible distribution through order two if and only if \(x\) satisfies
\[
\boxed{2x=Tt_1}
\tag{11}
\]
and, for every actual state mode \(a_m\), the following equality of maps from each original grade of \(S\) to its specified grade in \(S\otimes M\):
\[
\boxed{
\begin{aligned}
[R_x,a_m]={}&\xi(a)_mT^{[2]}-T^{[2]}\xi(a)_m
-m\,a_{m-1}A_1-m\,\xi(a)_{m-1}T\\
&+\binom m2\xi(a)_{m-2}-[P,a_m].
\end{aligned}}
\tag{12}
\]
Indeed, (12) is exactly the off-diagonal block of full order-two field covariance after substituting (10). The only new distribution law is \(D_1^2=2D_2\). Its off-diagonal block is
\[
TA_1+A_1T=2P+R_{Tt_1},
\]
so it is equivalent to (11), since evaluating \(R_y\) on \(\mathbf1\) recovers \(y\). Thus a solution constructs the actual operator
\[
D_2=\begin{pmatrix}T^{[2]}&P+R_x\\0&T^{[2]}\end{pmatrix}
\]
on the unchanged extension. Conversely every compatible \(D_2\) yields that solution. This test includes all current contacts and does not replace full covariance by its vacuum coefficient.

If \(M\) has finite length, the unknown space \(S_2\otimes M\) has finite length. An enumeration of the original scalar dual rows in (12) produces affine solution cosets; their underlying descending submodules stabilize. Therefore some finite subset of these actual rows gives the same solution set as the complete system. This establishes existence of a finite linear test, with no asserted uniform state-height or stopping bound. The rows retain the literal dual of each actual output grade.

## The first nonzero prime-power vacuum defect

Suppose the extension admits distribution through \(q=p^r\), with \(r\ge1\), and
\[
t_1=\cdots=t_{q-1}=0.
\]
The distribution law with \(i=p^{r-1}\) gives
\[
\binom qi t_q=T^{[i]}t_{q-i}=0.
\]
The binomial coefficient has exactly one factor of \(p\): the addition of \(i\) and \(q-i\) has exactly one carry in base \(p\). Hence
\[
\boxed{pt_q=0.}
\tag{13}
\]

The full positive-coordinate contribution can be retained without requiring divided \(L_1\)-invariance of \(t_q\). For \(a\in S_h\) and \(l>0\), its original adjoint-vacuum state is
\[
\boxed{
w_l(a):=a_{h+l-1}^{\star}\mathbf1
=(-1)^h\sum_{j\ge\max(0,h-l)}
T^{[l-h+j]}L_1^{[j]}a\in S_l.
}
\tag{14}
\]
The sum is finite. Every term belongs to the original seed by its supplied divided translation and coordinate closure. In particular,
\[
a_{h+l-1}x=B(w_l(a),x)\mathbf1
\qquad(x\in S_l\otimes M).
\tag{15}
\]
This formula includes every positive \(L_1\) descendant; none is discarded because ordinary \(L_1x\) happens to vanish.

If \(B(S_q,S_q)\subset pR\), equations (13)–(15) give \(a_{h+q-1}t_q=0\) for every \(a\). Apply order-\(q\) covariance to the zero vector \(a_{h+q-1}e\). The only remaining term is
\[
\binom{h+q-1}{q}\,a_{h-1}e=0.
\]
For \(1\le h\le q\), this binomial is congruent to one modulo \(p\), since adding \(q\) and \(h-1<q\) causes no carry. Thus
\[
\boxed{a_{h-1}e=0\qquad(a\in S_h,\ 1\le h\le q).}
\tag{16}
\]
Only the original grade-\(q\) Gram divisibility was used in this first-nonzero-defect statement.

## A finite range with nonzero intermediate defect

There is a stronger useful consequence when the original form has a fixed higher divisibility. Suppose
\[
t_1=0,\qquad J=p^b,\qquad
B(S_l,S_l)\subset p^bR\quad(1\le l\le J),
\]
and an actual distribution action is supplied through order \(J\). Intermediate \(t_l\) need not vanish. The distribution law on the vacuum gives
\[
l\,t_l=T^{[l-1]}t_1=0,
\]
so \(p^b t_l=0\) for every \(1\le l\le J\). By (14)–(15), all top scalar contacts
\[
a_{h+l-1}t_l
\]
vanish by the original grade-\(l\) Gram divisibility. Order-\(J\) covariance on \(a_{h+J-1}e=0\) is exactly
\[
0=\sum_{l=1}^{J}(-1)^{J-l}
\binom{h+J-1}{J-l}a_{h+l-1}t_l
+(-1)^J\binom{h+J-1}{J}a_{h-1}e.
\]
Every summand with \(l>0\) is therefore zero before any cancellation of a coefficient in \(M\). The final binomial is a unit for \(h\le J\), proving
\[
\boxed{a_{h-1}e=0\qquad(a\in S_h,\ 1\le h\le p^b).}
\tag{17}
\]
For the supplied simultaneous seed \(B(S_l,S_l)\subset12R\), this forces top vacuum functionals through weight four at two, provided \(D_4\) exists, and through weight three at three, provided \(D_3\) exists. It does not require \(S_1=0\), and it does not set \(t_2\) or any other intermediate torsion state to zero.

More generally, if \(p^a t_1=0\), the same argument works through \(J=p^r\) whenever the original relevant Gram matrices lie in \(p^{a+r}R\). This follows from \(p^{a+v_p(l)}t_l=0\). For example, the supplied dyadic \(4R\) Gram divisibility already makes the weight-two top functional vanish when \(2t_1=0\) and \(D_2\) exists.

## The prime-power ambiguity cannot adjust the Gram row

At a general sequential lifting step \(q\), with all lower \(t_l\) fixed, the new vacuum vector must solve
\[
\binom qi t_q=T^{[i]}t_{q-i}\qquad(1\le i<q).
\tag{18}
\]
If \(q\) is not a power of the residue prime, at least one displayed binomial is a unit, so these equations determine \(t_q\) uniquely if they are consistent. If \(q=p^r\), the ideal generated by these binomials is \(pR\), so any two solutions differ by a vector killed by \(p\). Full covariance still has to be checked in both cases.

When \(q=p^r\) and the original \(\beta_q\) has entries in \(pR\), this ambiguity has zero original Gram image. More concretely, take \(i=p^{r-1}\), write \(\binom qi=pu\) with \(u\in R^\times\), and put \(\widetilde\beta_q=\beta_q/p\). Every possible solution has the forced Gram image
\[
\boxed{
\beta_{q,M}(t_q)=u^{-1}
(\widetilde\beta_q\otimes M)(T^{[i]}t_{q-i}).
}
\tag{19}
\]
Thus the original scalar rows of higher covariance cannot be repaired by choosing another prime-power vacuum defect with the same lower distribution data. Equation (19) divides only the integral Gram matrix and the unit \(u\), never a torsion value by \(p\). The remaining state-valued equations can still fail.

## Scope

The finite conditions above test a genuine original character once its normalized vacuum data are known. They do not construct that character or prove that its endpoint extension admits \(D_2\), much less the order \(J=p^s>n\) required by the conditional selected-period theorem. A nonzero top functional forbidden by (9), (16), or (17) would rule out that endpoint premise on the actual original seed; it would not contradict the conditional theorem. No ordinary trace is substituted for the unknown functional, and no scalar equivalent character is selected. The original selected character and its full finite endpoint lift remain unresolved.
