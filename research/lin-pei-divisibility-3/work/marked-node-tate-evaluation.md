# Marked evaluation of the cubic node correction

The cubic node correction admits explicit residue maps into shifted scalar and state targets. Its ordinary multiplication and dualizing trace kill the positive node Tor groups, but first-jet residues define actual chain maps on the full periodic resolution. After attaching the original state and functional-dual labels, these maps retain neighboring-grade mode returns. Their values are not automatically exhausted by the vacuum scalar \(n\dim V_n/12\).

The first such map needs only the first three terms of the periodic resolution to verify its differential, yet it extends by zero to the whole resolution. This is a finite observation on a specified derived source, not a truncation of the completed Tate complex. The higher odd node degrees retain analogous possible observations. These are author derivations awaiting independent review. The [entry](../ENTRY.md) was reread in full for this batch.

## Node and retained resolution

Use the original rings and map

\[
A=R[[q,X,Y]]/(XY-q^3),\qquad
B=R[[x,y]],\qquad q=xy,\quad X=x^3,\quad Y=y^3,
\tag{1}
\]

where \(R\) is the conformal arithmetic DVR above three. The [node-cone construction](chiral-collision-cone.md) gives

\[
B=A\oplus M_1\oplus M_2,\qquad M_i=Ax^i+Ay^{3-i}.
\tag{2}
\]

Its resolution \(P_\bullet\to B\) has \(P_0=A\oplus A^2\oplus A^2\), \(P_j=A^2\oplus A^2\) for \(j>0\), and the two blocks

\[
\Phi_i=
\begin{pmatrix}Y&-q^{3-i}\\-q^i&X\end{pmatrix},
\qquad
\Psi_i=
\begin{pmatrix}X&q^{3-i}\\q^i&Y\end{pmatrix}.
\tag{3}
\]

The differential \(P_1\to P_0\) is \(\Phi_1\oplus\Phi_2\), and the two matrices then alternate. Put \(D_\bullet=P_\bullet\otimes_A B\). On block \(i\), write

\[
u_i=\binom{y^{3-i}}{-x^i},\qquad
v_i=\binom{x^{3-i}}{y^i}.
\tag{4}
\]

Then

\[
\Phi_i|_B=u_i\begin{pmatrix}y^i&-x^{3-i}\end{pmatrix},
\qquad
\Psi_i|_B=v_i\begin{pmatrix}x^i&y^{3-i}\end{pmatrix}.
\tag{5}
\]

The positive odd cycles are \(v_i f\), modulo \(f\in(x^i,y^{3-i})\); the positive even cycles are \(u_i f\), modulo \(f\in(x^{3-i},y^i)\). Thus every positive homological degree has two length-two node jets as its homology.

The grading in (2) is the diagonalizable \(\mu_3\) grading of the node ring. The constant \(C_3\) used for spectral Tate acts externally on the three original VOA factors. These two actions are kept separate.

## Actual dualizing trace and augmentation

Let

\[
E:B\longrightarrow A
\tag{6}
\]

be projection to the degree-zero summand in (2). On the normalization torus, this is the dualizing Cartier trace:

\[
E(x^r\,d\log x)=
\begin{cases}
X^{r/3}\,d\log X,&3\mid r,\\
0,&3\nmid r.
\end{cases}
\tag{7}
\]

This description uses the dualizing generators \(d\log x=-d\log y\) and \(d\log X=-d\log Y\). It agrees with the original normalized residue convention, and \(E(1)=1\). It does not divide the ordinary module trace by three on arbitrary modules.

Multiplication followed by \(E\) is a perfect finite-module duality in the following precise sense:

\[
\boxed{B\xrightarrow{\ \sim\ }\operatorname{Hom}_A(B,A),
\qquad b\longmapsto(c\mapsto E(bc)).}
\tag{8}
\]

For \(M_i\times M_{3-i}\), its matrix in the original ordered generators is

\[
\begin{pmatrix}X&q^i\\q^{3-i}&Y\end{pmatrix}.
\tag{9}
\]

