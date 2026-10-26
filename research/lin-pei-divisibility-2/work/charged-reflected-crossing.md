# Charged reflected crossing

Author derivation, 2026-10-27, batch 40. The [entry](../ENTRY.md) was reread in full. The actual reflection lift supplies the missing reflected four-point block. Its crossing is reciprocal, rather than the unreflected substitution used previously. This gives a new exact formula for the central reflected operator: the identity plus the singular part of an actual same-charge channel. All coefficient changes preserve the measured finite matrix conductor.

## Actual lift and normalization

Put \(h=nm\), \(N=2h\), and use the actual cyclic extension

\[
A=\bigoplus_{a\in\mathbb Z/m}U_{a,0},\qquad
P^\pm=U_{\pm1,0},\qquad H=P^+_h,
\]

with the same odd prime \(m>\max(2n,3)\). The [reflection lift theorem](charged-reflection-lift.md) constructs an actual VOA automorphism \(R\) of this fixed extension, with

\[
R|_U=r_0,\qquad R(P^\pm)=P^\mp,\qquad R^2=1.
\tag{1}
\]

The proof compares the two actual extension products, kills their symmetric cyclic two-cocycle, and then shows that the square of every lift is a grading character fixed by inversion. Odd \(m\) makes that square trivial. Thus (1) is not inferred just from equality of charge labels.

For the originally chosen semilinear \(f:P^+\to P^-\), there is a scalar \(c\) with \(R|_{P^+}=cf\). The original operator \(J(v\otimes w)=f^{-1}w\otimes fv\) is unchanged by this scalar, and equals \(Rw\otimes Rv\). The original matrix \(F_{ji}=B(u_j,fu_i)\) is symmetric: it is a scalar multiple of the nondegenerate symmetric form

\[
G(u,v)=B(u,Rv).
\tag{2}
\]

Here \(B\) is the normalized invariant bilinear form. This is a complex bilinear statement, with no positivity or integral orthonormalization.

## Reflected tensor as an ordinary block

Choose invariant-form dual bases \(u_i\in H\), \(v^i\in P^-_h\), so \(B(u_i,v^j)=\delta_{ij}\), and write \(G_{ij}=G(u_i,u_j)\). Retain the exact returns and reflected kernel from [the contraction bridge](charged-cover-contraction-bridge.md):

\[
P_r(x,y)=x_{2h-r-1}y,\qquad
K_r^{\rm ref}(i,j;k,l)
=B\bigl(r_0P_r(u_i,v^j),P_r(v^k,u_l)\bigr).
\tag{3}
\]

All charged top states are primary. By (1), the first product is \(P_r(Ru_i,Rv^j)\). Define the actual plane four-point function

\[
\mathscr G_{ij;kl}(t)
=(-1)^hB\bigl(Rv^j,Y(Ru_i,1)Y(v^k,t)u_l\bigr).
\tag{4}
\]

Its charge pattern at \(0,1,t,\infty\) is \((+,-,-,+)\). The primary adjoint formula gives, with no remaining sign,

\[
[t^{r-2h}]\mathscr G_{ij;kl}(t)=K_r^{\rm ref}(i,j;k,l).
\tag{5}
\]

This expresses the original base reflection through actual fields of the extension. No reflected field is moved through the old interface projection.

The scaling \(x\mapsto x/t\) exchanges the two negative-charge positions. Its three finite-coordinate slopes are \(t^{-1}\), and its slope at infinity is \(t\), giving the total factor \(t^{-2h}\). Moreover

\[
v^k=\sum_bRu_b(G^{-1})_{bk},\qquad
Ru_i=\sum_cv^cG_{ci}.
\]

Ordinary locality and primary covariance therefore give the exact tensor relation

\[
\boxed{
\mathscr G_{ij;kl}(t)
=t^{-2h}\sum_{b,c}(G^{-1})_{bk}G_{ci}
\mathscr G_{bj;cl}(1/t).
}
\tag{6}
\]

