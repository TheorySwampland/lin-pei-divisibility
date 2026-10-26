# Divided regular return on the pairing layer

Author derivation, 2026-10-27, from clean commit \(\mathtt{3f2ace2}\). The [entry](../ENTRY.md) and current next step were read in full. This continues the actual [root interface](pairing-layer-root-interface.md), with the original critical rank and OPE contraction retained.

One complementary divided return has a uniform expression as an ordinary return through a lower grade. At old weight two it is the identity on every higher pairing layer, not merely on the conformal line. The diagonal return is \(nI\), so their total is \((n+1)I\). Two nondegenerate images in old weight eight reproduce the entire original weight-two OPE functional separately. Their sum can nevertheless be isotropic. This identifies a concrete endpoint correction and balanced cancellation, without evaluating the full critical trace at arbitrary \(n\).

## Actual operator

Work under the hypothetical failure \(3\nmid nD\), where \(c=24n\) and \(D=\dim V_n\). Let
\[
G_s=F^s/(F^{s+1}+\pi F^{s-1}),\qquad
F^s=M\cap\pi^sM^\#,\qquad e=v_\pi(3).
\]
The accepted critical-rank identity remains
\[
D=\sum_{s\ge e}\dim_k(G_s)_n.
\tag{1}
\]
All finite blocks of grades have only finitely many contributing layers.

On one actual layer put
\[
T=L_{-1},\quad E=L_1,\quad F=L_{-2},\quad U=L_2,\quad H=L_0,
\]
\[
C=H^2-H-TE,\qquad P=C^2,\qquad Q=1-P,\qquad
B_+=U^3/3,\quad B_-=F^3/3.
\tag{2}
\]
The quotients by three in (2) are supplied integral operators before reduction. The [Möbius construction](layer-mobius-euler.md) gives
\[
P=P^2=P^\dagger,\qquad C|_{PG_s}=2,\qquad C^2|_{QG_s}=0.
\tag{3}
\]
Write \(S_h=(PG_s)_h\). When \(h\equiv2\pmod3\), the same construction gives
\[
E S_h=0,\qquad P_hT=0.
\tag{4}
\]
The second identity follows because \(P\) commutes with \(T\), and \(T\) annihilates the Steinberg space in residue one.

The needed mixed commutators have direct integral formulas:
\[
\begin{aligned}
[E,B_-]&=3TF^2-3L_{-3}F-L_{-5},\\
[B_+,T]&=3EU^2+3L_3U-L_5.
\end{aligned}
\tag{5}
\]
For example, expand \([E,F^3]/3\) using \([E,F]=3T\), then move \(T\) to the left. Consequently, on every layer,
\[
[E,B_-]=-L_{-5},\qquad [B_+,T]=-L_5.
\tag{6}
\]
No division inside the residue field occurs.

## Uniform complementary return

Let \(x\in S_h\), \(h\equiv2\pmod3\), and set
\[
z=L_{-5}x,\qquad b=B_-x.
\]
Since \(Ex=0\),
\[
Ez=[E,L_{-5}]x=6L_{-4}x=0.
\]
The grade of \(z\) is \(h+5\equiv1\), so \(Cz=0\). Equation (6) now gives
\[
Eb=-z,\qquad Cb=2b+Tz,\qquad C(Tz)=0.
\]
Applying \(C\) once more yields \(Pb=b-Tz\). Thus the actual off-diagonal map is
\[
\boxed{Q_{h+6}B_-P_h=TL_{-5}P_h.}
\tag{7}
\]
Its image is in the regular block with \(C=0\); there is no appeal to semisimplification.

Use (4) and (6) on the return:
\[
\begin{aligned}
P_hB_+Q_{h+6}B_-P_h
&=P_hB_+TL_{-5}P_h\\
&=-P_hL_5L_{-5}P_h.
\end{aligned}
\]
The ordinary Virasoro commutator is
\[
[L_5,L_{-5}]=10H+10cI.
\]
It acts by \(2I\) on the indicated residue, since \(c=24n\). Therefore
\[
\boxed{
P_hB_+Q_{h+6}B_-P_h
=P_h-P_hL_{-5}L_5P_h.
}
\tag{8}
\]
In the notation of the root-interface note,
\[
\boxed{
v_s^+(h)=\dim_kS_h-
\operatorname{Tr}_{S_h}(P_hL_{-5}L_5P_h),
\qquad h\equiv2\pmod3.
}
\tag{9}
\]
The remaining ordinary return factors through the lower old grade \(h-5\). Formula (9) evaluates one complementary term; it does not remove the opposite return or the outgoing shift in the full interface.

The companion [mixed-return calculation](pairing-layer-mixed-return.md) expresses that opposite term through old grade \(h-7\), with the regular nilpotent Casimir retained.

## Complete old-weight-two return