To prove (8), the dual of the presentation of \(M_i\) is \(\ker\Phi_i^{\mathsf t}\). Transposing the matrix factorization (3) identifies this kernel with the image of the matrix (9), generated exactly by the multiplication pairings with \(x^{3-i}\) and \(y^i\). The relations of these two generators are the presentation of \(M_{3-i}\). The \(A\) summand pairs with itself by the identity. This proves finite duality without asserting that \(B\) is projective over \(A\).

There is also an actual residue map to the smoothing base:

\[
\operatorname{res}_\eta:B\longrightarrow R[[q]],\qquad
\operatorname{res}_\eta(b)
=\operatorname{CT}_x b(x,q/x).
\tag{10}
\]

In the normal form \(b=\sum_{r,s\ge0}b_{rs}x^ry^s\), its value is \(\sum_{r\ge0}b_{rr}q^r\). Opposite branch orientation changes its sign, as required by the dualizing differential. At \(q=0\), (10) is the node augmentation \(b\mapsto b(0,0)\).

Both multiplication maps

\[
B\otimes_A^{\mathbf L}B\longrightarrow B,
\qquad
B\otimes_A^{\mathbf L}B\longrightarrow A,\quad b\otimes c\mapsto E(bc),
\tag{11}
\]

are represented on \(D_\bullet\) by their original degree-zero rows and by zero in positive degrees. The rows annihilate \(\Phi_i\) because (3) consists of actual multiplication relations. They factor through the ordinary tensor \(B\otimes_A B\). Consequently their restriction to

\[
\mathcal N_{B/A}
=\operatorname{fib}(B\otimes_A^{\mathbf L}B\to B\otimes_A B)
\tag{12}
\]

is canonically zero, before or after spectral Tate. The same is true after composing (11) with the ordinary residue (10). This determines exactly what the ordinary node trace can see.

## Explicit shifted jet residue

For a series \(f\in B\), write

\[
[x^a y^b]f=\partial_x^{[a]}\partial_y^{[b]}f(0,0).
\tag{13}
\]

These are integral Hasse coefficient extractions. For \(w=(w_1,w_2)\in D_1\) in a specified block, define

\[
\begin{array}{c|cc}
\text{block}&\lambda_{i,0}(w)&\lambda_{i,1}(w)\\ \hline
i=1&[y]w_2&[y^2]w_2\\
i=2&[x]w_1&[x^2]w_1.
\end{array}
\tag{14}
\]

On the actual odd cycles (4), these maps give

\[
\begin{aligned}
(\lambda_{1,0},\lambda_{1,1})(v_1 f)
&=([1]f,[y]f),\\
(\lambda_{2,0},\lambda_{2,1})(v_2 f)
&=([1]f,[x]f).
\end{aligned}
\tag{15}
\]

Every row in (14) annihilates \(D_2\to D_1\). Indeed, in block one its second component is \(y(xg_1+y^2g_2)\), which has neither a pure \(y\) nor a pure \(y^2\) coefficient. In block two the first component is \(x(x^2g_1+yg_2)\), with the analogous property. Thus

\[
\boxed{\lambda_{i,\epsilon}:D_\bullet\longrightarrow R[1]}
\tag{16}
\]

is an actual \(R\)-linear chain map, zero in every other degree. It is defined on the whole periodic complex. Its first-degree differential check uses only \(D_2\to D_1\); no assertion that the rest of \(D_\bullet\) can be discarded is involved.

The maps have literal residue expressions. For example,

\[
[y^j]w_2
=\operatorname{Res}_{x=0}\operatorname{Res}_{y=0}
\frac{w_2\,dx\,dy}{x\,y^{j+1}},
\tag{17}
\]

and similarly with \(x,y\) exchanged. On the homology jets, the usual complete-intersection residue pairings are

\[
([f],[g])\longmapsto
\operatorname{Res}_{x=y=0}
\frac{fg\,dx\,dy}{x^i y^{3-i}}.
\tag{18}
\]

They are perfect \(R\)-pairings on \(B/(x^i,y^{3-i})\): the basis \(1,y\), respectively \(1,x\), is dual to \(y,1\), respectively \(x,1\). The poles in (17)–(18) explain why these observations do not factor through the regular multiplication trace (11).

For even positive degree, the analogous actual rows are

\[
\begin{array}{c|cc}
\text{block}&\lambda^{\mathrm{ev}}_{i,0}(w)&
\lambda^{\mathrm{ev}}_{i,1}(w)\\ \hline
i=1&-[x]w_2&-[x^2]w_2\\
i=2&[y]w_1&[y^2]w_1.
\end{array}
\tag{19}
\]