The Gram factors in (6) are retained. An orthonormal complex basis would simplify the notation but is unnecessary and is not asserted integrally.

## Matrix reciprocity

Keep the original matrices

\[
(\mathcal R_r)_{ki}=\sum_aK_r^{\rm ref}(i,a;k,a),\qquad
\mathcal R(t)=\sum_{r\ge0}\mathcal R_rt^{r-2h}.
\tag{7}
\]

Equation (6) gives

\[
\mathcal R(t)=t^{-2h}G^{-1}\mathcal R(1/t)^{\mathsf T}G.
\tag{8}
\]

Every coefficient is self-adjoint for \(G\). For example, using actual Gram-dual base states,

\[
\mathcal R_r=\sum_\alpha\rho(\tau d_\alpha)\rho(r_0d^\alpha),
\qquad \rho(d)^\sharp=\rho(r_0\tau d),
\]

where \(\sharp=G^{-1}(-)^{\mathsf T}G\). Adjoint reversal, \(r_0\tau=\tau r_0\), and symmetry of the original coevaluation give \(\mathcal R_r^\sharp=\mathcal R_r\). This is also the coefficient identity already retained in the bridge. Hence

\[
\boxed{\mathcal R(t)=t^{-2h}\mathcal R(1/t).}
\tag{9}
\]

The result concerns exactly the original matrices \(\mathcal R_r\), independent of which lift or scalar normalization of \(f\) was used in its proof.

At zero, opposite-charge fusion gives a pole of order at most \(2h\). At one the two negative charges fuse into charge \(-2\), whose states have weights at least \(h\); the pole order is at most \(h\). At infinity opposite-charge fusion gives a bounded function. Consequently

\[
\mathcal P(t)=t^{2h}(1-t)^h\mathcal R(t)
\quad\text{is polynomial of degree at most }3h,
\]

and

\[
\boxed{\mathcal P(t)=(-1)^h t^{3h}\mathcal P(1/t).}
\tag{10}
\]

In particular, if \(h\) is odd then \(\mathcal P(1)=0\): the possible order-\(h\) same-charge pole cancels in this matrix partial contraction. The actual uncontracted three-point product is not thereby zero.

## Integral reciprocal coordinate

Set

\[
q=\lfloor h/2\rfloor,\qquad \epsilon=h-2q,\qquad M=h+q,
\qquad w=t+t^{-1}-2=\frac{(1-t)^2}{t}.
\tag{11}
\]

There are unique matrices \(\mathcal B_j\), \(-q\le j\le h\), such that

\[
\boxed{
t^h\mathcal R(t)=\sum_{j=-q}^{h}\mathcal B_jw^j,
\qquad \mathcal B_h=I_H.
}
\tag{12}
\]

Here the negative powers are exactly the singular part at the same-charge collision \(t=1\). The nonnegative powers are its regular part in the quotient coordinate. The leading vacuum coefficient \(\mathcal R_0=I_H\) gives \(\mathcal B_h=I_H\).

There is an explicit integral construction. Divide \(\mathcal P\) by \((1-t)^\epsilon\), obtaining a palindromic polynomial \(\widehat{\mathcal P}\) of degree at most \(2M\). Then

\[
t^{-M}\widehat{\mathcal P}(t)=\mathcal A(t+t^{-1})
\tag{13}
\]

for a unique polynomial \(\mathcal A\) of degree at most \(M\). To compute it, pair the coefficients of \(t^a,t^{2M-a}\) and use the integer polynomials \(L_s(x)\) defined by

\[
L_1=x,\quad L_2=x^2-2,\quad
L_{s+1}=xL_s-L_{s-1},\qquad
L_s(t+t^{-1})=t^s+t^{-s}.
\]

Keep the middle coefficient separately; it is not divided by two. Finally expand \(w^{-q}\mathcal A(w+2)\), obtaining (12).

