# The complete exchange cap and its original vacuum correction

Research date: 2026-10-28. Author derivation awaiting review. The complete weight-\((2,2)\) physical cap of an original exterior packet is the trace of an explicit finite operator built from the original weight-two Gram dual. Its matrix-decorated exchange polarization and its full vacuum-critical contribution are computed below. On the actual physically skew creator-kernel direction, the vacuum-critical contribution has zero physical cap exactly; it cannot cancel that direction's exchange defect.

The [entry](../ENTRY.md) was reread in full. The [corrected incoming current comparison](selected-incoming-current-coherence.md), [strict secondary correction](incoming-secondary-quadratic-coherence.md), [complete exterior source](quadratic-exterior-descent.md), [original half-dual lift](undoubled-creator-comparison.md), and [actual creator-kernel contact](creator-conductor-quadratic-defect.md) are inputs. The preceding forced norm obstruction is used only to retain the true conductor; no uniform multiplication-two source is introduced here.

## The original finite matrix coefficient

Let \(P=S_n\), \(E=\operatorname{End}_R(P)\), and \(W=S_2\). Use the original invariant form \(B\), original critical basis \(u_i\), original functional dual \(\varphi_i\), and complete weight-two adjoint
\[
B(\Phi X,a)=\operatorname{Tr}_P(X\rho(a)),
\qquad \rho(a)=a_1|_P.
\tag{1}
\]
Choose any original basis \(e_a\) of \(W\), write \(H_{ab}=B(e_a,e_b)\), and let \(e^a\) be its original physical dual. Put \(R_a=\rho(e_a)\). The identity
\[
\Phi X=\sum_a\operatorname{Tr}(XR_a)e^a
\tag{2}
\]
uses the actual Gram inverse only through the given physical duals. The states \(e^a\) are not promoted to primal currents, and their individual denominators are not canceled.

Keep every matrix decoration
\[
b_{ij}(X)=\Phi(XE_{ji})
=\Phi\bigl((Xu_j)\otimes\varphi_i\bigr).
\tag{3}
\]
The physical cap of the complete opposite exchange field is
\[
\mathsf c(X,Z)=\sum_{i,j}B(b_{ij}(X),b_{ji}(Z)).
\]
Since \(\operatorname{Tr}(XE_{ji}R_a)=(R_aX)_{ij}\), the original matrix-unit contraction gives
\[
\boxed{
\begin{aligned}
\mathsf c(X,Z)
&=\sum_{a,b}(H^{-1})^{ab}
\operatorname{Tr}_P(R_aX R_bZ)\\
&=\operatorname{Tr}_P(Z\mathsf K(X)),\\
\mathsf K(X)
&=\sum_a\rho(e_a)X\rho(e^a).
\end{aligned}
}
\tag{4}
\]
This is a finite equality in the original characteristic-zero field. It represents the actual cap of the bounded product fields; no integrality of its individual summands is asserted. It is independent of both chosen bases.

The operator \(\mathsf K:E_K\to E_K\) is self-adjoint for the ordinary trace pairing:
\[
\operatorname{Tr}(Z\mathsf K(X))
=\operatorname{Tr}(X\mathsf K(Z)).
\tag{5}
\]
Therefore, writing \(\mathsf c(X)=\mathsf c(X,X)\),
\[
\boxed{
\mathsf c(X+Y)-\mathsf c(X)
=2\operatorname{Tr}(X\mathsf K(Y))
+\operatorname{Tr}(Y\mathsf K(Y)).
}
\tag{6}
\]
The condition \(\Phi Y=0\) says \(\operatorname{Tr}(YR_a)=0\) for every \(a\). It does not set either term of (6) to zero: (4) contains the actual two-sided matrix products \(R_aYR_b\).

For the identity decoration there is a second useful finite trace presentation:
\[
\boxed{
\mathsf c(I)=\operatorname{Tr}_P\mathsf K(I)
=\operatorname{Tr}_{W_K}(\Phi\circ\rho).
}
\tag{7}
\]
This is the ordinary trace of the actual complete physical adjoint composed with the original weight-two zero-mode action. It is not replaced by \(D\), \(\dim W\), or the conformal eigenvalue alone.

## A single operator gives the cap of the whole exterior packet

Let \(U\) be a specified finite direct sum of original endpoint grades sufficient for the packet under consideration. For \(a\in W_K\), define its finite endpoint matrix by
\[
(A_a)_{s,r}=\pi_s a_{r-s+1}|_{U_r}.
\tag{8}
\]
Thus, for the original functional \(\varphi\) supported in grade \(s\) and original state \(v\in U_r\),
\[
B(\Psi_2(\varphi,v),a)=\varphi(A_av).
\tag{9}
\]
Equation (8) is a finite representation of this prescribed cap, not a replacement for the full current action. In particular it is not used to truncate intermediate mode paths before taking a current or collision differential.