They kill the following \(\Phi_i\), and give the constant and first jet of \(f\) on \(u_i f\). By periodicity, (14) and (19) define chain maps \(D_\bullet\to R[j]\) for every specified \(j>0\). There is no single automatic truncation that removes this family from the completed Tate source.

Each row in (14) and (19) is in fact \(A\)-linear for the node augmentation \(A\to R\): multiplication by \(X=x^3\), \(Y=y^3\), or \(q=xy\) makes every indicated coefficient vanish. They are not \(B\)-linear scalar evaluations. Under \(\mu_3\), their output twists must be retained if an equivariant map is wanted. The external constant \(C_3\) acts on state labels independently of this node grading.

The node weights are explicit. Give every resolution basis in block \(i\) weight \(i\), as required by its original generators \(x^i,y^{3-i}\); all entries of (3) have weight zero. The retained homology basis then has weights

\[
\begin{array}{c|c|c}
\text{degree and block}&\text{cycle basis}&\mu_3\text{ weight}\\ \hline
\text{odd},\,i=1&v_1,\;yv_1&0,\;2\\
\text{odd},\,i=2&v_2,\;xv_2&0,\;1\\
\text{even},\,i=1&u_1,\;xu_1&2,\;0\\
\text{even},\,i=2&u_2,\;yu_2&1,\;0.
\end{array}
\tag{19a}
\]

Thus an untwisted \(\mu_3\)-invariant scalar row observes the constant jet in odd degree and the first jet in even degree. The remaining rows carry the displayed node character, or must pair with an opposite character in the actual transported state frame. None of these weight selections is an averaging operation for the external constant \(C_3\).

## Cylinder filtration and an explicit relative cycle

The rows above are supported at \(q=0\). Applying them to \(q^n c_n\) and then informally multiplying by \(q^{-n}\) would lose the selected physical normalization. The correct observation retains the filtered source before taking its node value.

For an integer \(s\ge1\), use the subcomplex \(F^sD=q^sD\). Multiplication by \(q^s\) is injective in every chain degree before finite-jet reduction. Hence the formula

\[
\boxed{\lambda^{\langle s\rangle}(q^s w)=\lambda(w)}
\tag{20}
\]

defines an actual chain map \(F^sD\to R[j]\). At finite order, use

\[
q^sD/q^{s+N+1}D,
\tag{21}
\]

which retains the shifted cutoff. This is not localization at \(q\), which would kill the entire node-supported Tor. In block one, for example, the shifted odd rows are the concrete coefficient extractions

\[
[x^s y^{s+1}]w_2,\qquad [x^s y^{s+2}]w_2
\quad\text{on }w\in q^sD_1.
\tag{22}
\]

Thus the observation is still a finite residue on a specified source.

The vanishing of \(q\) on Tor has a literal homotopy on each retained cycle. For odd cycles,

\[
\begin{aligned}
q(v_1f)&=\Psi_1\binom{yf}{0},\\
q(v_2f)&=\Psi_2\binom{0}{xf}.
\end{aligned}
\tag{23}
\]

For even cycles,

\[
\begin{aligned}
q(u_1f)&=\Phi_1\binom{xf}{0},\\
q(u_2f)&=\Phi_2\binom{0}{-yf}.
\end{aligned}
\tag{24}
\]

Denote the displayed next-degree chain by \(h(z)\), so \(dh(z)=qz\). In the actual inclusion cone

\[
\mathcal Q_s=\operatorname{Cone}(F^sD\hookrightarrow D),
\qquad d(u,v)=(du+v,-dv),
\tag{25}
\]

the retained cycle is

\[
\boxed{\zeta_s(z)=(-q^{s-1}h(z),q^sz).}
\tag{26}
\]

It has total degree \(j+1\) when \(z\) is a degree-\(j\) cycle. The shifted residue on the second component gives an actual chain map

\[
\mathcal Q_s\longrightarrow R[j+1],\qquad
(u,v)\longmapsto\lambda^{\langle s\rangle}(v),
\tag{27}
\]