Now use the actual hypothesis \(V_1=0\). On every nonzero higher layer of old weight two, \(E=0\), hence \(C=2I\). Thus the first-root projector satisfies
\[
P|_{(G_s)_2}=I.
\tag{10}
\]
All such layers have \(s\ge e\), and \((G_s)_0=0\). Thus \(U\) also annihilates their weight-two spaces. The second root's Casimir \(H^2+H-FU\) is zero there.

Set \(X_s=(G_s)_2\), and define two actual maps into old weight eight:
\[
i_R=Q_8B_-|_{X_s}=TL_{-5}|_{X_s},\qquad
i_S=P_8B_-|_{X_s}.
\tag{11}
\]
Since \(L_5X_s=0\), equation (8) gives
\[
i_R^\dagger i_R=I.
\]
The divided commutator on \(X_s\) is \([B_+,B_-]=(n+1)I\), and \(B_+X_s=0\). Hence
\[
\boxed{
i_R^\dagger i_R=I,\qquad
i_S^\dagger i_S=nI,\qquad
i_R^\dagger i_S=0,\qquad
B_+B_-|_{X_s}=(n+1)I.
}
\tag{12}
\]
Both maps are injective because \(n\) is a unit. Their images are orthogonal nondegenerate copies of \(X_s\), with forms \(b_s\) and \(nb_s\). In particular, each first-root block in old weight eight has dimension at least \(\dim X_s\).

When \(n\equiv2\pmod3\), the image of their sum \(B_-=i_R+i_S\) is isotropic:
\[
b_s(B_-x,B_-y)=(n+1)b_s(x,y)=0.
\]
Both orthogonal components remain nondegenerate. This is an actual balanced cancellation, not a positivity contradiction.

Old weight two is the original critical grade only when \(n=2\). Equations (10)–(12) must not be read as an evaluation of all \((G_s)_n\) for arbitrary \(n\).

## Integral conformal-state formula

The conformal line gives a direct state-level witness. Its class \(\bar\omega\in(G_e)_2\) is nonzero, with \(B(\omega,\omega)=12n\) of exact valuation \(e\). Put
\[
b=B_-\omega=\frac{L_{-2}^4\mathbf1}{3},\qquad
z=L_{-5}L_{-2}\mathbf1,\qquad
w=(L_{-5}L_{-3}+L_{-6}L_{-2})\mathbf1.
\tag{13}
\]
The first state is integral by the supplied divided action. Direct characteristic-zero identities are
\[
Tz=w+3L_{-6}L_{-2}\mathbf1,\qquad
Ez=6L_{-4}L_{-2}\mathbf1,
\tag{14}
\]
\[
Eb=
\left(6L_{-3}L_{-2}^2+8L_{-5}L_{-2}+9L_{-7}\right)\mathbf1,
\tag{15}
\]
and, using the integral lift \(C=H^2-H-TE\),
\[
Cw=
3\left(9L_{-5}L_{-3}+4L_{-6}L_{-2}-4L_{-4}^2\right)\mathbf1.
\tag{16}
\]
These give
\[
Cb=2b+w,\qquad Cw=0,\qquad Qb=w,\qquad Pb=b-w
\quad\text{in }G_e.
\tag{17}
\]
Here \(3M\subseteq\pi F^{e-1}\), so the displayed integral multiples of three genuinely vanish in \(G_e\).

For an independent direct evaluation of the positive return,
\[
\begin{aligned}
Uw&=\left(7L_{-3}^2+8L_{-4}L_{-2}+\frac c2L_{-6}\right)\mathbf1,\\
U^2w&=\left(48L_{-2}^2+(70+8c)L_{-4}\right)\mathbf1,\\
U^3w&=(96c+804)\omega.
\end{aligned}
\tag{18}
\]
Consequently
\[
B_+w=(32c+268)\omega=\omega\quad\text{in }G_e.
\tag{19}
\]
Also
\[
B_+B_-\omega
=512(n+1)(3n+1)(3n+2)\omega
\equiv(n+1)\omega\pmod3.
\tag{20}
\]
The two separate returns in (12) are therefore \(1\) and \(n\) on this line.

The same unit has a shorter endpoint interpretation:
\[
B_+z\in(G_e)_1=0,\qquad
B_+Tz=-L_5z=-(10c+20)\omega=\omega.
\tag{21}
\]
Thus commuting the raw degree-six map through the final regular edge \(T\) would miss the unit \([B_+,T]z\). The [finite mode-transfer construction](layer-mode-transfer.md) retains precisely this correction.

## Full weight-two state functional