For any supplied top lattice \(L\) over a characteristic-zero DVR \(\mathcal O\), the least exponent clearing the coefficients of \(\mathcal P\) into \(\operatorname{End}_{\mathcal O}(L)\) equals the least exponent clearing all the \(\mathcal B_j\). Division by the monic factor \(1-t\), the palindromic coefficient correspondence (13), and translation by two each preserve integrality in both directions. The same conductor is measured by the original finite list \(\mathcal R_0,\ldots,\mathcal R_{3h}\), since multiplication and formal division by \((1-t)^h\) have integer coefficients. Thus the entire rewriting has no additional denominator cost.

## Central reflected return

Taking the coefficient of \(t^0\) in \(\mathcal R(t)=t^{-h}\sum_j\mathcal B_jw^j\) gives a particularly short actual identity:

\[
\boxed{
\mathcal R_{2h}
=I_H+\sum_{r=1}^{q}
\binom{h+r-1}{2r-1}\mathcal B_{-r}.
}
\tag{14}
\]

Indeed, a nonnegative power \(w^j\) contributes
\(t^{-h-j}(1-t)^{2j}\); its constant coefficient is zero unless \(j=h\), when it is one. A power \(w^{-r}\) contributes \(t^{-h+r}(1-t)^{-2r}\), whose constant coefficient is the displayed binomial integer.

The matrices \(\mathcal B_{-r}\) are finite linear combinations of the actual singular same-charge returns, with the coordinate factors in (11) retained. The corresponding direct OPE weights are at least \(h\); for odd \(h\), the maximal odd pole has disappeared from this partial contraction. Formula (14) is not an assertion that these matrices are integral.

At two, choose any actual conductor \(\delta_-\) clearing the negative-power matrices into \(\operatorname{End}_{\mathcal O}(L)\). Lucas's criterion gives

\[
\binom{h+r-1}{2r-1}\text{ odd}
\quad\Longleftrightarrow\quad
(2r-1)\mathbin{\&}(h-r)=0,
\tag{15}
\]

where \(\&\) denotes bitwise intersection. Therefore (14), multiplied by \(\pi^{\delta_-}\), reduces modulo \(2\operatorname{End}_{\mathcal O}(L)\) to precisely those terms. Every surviving \(r\) has

\[
v_2(r)=v_2(h)=v_2(n).
\tag{16}
\]

To see the last condition, when \(h\) is even an odd \(r\) makes the top binomial entry even and the bottom odd. For even \(r\), removing the common last binary digit reduces the same parity test to \((h/2,r/2)\). When the reduced \(h\) becomes odd, the reduced \(r\) must be odd. Further binary restrictions in (15) remain.

## Original trace and arithmetic scope

The [bridge](charged-cover-contraction-bridge.md) gives

\[
G_{\rm sh}/m=\sum_{a+b=4h}\operatorname{Tr}_H(\mathcal C_a\mathcal R_b).
\]

Thus (14) replaces the **original** central reflected factor \(\mathcal R_N\), \(N=2h\), which pairs with the two matrix coefficients isolated by the unreflected Catalan identity. This is the previously missing reflected relation, not a scalar analogy between covers. Every noncentral convolution term and the positive-level first contraction remain. The singular matrices \(\mathcal B_{-r}\), their products with the unreflected matrices, and their joint trace conductor still require control.

Existence of \(R\) over the coefficient field does not preserve a prior integral model for free. The lift note records the actual stable order \(\mathcal M\cap R\mathcal M\), whose top and relative conductors can change. Likewise replacing \(f\) by a scalar multiple preserves \(J\) but can change lattices transported using \(f\). The identities here hold on the original complex operators and can be measured on the originally chosen top lattice; no lattice replacement is needed just to state them. If lattice stability is used to bound their coefficients, that replacement and its measured costs must be supplied. No division by two, integral orthonormal basis, or perfect pairing has entered the coefficient transformation.

The universal Lin–Pei assertion remains unresolved. The new positive input is the actual reflected crossing relation (6), its intrinsic matrix reciprocity (9), and the finite central return formula (14).