The actual physical coevaluation of \(W\) defines
\[
\Omega_{22}=\sum_a A_{e_a}\otimes A_{e^a}.
\tag{10}
\]
It commutes with the tensor flip because the original inverse Gram tensor is symmetric. Hence it preserves the actual antisymmetric subspace \(j\Lambda^2U\), where
\(j(v\wedge w)=v\otimes w-w\otimes v\). Let
\[
\mathsf C_{22}=j^{-1}\Omega_{22}j
\quad\text{on }\Lambda^2U_K.
\tag{11}
\]
This is allowed to have the original fractional conductor. No new perfect pairing or integral inverse of \(j\) is claimed.

For an actual integral exterior operator \(L\), retain its original physical half-dual tensor
\[
c_L^{\mathrm{phys}}
=\frac12\sum_{\alpha<\beta}
(\eta_\alpha\otimes\eta_\beta-\eta_\beta\otimes\eta_\alpha)
\otimes j(L(v_\alpha\wedge v_\beta)),
\]
where \(v_\alpha,\eta_\alpha\) are the original endpoint basis and functional dual of \(U\).
The complete selected physical cap is exactly
\[
\boxed{
\operatorname{cap}_{22}(L)
=B\bigl((\Psi_2\otimes\Psi_2)c_L^{\mathrm{phys}}\bigr)
=\operatorname{Tr}_{\Lambda^2U}(L\mathsf C_{22}).
}
\tag{12}
\]
To check the factor, apply the left side to one original wedge coefficient. The four half-dual terms contract to
\[
B(\Psi_2(\varphi,u),\Psi_2(\psi,v))
-B(\Psi_2(\varphi,v),\Psi_2(\psi,u)),
\]
which is \((\varphi\wedge\psi)(\mathsf C_{22}(u\wedge v))\). This is precisely the original factor-two antisymmetric pairing calculation; no half has been discarded.

The ordered integral lift \(p_L\) has the same cap (12), because this physical contraction is invariant under simultaneous exchange of its two factors. Its symmetric-dual current remains part of the actual derived lift. Equality of the two caps does not erase that current or identify their full field images.

For \(L=\Lambda^2X\) on the critical block, (12) gives
\[
\boxed{
\operatorname{cap}_{22}(\Lambda^2X)
=\frac12\bigl(B(\Phi X,\Phi X)-\mathsf c(X)\bigr).
}
\tag{13}
\]
Thus the trace formula (4) is the exchange part of the complete physical exterior cap, not an independent scalar replacement for it.

## The full vacuum-critical decoration is an actual divided operator

Now take \(U=R\mathbf1\oplus P\). For \(n\ge2\), put
\[
R_n=L_1^{[n-2]}+T L_1^{[n-1]}:P\to W,
\qquad S_n=L_1^{[n-2]}:P^\#\to W_K.
\tag{14}
\]
The actual mismatched-grade coefficients are
\[
\Psi_2(\varphi_0,u)=R_nu,
\qquad
\Psi_2(\varphi,\mathbf1)=S_n\varphi^\#.
\]
For an original matrix decoration \(A\in E\), define the whole descendant contraction
\[
\mathsf d_n(A)=\sum_i B(R_nAu_i,S_nu^i).
\]
Moving the original divided adjoint across the form gives
\[
\boxed{
\begin{aligned}
\mathsf d_n(A)&=\operatorname{Tr}_P(A\mathsf D_n),\\
\mathsf D_n
&=T^{[n-2]}L_1^{[n-2]}
+(n-1)T^{[n-1]}L_1^{[n-1]}.
\end{aligned}
}
\tag{15}
\]
Every coefficient in \(\mathsf D_n\) is an original divided mode. This identity uses the original critical coevaluation, not an integral orthogonal splitting.

At \(n=1\), \(\Psi_2(\varphi,\mathbf1)=0\), so define \(\mathsf D_1=0\) and \(\mathsf d_1=0\). The nonzero first leg \(\Psi_2(\varphi_0,u)=Tu\) is retained in the full coefficient family; its paired second leg is zero in this selected coefficient.

The diagonal block of \(\mathsf C_{22}\) on \(\mathbf1\wedge P\) is exactly \(-\mathsf D_n\). Equivalently, the full physical image of the original operator \(A\) on \(\mathbf1\wedge P\) has cap
\[
\boxed{\operatorname{cap}_{22}(A|_{\mathbf1\wedge P})=-\mathsf d_n(A).}
\tag{16}
\]
The minus sign comes from the actual crossed state in
\(\mathbf1\otimes Au_i-Au_i\otimes\mathbf1\); the uncrossed weight-two coefficient has the zero vacuum factor.

