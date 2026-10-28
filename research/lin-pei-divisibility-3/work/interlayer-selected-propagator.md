# A Rees comparison retaining the original selected propagator

Eleventh-batch research, 2026-10-28. There is a canonical finite-grade Rees family whose two reflected lattice legs pair perfectly and whose coevaluation is the original physical propagator. It specializes to the perfect Jantzen layers at its node, while retaining explicit mode matrices between different layers away from that node. On the actual selected stress block, the same-leg cap has a precisely computed pole: its regularity is equivalent to \(\mathcal T_2\in R\). Extending the individual literal trace-state map is stronger and already requires the full local Lin–Pei divisibility.

These new constructions are author derivations awaiting independent review. The Gram filtration and actual integral adjoints from [residual-form-trace-obstruction.md](residual-form-trace-obstruction.md) are accepted input. No perfect physical seed, quotient-dual propagator, or full positive-coordinate action on the Gram filtration is assumed.

## The canonical reflected lattice family

Fix one actual finite grade \(P=S_h\), with its original invariant form \(B\), and let \(P^\#\) be the physical dual lattice. Define, for every integer \(r\),

\[
P^{[r]}=
\begin{cases}
P\cap\pi^rP^\#,&r\ge0,\\
P,&r<0.
\end{cases}
\]

Use the ring and involution

\[
\mathscr A=R[t,v]/(tv-\pi)\subset K[t,t^{-1}],
\qquad v=\pi/t,
\qquad \sigma(t)=v,\quad\sigma(v)=t.
\tag{1}
\]

The variable \(v\) is a Rees parameter; the external coefficient-pushout basis \(u\) is not renamed or identified with it. Define the two actual lattice families inside the common generic vector space by

\[
\mathscr P=\sum_{r\in\mathbb Z}t^{-r}P^{[r]},
\qquad
\mathscr P^\sigma=\sum_{r\in\mathbb Z}v^{-r}P^{[r]}.
\tag{2}
\]

Multiplication by \(t\) preserves the first module because \(P^{[r]}\subset P^{[r-1]}\); multiplication by \(v\) preserves it because \(\pi P^{[r]}\subset P^{[r+1]}\). Thus (2) defines \(\mathscr A\)-modules without choosing a decomposition.

For verification, choose an orthogonal Jordan decomposition of the original finite Gram lattice,

\[
(P,B)=\mathop{\perp}_a(P_a,\pi^aU_a),
\tag{3}
\]

with each \(U_a\) unimodular; dyadic rank-two blocks are permitted. Then \(P^{[r]}\cap P_a=\pi^{\max(r-a,0)}P_a\). Consequently

\[
\mathscr P=\bigoplus_a t^{-a}P_a\otimes_R\mathscr A,
\qquad
\mathscr P^\sigma=\bigoplus_a v^{-a}P_a\otimes_R\mathscr A.
\tag{4}
\]

In particular both are finite free over \(\mathscr A\). The construction is canonical even though (3) is useful for displaying it.

The original form gives a canonical perfect mixed pairing

\[
\boxed{B_{\mathrm{Rees}}:\mathscr P\otimes_{\mathscr A}\mathscr P^\sigma\longrightarrow\mathscr A.}
\tag{5}
\]

Indeed, for \(x\in P^{[r]}\), \(y\in P^{[s]}\), the valuation of \(B(x,y)\) is at least \(\max(r,s)\), so \(t^{-r}v^{-s}B(x,y)\in\mathscr A\). In (4), the paired block matrix is exactly \(U_a\), because \(\pi^a t^{-a}v^{-a}=1\). This proves perfectness while keeping the physical form fixed.

At \(t=1\), the two legs are respectively \(P\) and \(P^\#\). At \(v=1\), their roles reverse. At the closed node \((t,v)=(0,0)\), the degree-\(r\) piece of the first fiber is

\[
\frac{P^{[r]}}{P^{[r+1]}+\pi P^{[r-1]}}
\simeq J^r_h.
\tag{6}
\]

Here \(P^{[r]}\cap\pi P=\pi P^{[r-1]}\). The two node fibers therefore identify with the original Jantzen layers, and (5) specializes to the original forms \(b_r\), not newly assigned pairings.

## The mixed coevaluation is the original one

Let \(e_{a,i}\) be a basis of \(P_a\). The coevaluation of (5) is

\[
\mathsf c_{\mathrm{Rees}}
=\sum_{a,i,j}(U_a^{-1})_{ij}
\bigl(t^{-a}e_{a,i}\bigr)\otimes
\bigl(v^{-a}e_{a,j}\bigr).
\tag{7}
\]

Inside the common generic physical tensor space,

\[
\boxed{
\mathsf c_{\mathrm{Rees}}
=\sum_{a,i,j}\pi^{-a}(U_a^{-1})_{ij}
e_{a,i}\otimes e_{a,j}
=\mathsf c_P.
}
\tag{8}
\]

Thus the family supplies an integral mixed coevaluation which is literally the original propagator. The two families of lattice legs are different. Identifying them solely at the node would forget the relation \(tv=\pi\) responsible for the coefficients in (8).

## Actual modes and their correction between layers

Let \(A:P_h\to P_ell\) be any original mode or finite mode word whose original adjoint \(A^\dagger\) is integral. Both preserve the Gram filtration. Hence (2) gives canonical integral maps \(\mathscr R(A)\) on the first legs and reflected maps on the second, with

\[
B_{\mathrm{Rees}}(\mathscr R(A)x,y)
=B_{\mathrm{Rees}}(x,\mathscr R(A^\dagger)^\sigma y).
\tag{9}
\]

This retains the complete VOA adjoint and every divided-Möbius term. It makes (7) natural for actual rectangular mode paths.

The correction is explicit in (3). If \(A_{ba}:P_{h,a}\to P_{\ell,b}\) is a block, then

\[
(A^\dagger)_{ab}
=\pi^{b-a}U_{h,a}^{-1}A_{ba}^{\mathsf t}U_{\ell,b}.
\tag{10}
\]

Thus \(A_{ba}\) is divisible by \(\pi^{a-b}\) when \(a>b\). In the Rees bases, the actual block becomes

\[
\boxed{
\mathscr R(A)_{ba}=
\begin{cases}
t^{b-a}A_{ba},&b\ge a,\\
v^{a-b}\bigl(A_{ba}/\pi^{a-b}\bigr),&b<a.
\end{cases}
}
\tag{11}
\]

Every entry is integral. At the node, only equal-depth blocks remain; at \(t=1\), (11) is the original mode matrix. Therefore the family retains the actual maps which are absent from the direct sum of perfect layers.

For a complete closed mode word \(W\), this gives

\[
\operatorname{Tr}_{\mathscr P_h}\mathscr R(W)
=\operatorname{Tr}_{P_h}W\in R.
\tag{12}
\]

More explicitly, consider a block path \(a_0\to a_1\to\cdots\to a_m=a_0\). Divide each descending block by its forced factor \(\pi^{a_{i-1}-a_i}\), leaving an integral block \(\widehat A_i\). Its contribution to (12) is

\[
\boxed{
\pi^{H}\operatorname{Tr}(\widehat A_m\cdots\widehat A_1),
\qquad
H=\sum_i\max(a_i-a_{i-1},0)
=\sum_i\max(a_{i-1}-a_i,0).
}
\tag{13}
\]

At the Rees level its factor is \(t^Hv^H\). Thus reduction to the perfect layers discards only terms with \(H>0\) in an ordinary trace, while the full family supplies their exact powers of \(\pi\). All intermediate physical grades of the original word remain present.

These statements are module and pairing statements for original fixed state modes. They do not make the Gram Rees family a vertex algebra with additive state-filtration degrees. That separate OPE issue is retained in the coordinated interlayer analysis.

## The actual selected stress block

Assume \(n\in R^\times\), which includes the nontrivial ternary branch and the odd-\(n\) dyadic branch. The accepted seed refinement gives \(B(\omega,S_2)\subset12R\), so the actual projection

\[
x\longmapsto\frac{B(\omega,x)}{12n}\,\omega
\]

is integral. Hence \(R\omega\) is an integral orthogonal summand of \(S_2\). Write

\[
s=v_\pi(12),\qquad
12n=\pi^s\eta,\qquad \eta\in R^\times.
\tag{14}
\]

Its Rees basis and reflected basis are

\[
x=t^{-s}\omega,
\qquad y=v^{-s}\omega,
\qquad B_{\mathrm{Rees}}(x,y)=\eta.
\tag{15}
\]

The actual rectangular Virasoro modes are

\[
L_{-2}\mathbf1=\omega,
\qquad L_2\omega=12n\mathbf1,
\qquad L_2\left(\frac\omega{12n}\right)=\mathbf1.
\tag{16}
\]

Thus (11) assigns \(t^s\) to the creation block and \(\eta v^s\) to its annihilation block. Their product is \(12n\), while the mixed dual leg in (8) restores the unit return in (16). In particular the original divided stress state obeys \(L_2e=n\mathbf1\). This is a specific map between the vacuum and stress depths, retained by the family.

The reflected integral section specializing to the selected trace state at \(t=1\) is

\[
\widetilde\tau
=\frac{nD}{\eta}\,y
=t^s\tau,
\qquad \tau=\frac D{12}\omega.
\tag{17}
\]

The factor \(t^s\) is part of its normalization. The cap of two copies in this same reflected leg is

\[
\boxed{
B(\widetilde\tau,\widetilde\tau)
=\frac{n^2D^2}{\eta}\left(\frac tv\right)^s.
}
\tag{18}
\]

At \(t=1\), \(v=\pi\), this is exactly \(nD^2/12\). If \(b=v_\pi(D)\), its order along the component \(v=0\) is \(2b-s\). Consequently

\[
\boxed{
B(\widetilde\tau,\widetilde\tau)\in\mathscr A
\quad\Longleftrightarrow\quad
2v_\pi(D)\ge s
\quad\Longleftrightarrow\quad
\mathcal T_2\in R.
}
\tag{19}
\]

The original orthogonal stress projection makes (18) the full selected scalar: there is no contribution from another Gram block which could cancel this pole. Adding a primal correction \(a\in S_2\) to a reflected lift changes its self-cap by integral terms, since \(B(\tau,a)\in R\). It therefore does not remove the original linking residue.

The perfect mixed cap in (15) pairs opposite Rees legs. Applying it to two node-fiber trace labels would give \(n^2D^2/\eta\), which omits the factor \((t/v)^s\) in (18). Thus the exact comparison identifies the omitted correction rather than assigning the perfect-layer cap to the physical two-dual sewing.

## The individual trace-state map has a stronger extension obstruction

The original trace functional satisfies

\[
\alpha_n(\omega)=\operatorname{Tr}_{S_n}o(\omega)=nD.
\]

Its literal value on the Rees state \(x=t^{-s}\omega\) is therefore

\[
\boxed{\alpha_n(x)=nD\,t^{-s}.}
\tag{20}
\]

This belongs to \(\mathscr A\) exactly when \(v_\pi(nD)\ge s\). On the present unit branch this is \(D/12\in R\), the full local Lin–Pei target. In contrast, the integral reflected lift (17) has

\[
B_{\mathrm{Rees}}(x,\widetilde\tau)=nD.
\tag{21}
\]

Equation (21) differs from the literal trace (20) by the explicit factor \(t^s\). Thus the reflected integral lift is not an extension of the original trace-state map on the Rees-scaled state variable. Declaring it to be that extension would already assume stronger divisibility than the square condition being sought.

The new positive result is the canonical mixed Rees propagator and its actual mode comparison, equations (5)–(13). The selected cap pole (18), and the stronger individual-trace pole (20), are exact source-level obstructions. A useful holomorphic relation must control the two-marked expression with these factors retained; it cannot be supplied by perfectness of the node fiber or by extending the two trace legs separately.

The original elliptic degree-zero and degree-one marks remain distinct. The node-fiber grading in (6) is a Gram-depth grading, not an identification of those cohomological degrees. Likewise, the ordinary trace in (12) does not replace the selected coefficient pushout or identify its external basis \(u\) with the VOA vacuum. Both original critical coefficients still have reflection center \(2n\) when combined into a single coefficient variable.