and sends (26) to \(\lambda(z)\). This is a concrete Bockstein carrier for the cylinder normalization. It uses only degrees through \(j+1\) for the specified cycle and its evaluation, while leaving the rest of the periodic resolution intact.

For the original single critical propagator the exponent is \(s=n\); for its specified threefold critical tensor it is \(s=3n\). The source is still the literal functional-dual tensor

\[
c_m=\sum_\alpha u_{m,\alpha}\otimes\varphi_{m,\alpha},
\qquad
\Delta(q)=\sum_{m\ge0}q^m c_m.
\tag{28}
\]

The physical factors are \(q^{-n}\), respectively \(q^{-3n}\). Equations (20)–(27) record these factors as a filtration comparison. No coevaluation is replaced by a rank before the residue and the chosen cap are applied.

## Original state and dual label

Let \(L\) be any retained finite free tensor of original state blocks and their literal linear duals. Tensoring (16) with \(L\) gives an actual map

\[
D_\bullet\otimes_R L\longrightarrow L[1].
\tag{29}
\]

The same statement holds for the filtered cone (25), with target \(L[2]\). These maps are defined before a physical pairing or a scalar trace is selected. Identifying the literal dual with \(S^\#\) uses the original invariant form; it does not replace \(S^\#\) by \(S\).

The node jets correspond to actual matrix-coefficient jets. For \(a\in S_h\), write

\[
\mathcal Y(a,x)=x^hY(a,x)
=\sum_{d\in\mathbb Z} A_d(a)x^d,
\qquad A_d(a)=a_{h-1-d}.
\tag{30}
\]

The constant and first branch coefficients are \(A_0(a)\) and \(A_1(a)\), with energy degrees zero and one. On the literal dual, the corresponding first coefficient is the full transpose

\[
\boxed{
A_1^\vee(a)
=\left((-1)^h\sum_{j\ge0}
(L_1^{[j]}a)_{h-j}\right)^{\mathsf t}.
}
\tag{31}
\]

The operator inside the transpose has energy degree minus one. More generally, the coefficient of degree \(d\) is the transpose of
\((-1)^h\sum_j(L_1^{[j]}a)_{h+d-j-1}\).
These are the actual divided-adjoint terms of the [node frame](nodal-twisted-trace.md#literal-branch-transport-at-a-node). If \(a\) is quasiprimary, the first term reduces to \((-1)^h a_h\); the general sum in (31) remains part of the source.

Therefore a first node jet can retain a raising mode and a complete lowering adjoint. Its isolated trace on one fixed grade vanishes, but a balanced return with another retained insertion need not vanish. The residue maps (14) extract the two jet coefficients; composing their state outputs with (30)–(31) is an explicit mode observation, rather than a claim that a current quotient is freely generated by those jets.

## Balanced return and the surviving OPE data

For quasiprimary labels \(a\in S_h\), \(b\in S_k\), consider the actual first-jet return

\[
\mathcal R_m(a,b)
=\operatorname{Tr}_{S_m}(a_h b_{k-2}).
\tag{32}
\]

The modes are composed before any endpoint cutoff. The intermediate grade is \(m+1\). Rectangular trace cyclicity and the original mode commutator give the exact recursion

\[
\boxed{
\mathcal R_m(a,b)-\mathcal R_{m-1}(a,b)
=\sum_{j\ge0}\binom hj
\operatorname{Tr}_{S_m}o(a_jb),
}
\tag{33}
\]

with \(\mathcal R_{-1}=0\). Hence

\[
\boxed{
\mathcal R_m(a,b)
=\sum_{r=0}^{m}\sum_{j\ge0}\binom hj
\operatorname{Tr}_{S_r}o(a_jb).
}
\tag{34}
\]

Each \(j\)-sum truncates by the original OPE. For nonquasiprimary labels, substitute every term of (31); the same derivation gives the corresponding finite sum of actual OPE returns. Thus the first node-jet evaluation can retain the products \(a_jb\) and their one-point traces. It does not merely record the dimension of \(S_m\).

The translation return is a distinguished simplification. Taking \(b=\omega\), so \(b_0=T=L_{-1}\), gives

\[
\boxed{
\mathcal R_m(a,\omega)
=\operatorname{Tr}_{S_m}(a_hT)
=h\sum_{r=0}^{m}\operatorname{Tr}_{S_r}o(a).
}
\tag{35}
\]

In particular,

\[
\boxed{\mathcal R_m(\omega,\omega)
=2\sum_{r=0}^{m}r\,\dim S_r.}
\tag{36}
\]

This agrees with the first-node-jet reduction supplied by the current ternary branch. A stress-only row is therefore character-determined. Extra inserted state labels in (32) retain OPE data through (33); their individual values have not been reduced to the scalar \(\mu=n\dim S_n/12\).

An additional zero-mode insertion also retains a specific Ward term. Put

\[
\mathcal R_m(a,b;c)
=\operatorname{Tr}_{S_m}\bigl(o(c)a_hb_{k-2}\bigr).
\]

Then

\[
\boxed{
\begin{aligned}
\mathcal R_m(a,b;c)-\mathcal R_{m-1}(a,b;c)
={}&\sum_j\binom hj
\operatorname{Tr}_{S_m}\bigl(o(c)o(a_jb)\bigr)\\
&+\operatorname{Tr}_{S_{m-1}}
\bigl([a_h,o(c)]b_{k-2}\bigr).
\end{aligned}}
\tag{37}
\]

The last commutator is again the actual finite OPE sum. For the normalized energy mark \(c=e=\omega/12\), it is \(a_h/12\). The resulting correction is

\[
\frac1{12}\mathcal R_{m-1}(a,b),
\tag{38}
\]

which cannot be removed when moving the marked cut across a raising or lowering return.

## The marked cubic cap and its exact scalar target

There are different actual contractions of three coevaluations. Their normalizations must be distinguished before evaluation. For three copies of \(c_n\), the separate caps give \(D^3\), while the cyclic cap gives \(D\), where \(D=\operatorname{rank}S_n\). With one original energy mark \(e=\omega/12\), their values are respectively \(\mu D^2\) and

\[
\boxed{\mu=\frac{nD}{12}.}
\tag{39}
\]

These identities use the original dual basis in (28); they do not replace that basis in the source.

More generally, let

\[
A_1:S_r\to S_s,\qquad A_2:S_s\to S_t,\qquad A_3:S_t\to S_r
\]

be actual retained mode words. The cyclic cap is explicitly

\[
\sum_{\alpha,\beta,\gamma}
\varphi_{r,\alpha}(A_3u_{t,\gamma})\,
\varphi_{t,\gamma}(A_2u_{s,\beta})\,
\varphi_{s,\beta}(A_1u_{r,\alpha})
=\operatorname{Tr}_{S_r}(A_3A_2A_1).
\tag{40}
\]

Placing \(e\) at the \(r\)-cut multiplies (40) by \(r/12\). Moving it to the \(s\)-cut changes that value by

\[
\boxed{\frac{s-r}{12}\operatorname{Tr}_{S_r}(A_3A_2A_1).}
\tag{41}
\]

This is the literal cyclic-cut Ward contact, also visible in (37)–(38). In particular, a marked functional on mixed-grade cuts is not declared \(C_3\)-invariant without this correction.

The propagator supplies the full factor

\[
q^{r+s+t-3n}.
\tag{42}
\]

If the corresponding global kernel term has coefficient \(q^\nu\), its contribution to the selected constant is retained exactly when

\[
\boxed{r+s+t+\nu=3n.}
\tag{43}
\]

Thus the pure critical term \(r=s=t=n,\nu=0\) has value (39). Mixed first-jet returns can enter through the lower-grade and positive-\(q\) kernel terms allowed by (43). They must be composed and traced before the endpoint cutoff. For a three-step first-jet loop, adjacent grades differ by at most one; if \(\nu=0\), (43) forces all three grades to equal \(n\). The mixed loops therefore require their displayed positive-\(q\) kernel return. This keeps the same lower-grade normalization that is lost by replacing the complete propagator with its critical rank.

For a specified finite collection \(\mathcal W\) of retained collision and node residue cells, the scalar residue target is the concrete finite \(R\)-module

\[
\boxed{
\mathfrak J_{\mathcal W}
=
\sum_{\substack{(r,s,t,\nu;A_1,A_2,A_3)\in\mathcal W\\
r+s+t+\nu=3n}}
R\left[\frac r{12}\,
\operatorname{Tr}_{S_r}(A_3A_2A_1)\right]
\;+\;
\sum_{\mathcal W}R\left[
\frac{s-r}{12}\operatorname{Tr}_{S_r}(A_3A_2A_1)
\right]
\subset K/R.
}
\tag{44}
\]

Here \(\mathcal W\) includes the actual scalar coefficients of the residues; they are incorporated into the mode words or their displayed scalar multiples before the trace is taken. Its words use the constant and first jet maps (30)–(31), the complete OPE products (33), and the additional inserted Ward term (37) when present. The original identity cap contributes (39) when that cell occurs. Formula (44) is therefore computed from finite original mode matrices and the specified complete kernel coefficients, rather than chosen from a rank-one generic line.

For primal state insertions and literal functional-dual caps, all traces in (44) are integral, so

\[
\mathfrak J_{\mathcal W}\subseteq\tfrac1{12}R/R.
\tag{45}
\]

At the ternary prime this is a three-torsion target. The contributions (34) and (37) can involve actual OPE traces beyond the character-determined stress row (36). No assertion that their complete combination is an independent VOA invariant is made: the full global chiral relation may impose further cancellation. What is proved is that the node-jet evaluation retains those specific matrix coefficients until that relation is applied.

If a retained cell contains an additional physical-dual state insertion, its original Gram matrix must also be included. In a basis \(a_\ell\) of the relevant seed grade, a dual insertion has coordinate column \(G^{-1}v\), and its mode matrix is \(\sum_\ell(G^{-1}v)_\ell\rho((a_\ell)_j)\). Substitution in (40) gives the corresponding finite fractional enlargement of (44). No perfect pairing or removal of its original conductor is inferred from (8): (8) is duality of the scalar node module, not of the VOA seed.

## Spectral Tate target and finite scope

With the external \(C_3\) acting only on the three state sheets, the node rows \(\lambda\otimes1\) are equivariant. On an actual invariant cyclic cap, such as the critical cap in (39), they give maps of spectra

\[
\bigl(H(D_\bullet\otimes_R L)\bigr)^{tC_3}
\longrightarrow
\Sigma^j(HL)^{tC_3}.
\tag{46}
\]

The filtered relative carrier (25) adds one further suspension. Composing with an integral unmarked cap lands in \(\Sigma^j(HR)^{tC_3}\), or in its once-shifted counterpart. Composing with the specified marked residue lands instead in

\[
\boxed{
\Sigma^j H(K/R)^{tC_3}
\simeq \Sigma^{j+1}(HR)^{tC_3}.
}
\tag{47}
\]

The equivalence follows from the exact coefficient triangle and the vanishing of \(HK^{tC_3}\). It retains the denominator's connecting shift. It is not legitimate to identify (47) with an unshifted degree-zero Tate scalar merely because its values have exponent three. Mixed-grade marked caps require the actual homotopies dictated by (41) before (46) is asserted for their sum.

These are linear residue maps on an already specified node source, not a linear Tate diagonal. When they are composed with the external chiral Frobenius, the spectral coefficient Frobenius and its full coefficient twist remain in that incoming map. In particular, ordinary mod-three coefficient cubing is not replaced by the identity on \(R/3R\), and no flatness of that Frobenius is used to omit a derived coefficient term.

For the first node Tor, the explicit differential carrier consists of \(D_2\to D_1\to D_0\), the rows (14), and, when the cylinder filtration is included, the next-degree witness in (23). The formulas define maps on the entire periodic source by zero in the other node degrees. This justifies this particular finite observation. It does not establish that every completed selected cycle is supported in these degrees. The higher rows (19), their odd-degree analogues, and the extra finite-jet Bockstein classes in [the node-cone calculation](chiral-collision-cone.md#finite-tate-jet) remain in the complete source.

The actual results are therefore a regular trace that kills the node cone, nonzero shifted jet-residue maps with explicit differentials, a filtration carrier retaining \(q^{-n}\) and \(q^{-3n}\), and the original-mode target (44). Determining the value of the complete selected global chiral cycle still requires its source-compatible map into this carrier and the cut/overlap homotopies. A scalar reformulation of \(\mu\) alone does not supply those maps; the balanced OPE and Gram data displayed above are exactly the further entries that a successful comparison must control.