Each summand of \(\mathsf D_n\) is physically self-adjoint. Therefore
\[
\boxed{
Y^\star=-Y\quad\Longrightarrow\quad
\mathsf d_n(Y)=\operatorname{Tr}(Y\mathsf D_n)=0.
}
\tag{17}
\]
This is exact in characteristic zero. The original tensor and its current contacts remain, even though this particular cap is zero.

For the identity decoration, the complete divided Möbius identity gives the previously retained value
\[
\boxed{
\mathsf d_n(I)=\binom{n+1}{3}
(\dim V_2+2\dim V_1).
}
\tag{18}
\]
It lies in \(4R\) for odd \(n\), with value zero at \(n=1\). This is the physical constant cap of the full opposite field. The raw fourth-pole product instead contains \(\dim V_2+8\dim V_1\); it is not substituted for (18).

## The complete creator-kernel contact

Use the actual integral kernel \(Y\) from the creator source, with
\[
\Phi Y=0,\qquad \operatorname{Tr}Y=0,
\]
and the literal creator \(h_Y\), \(dh_Y=Y\). For a matrix decoration \(X\), put
\[
R_X=X-(\operatorname{Tr}X)c_0,
\qquad
\mathcal L(X,Y)=\Lambda^2(R_X+Y)-\Lambda^2R_X.
\tag{19}
\]
Its original blocks are
\[
\mathcal L|_{\Lambda^2P}=\Lambda^2Y+\mathfrak X(X,Y),
\qquad
\mathcal L|_{\mathbf1\wedge P}=-(\operatorname{Tr}X)Y.
\]
Combining (6), (13), and (16) gives the complete cap, including the shared vacuum:
\[
\boxed{
\operatorname{cap}_{22}\mathcal L(X,Y)
=-\operatorname{Tr}(X\mathsf K(Y))
-\frac12\operatorname{Tr}(Y\mathsf K(Y))
+\operatorname{Tr}(X)\mathsf d_n(Y).
}
\tag{20}
\]
The last term is the full vacuum-critical decoration. Its ordinary source trace was zero already; equation (20) computes its physical selected cap separately.

For the actual physically skew kernel supplied by the original construction, (17) makes that last term exactly zero. It follows that this lower block cannot restore cap closure for the skew kernel by canceling the exchange terms. This statement concerns its cap only; its full field, original dual conductor, opposite endpoint and current source remain in the packet.

For completeness, \(\mathsf K\) also preserves physical adjoint parity. On \(W\), put \(\sigma=1-TL_1\). The original identities give
\[
\sigma^2=1,\qquad B(\sigma a,\sigma b)=B(a,b),
\qquad \rho(a)^\star=\rho(\sigma a).
\]
Applying these to the same dual contraction (4) gives
\[
\mathsf K(X)^\star=\mathsf K(X^\star).
\tag{21}
\]
Thus \(\mathsf K(Y)\), like \(Y\), is physically skew for the chosen original kernel. No quasiprimary projection or division by two inside the seed is used here.

## The exact cap defect modulo the original four

The original derived exterior creator has
\[
z_L=\operatorname{Tr}(L)c_0+D_{\mathrm{tot}}\mathsf H(p_L).
\]
Consider the specified incoming degree-zero prescription that sends its full weight-\((2,2)\) physical product to twice that product and preserves the original secondary vacuum as \(2c_0\). Its creator-face cap defect is exactly
\[
\boxed{
\delta_{22}(L)
=2\operatorname{cap}_{22}(L)-2\operatorname{Tr}(L)
=2\operatorname{Tr}_{\Lambda^2U}
\bigl(L(\mathsf C_{22}-I)\bigr).
}
\tag{22}
\]
This normalization is fixed by the original observation: \(2c_0\) has physical value \(n/2\), and a cap \(u\in2R\) is observed as \(nu/4\). The sharp secondary contraction is defined only when the relevant defect lies in the original \(4R\). Fractional output vacuum lattices do not change this condition.

Equation (22) is a test of this actual physical coefficient prescription and its original vacuum mark. A further genuine incoming coefficient correction could change it, but must explicitly carry the displayed cap; positive current terms alone have zero cap. It is not asserted that every possible corrected comparison has the same uncorrected prescription.

For the kernel contact (19), its original trace is
\[
\operatorname{Tr}\mathcal L(X,Y)=e_2(Y)-\operatorname{Tr}(XY).
\]
For any original creator kernel, define the complete source operator
\[
\boxed{
\mathsf A_Y^{\mathrm{full}}
=Y-\mathsf K(Y)+\mathsf d_n(Y)I.
}
\tag{23}
\]
Using the integral characteristic identity \(\operatorname{Tr}(Y^2)=-2e_2(Y)\), equations (20) and (22) become
\[
\boxed{
\delta_{22}\mathcal L(X,Y)
=2\operatorname{Tr}(X\mathsf A_Y^{\mathrm{full}})
+\operatorname{Tr}(Y\mathsf A_Y^{\mathrm{full}}).
}
\tag{24}
\]
The identity correction has no constant contribution because \(\operatorname{Tr}Y=0\). For the actual physically skew kernel, it vanishes altogether by (17), leaving \(\mathsf A_Y^{\mathrm{full}}=Y-\mathsf K(Y)\). No half of an unproved even scalar was taken: the displayed characteristic identity is substituted with its original factor two.