The two embeddings in (11) retain more than rank. Let \(a\in M_2\), write \(A_h=a_1|_{(G_s)_h}\), and put
\[
\lambda(a)\mathbf1=L_2a.
\]
Since \(V_1=0\), \(L_1a=0\). Since \(\omega\in F^e\),
\[
\lambda(a)=B(\omega,a)\in3R.
\tag{22}
\]
The characteristic-zero covariance formula is
\[
[L_m,a_j]
=(m+1-j)a_{m+j}
+\binom{m+1}{3}\lambda(a)\delta_{m+j,1}I.
\tag{23}
\]
Its scalar term vanishes on every layer. In particular \(A_h^\dagger=A_h\).

On \(X_s\), all state modes \(a_j\) with \(j\ge2\) vanish, because their target grades are at most one. Equations (5), (23), and the integral divided commutator give
\[
[E,B_-]=-L_{-5},\qquad
[a_2,B_-]=-a_{-4},\qquad
[B_+,a_1]=2a_3U^2
\quad\text{on the layer}.
\tag{24}
\]
For the middle formula, before reduction,
\[
[B_-,a_2]=-3a_0F^2+3a_{-2}F+a_{-4}.
\]
Thus its displayed residue did not discard an unaccounted division.

For \(x\in X_s\), the relations \([U,B_-]=F^2(H+2)\), \(Ux=0\), and \(Hx=2x\) imply
\[
U^2B_-x=0.
\]
Using (12) and (24) gives
\[
B_+A_8B_-=(n+1)A_2.
\tag{25}
\]
Next, \(i_R^\dagger=L_5E\) as a map from grade eight to grade two. Equation (24) and \([a_1,L_{-5}]=5a_{-4}\) give
\[
EA_8B_-x=-L_{-5}A_2x,
\qquad
i_R^\dagger A_8B_-=A_2.
\tag{26}
\]
Finally,
\[
EA_8TL_{-5}x=L_{-5}A_2x+2a_{-4}x
\quad\text{in }G_s.
\]
Applying \(L_5\), using (23) and (22), yields
\[
i_R^\dagger A_8i_R=A_2.
\]
Subtracting this identity from (26), taking adjoints, and then using (25) proves the full matrix identity
\[
\boxed{
\begin{pmatrix}i_R^\dagger\\i_S^\dagger\end{pmatrix}
A_8
\begin{pmatrix}i_R&i_S\end{pmatrix}
=
\begin{pmatrix}A_2&0\\0&nA_2\end{pmatrix}
\quad\text{for every }a\in M_2.
}
\tag{27}
\]
This is a statement about the original state zero modes. It is not merely their evaluation on \(\omega\). It does not assert that the two images are invariant under every state mode: (27) specifies their actual diagonal and mutual matrix elements.

## Original OPE contraction

Let
\[
\Pi_R=i_Ri_R^\dagger,\qquad
\Pi_S=n^{-1}i_Si_S^\dagger
\]
be the nondegenerate image projectors in \((G_s)_8\). Let \(\gamma_{s,h}(J)\) denote the actual corrected bilinear OPE contraction at old grade \(h\), with \(J\) inserted into its coevaluation. Its defining functional is
\[
\langle\gamma_{s,h}(J),\bar a\rangle
=\operatorname{Tr}_{(G_s)_h}(J\,o_h(a)),
\qquad a\in M_2.
\tag{28}
\]
This uses the same finite bilinear OPE operation as the accepted critical Casimir, with the displayed old grade and actual nondegenerate subspace.

Perfect duality and (27) give actual state-class identities
\[
\boxed{
\gamma_{s,8}(\Pi_R)=\gamma_{s,2}(I),
\qquad
\gamma_{s,8}(\Pi_S)=\gamma_{s,2}(I).
}
\tag{29}
\]
Each image therefore retains the complete old-weight-two OPE functional after its own form is used in the coevaluation.

When the original critical parameter is \(n=2\), all the critical layers are \(X_s\), and their original holomorphic identity is
\[
\sum_{s\ge e}\gamma_{s,2}(I)
=\bar\kappa_2=\overline{\frac D{12}\omega}.
\tag{30}
\]
Summing either side of (29) gives this same full \(\bar\kappa_2\). In contrast, (25) is zero for \(n=2\), because \(n+1=0\) in \(k\). Its zero comes from the two retained matrix entries \(A_2+2A_2\), not from vanishing of either OPE contraction in (30). The isotropic image of \(B_-\) has no nondegenerate coevaluation of its own and cannot replace both images in (29).

For arbitrary \(n\), equation (1) still requires every \((G_s)_n\). The uniform formula (9), the lower-return formula in the mixed-return note, and the finite transfer correction are available on those actual carriers. Their combined critical OPE contribution and outgoing return remain to be controlled.

The new identities were derived above from supplied integral operators. A finite symbolic vacuum-descendant calculation through old weight eight checked (15)–(20), including the divided complementary coefficient \(1\). No unchanged result was reaudited and no VOA-family divisibility scan was made.