The complete finite criterion is consequently
\[
\boxed{
\delta_{22}\mathcal L(X,Y)\in4R\text{ for every }X\in E
\quad\Longleftrightarrow\quad
\mathsf A_Y^{\mathrm{full}}\in2E
\text{ and }\operatorname{Tr}(Y\mathsf A_Y^{\mathrm{full}})\in4R.
}
\tag{25}
\]
To prove necessity, first take \(X=0\), then subtract this value from the values for each original matrix unit. The latter differences are twice the corresponding entries of \(\mathsf A_Y^{\mathrm{full}}\). Sufficiency follows directly from (24). This uses the original perfect ordinary trace pairing on \(E\); it does not assume a perfect physical Gram form.

Thus an actual finite witness is available whenever (25) fails. If \(\operatorname{Tr}(Y\mathsf A_Y^{\mathrm{full}})\notin4R\), use \(X=0\). Otherwise choose an original matrix unit detecting an entry of \(\mathsf A_Y^{\mathrm{full}}\) outside \(2R\). Every such \(X\) has the literal creator \([u_i;-1;\varphi_j;\mathbf1]\), and the packet is the original \(\mathcal L(X,Y)\), with its lower block intact. If both conditions in (25) hold, this cap obstruction vanishes for this kernel direction; no full source filling follows from that fact alone.

## The selected full creator gives one precise finite trace condition

For the complete selected creator, retain
\[
G=(f+D)I_{\mathbf1\wedge P}-I_{\Lambda^2P},
\qquad f=n(2n+1),
\]
\[
t_G=\operatorname{Tr}G=D(f+D)-\binom D2,
\qquad s=B(\tau,\tau)=\frac{nD^2}{12}.
\]
Its complete physical selected cap is
\[
\boxed{
\operatorname{cap}_{22}(G)
=\frac12\bigl(\mathsf c(I)-s\bigr)
-(f+D)\mathsf d_n(I).
}
\tag{26}
\]
All matrix-unit exchange terms and the vacuum-critical tensor are present before contraction.

Its exact creator-face defect in the normalization (22) is
\[
\boxed{
\delta_{22}(G)
=\mathsf c(I)-s-2(f+D)\mathsf d_n(I)-2t_G.
}
\tag{27}
\]
For integer odd \(n\) and even \(D\), the actual integer identity gives \(t_G-s\in2R\), while (18) gives \(\mathsf d_n(I)\in4R\). Therefore
\[
\boxed{
\delta_{22}(G)\equiv\mathsf c(I)-3s\pmod{4R},
\qquad
\mathsf c(I)=\operatorname{Tr}_{W_K}(\Phi\rho).
}
\tag{28}
\]
The congruence is in \(K/4R\); no integrality of \(\mathsf c(I)\) is presupposed. The complete descendant contribution in (27) lies in \(8R\), and its known actual relative primitive is retained from the incoming comparison. That component cannot change the residual condition (28).

Equation (28) is the exact remaining cap condition for this selected coefficient prescription. It is not inferred from \(\Phi(I)=\tau\), because the original exchange trace (7) contains the complete operator \(\Phi\rho\), including all nonconformal and derivative-current directions.

## Scope of the finite operator test

The new result supplies the full finite cap operator (11)–(12), the actual matrix-decorated exchange trace (4), the decorated lower-vacuum operator (15), and the exact creator-kernel and selected-packet conditions (25) and (28). These calculations use the complete selected coefficient of the physical half-dual packet. The full all-weight \(\Psi\) family remains necessary for its current faces; it is not replaced by an equivariance assertion for \(\Phi_2\).

No universal assertion that \(\mathsf A_Y^{\mathrm{full}}\in2E\), that \(\operatorname{Tr}(Y\mathsf A_Y^{\mathrm{full}})\in4R\), or that \(\mathsf c(I)-3s\in4R\) is proved here. These are now specified original finite operator conditions rather than an unnamed cap defect. The lower-vacuum block is computed and cannot provide the missing skew-kernel cancellation. Additional genuine coefficient corrections, full tensor-factor collision and merge maps, and their original current coherences remain possible.

The original \(12n\), physical half-dual factor two, holomorphic clearing coefficient \(\alpha\), fixed primal \([4S\xrightarrow{12}24S]\), both opposite stress endpoints, and higher Tor remain unchanged. No original period is divided or set to zero, and no Lin–Pei divisibility theorem is claimed.
