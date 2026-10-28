# Complete marked chiral Tate comparison

The marked cubic source now has an explicit comparison between ordinary and cyclic sewing, including its creator primitive and vacuum return. Their difference is an actual integral permutation norm with scalar \((D^3-D)/3\). The regular three-current term still evaluates to the original ternary mark. Any further cancellation must therefore come from the retained collision, Hasse, or node-jet operation rather than from changing the trace contraction.

This eighth-batch note keeps the complete holomorphic state row and the original physical dual. The [entry](../ENTRY.md) was reread in full. These are author derivations awaiting independent review; the universal assertion remains unresolved.

## Original source and selected observation

Let \(R\) be the conformal arithmetic DVR above three, with fraction field \(K\). Put

\[
P=S_n,\qquad D=\operatorname{rank}_R P,\qquad
Q=P^{\otimes3},\qquad \sigma(u_1u_2u_3)=u_3u_1u_2.
\]

The coevaluation uses the literal dual \(Q^\vee\), identified with the original invariant-form dual only through the given pairing. For \(A\in\operatorname{End}_R(Q)\), write

\[
c_Q(A)=\sum_I\varphi_I\otimes Ae_I,\qquad c_Q=c_Q(I).
\tag{1}
\]

The critical energy on \(P\) is \(nI\). The regular primal stress current is \(T+L_0\), and its raising terms are retained until a complete closed trace is taken. The [regular-term evaluation](global-ternary-collision.md) is being sharpened in the ternary branch; it gives ordinary and cyclic critical traces

\[
\frac{n^3D^3}{4},\qquad \frac{n^3D}{4}.
\tag{2}
\]

Both reduce to \(nD/4\bmod3R\). The comparison below tracks the different coevaluations behind these two values.

## Actual cyclic seam

Write \(H=L_0^{(1)}+L_0^{(2)}+L_0^{(3)}\). For a homogeneous mode \(A\) of total energy degree \(d\), the original seam differential is

\[
d_q(A;\varphi;v)
=\varphi\otimes Av-q^d(\varphi\circ A)\otimes v.
\tag{3}
\]

The cyclic trace is not a chain map for (3). Its actual compatible seam is

\[
\boxed{
d_q^\sigma(A;\varphi;v)
=\varphi\otimes Av
-q^d(\varphi\circ\sigma^{-1}A\sigma)\otimes v.
}
\tag{4}
\]

This uses the original automorphism \(\sigma\) on the actual tensor VOA, and changes the opposite current by its literal conjugate. The coefficient map

\[
T_\sigma(\varphi\otimes v)=(\varphi\circ\sigma^{-1})\otimes v
\tag{5}
\]

is an integral chain isomorphism from (4) to (3), with the same map on every retained mode path. Indeed, the second functional in (4), followed by (5), is \(\varphi\circ\sigma^{-1}A\).

The creator primitive in the twisted seam therefore has

\[
\boxed{
d_q^\sigma h_{n,\sigma}
=c_Q-Dq^{3n}c_0^{\otimes3}.
}
\tag{6}
\]

To see this directly, use \(h_{n,\sigma}=\sum_I(e_I)_{-1}\otimes\varphi_I\otimes\mathbf1^{\otimes3}\). The opposite creator evaluates to \(\varphi_I(\sigma^{-1}e_I)\), whose sum is \(\operatorname{Tr}_Q\sigma^{-1}=D\). Under (5), the critical endpoint becomes

\[
T_\sigma(c_Q)=c_Q(\sigma^{-1}).
\tag{7}
\]

Thus (6) has not changed the ordinary critical identity coevaluation into a cyclic trace while keeping the same source. It is a complete comparison with the actual permutation coevaluation.

## Integral norm for the coevaluation change

Let \(C_3\) act on \(\operatorname{End}_R(Q)\) by conjugation with \(\sigma\). A tensor basis of \(Q\) has \(D\) fixed diagonal tensors; its other basis tensors occur in three-element orbits.

On each nonconstant orbit choose a representative \(e_0\), write \(e_j=\sigma^je_0\), and let \(\varepsilon_j\) be its original functional dual. Define

\[
K_{\mathrm{orb}}=e_0\otimes\varepsilon_0-e_{-1}\otimes\varepsilon_0.
\]

Then

\[
N K_{\mathrm{orb}}=I_{\mathrm{orb}}-\sigma^{-1}_{\mathrm{orb}},
\qquad
\operatorname{Tr}K_{\mathrm{orb}}=1.
\]

Summing over the original nonconstant tensor-basis orbits gives an actual integral endomorphism \(K_{\mathrm{perm}}\) with

\[
\boxed{
N K_{\mathrm{perm}}=I_Q-\sigma^{-1},
\qquad
\operatorname{Tr}_Q K_{\mathrm{perm}}=\frac{D^3-D}{3}\in R.
}
\tag{8}
\]

Every dual leg is the original functional dual. A different orbit representative changes the norm primitive by a \((\sigma-1)\)-term; the trace in (8) is unchanged.

Let \(H_Q\) be the original linear creator operation, with

\[
d_qH_Q(c_Q(A))
=c_Q(A)-q^{3n}\operatorname{Tr}(A)c_0^{\otimes3}.
\tag{9}
\]

It is equivariant for the actual sheet permutation. Consequently (8) gives the literal primitive relation

\[
\boxed{
H_Q(c_Q(I))-H_Q(c_Q(\sigma^{-1}))
=N H_Q(c_Q(K_{\mathrm{perm}})).
}
\tag{10}
\]

Its vacuum endpoint is exactly \(q^{3n}(D^3-D)c_0^{\otimes3}\), not zero. The original physical factor \(q^{-3n}\) returns this term to degree zero.

Taking the complete critical stress trace of (8) gives

\[
\operatorname{Tr}_Q\!\left((nI)^{\otimes3}K_{\mathrm{perm}}\right)
=\frac{n^3(D^3-D)}3.
\tag{11}
\]

Hence the divided permutation correction, including the factor \(1/4\) in the regular term, is integral at three. Its image in \(K/R\) is zero. It can retain a nonzero secondary value modulo three, but that value is the prescribed Fermat contact determined by \(n,D\); it introduces no additional VOA OPE data.

## Global collision source retained

Use the actual invariant global composite current

\[
J_3(c)=\eta^{-2}c^{\otimes3},\qquad \eta=d\log x,
\]

and the global collision cell \(\mathcal B\) from [the seventh-batch comparison](global-chiral-cyclotomic-relation.md). Its exact raw relation is

\[
Z_{\mathrm g}+D\mathcal B
=
(\mathcal E_{12,3}-X_1X_2X_3\mid m)_{(1,0)}
-(Q_{\mathrm g}m)_{(0,-1)}
+((g-1)\mathcal B)_{(2,1)}.
\tag{12}
\]

The two marked rows \(\mathcal E_{12,3}\) are full original mode residues. The source \(Q_{\mathrm g}\) includes the integral Hasse correction comparing \(J_3(c)\) with centered-coordinate inverse Cartier.

The point-permutation bar remains separate from the external sheet action. If \(\rho\) rotates point labels, \(g\) rotates sheets, and \(\sigma_{\mathrm{col}}=\rho^{-1}g\), the selected comparison uses

\[
b_{\mathrm{pt}}\left([\rho^{-1};g\mathcal T]+[\rho^{-2};g^2\mathcal T]\right)
=N_{\sigma_{\mathrm{col}}}\mathcal T-N_g\mathcal T.
\tag{13}
\]

Its order-three coherence is the actual two-chain
\([\rho|\rho;m]+[\rho|\rho^2;m]\), whose boundary is
\([\rho;(1+\rho+\rho^2)m]\).
Every chiral residue face of these permutation cells is retained. There is no averaging by three.

The oriented tree relation has the final regular row \(\mathcal W/4\). Equations (6)–(11) now supply the actual seam correction needed when comparing its ordinary and cyclic observations. They do not erase \(\mathcal W/4\), whose ternary residue remains \(nD/4\).


## A new evaluated vanishing relation for the regular face

For a homogeneous seed state \(a\) of weight \(h\), retain the complete multiplicative current

\[
J_F(a)=\operatorname{Res}_{z=0}
F(1+z)(1+z)^{h-1}Y(a,z)\,dz,
\qquad D_x=x\partial_x.
\tag{14}
\]

The original translation and energy commutators imply the exact operator identity

\[
\boxed{[T+L_0,J_F(a)]=-J_{D_xF}(a).}
\tag{15}
\]

Indeed,
\([T+L_0,Y(a,z)]=(1+z)\partial_zY(a,z)+hY(a,z)\).
Integral residue integration by parts gives (15); it uses no divided coordinate logarithm. In particular,

\[
\boxed{[T+L_0,J_1(a)]=0}
\tag{16}
\]

for every seed state, before any trace. Equivalently,
\(J_1(a)=\sum_{j\ge0}\binom{h-1}{j}a_j\), and the coefficient of every mode in its commutator cancels by the adjacent-binomial identity.

Thus every completed regular-current stress-commutator row in the selected collision comparison evaluates to zero, on the original coefficient module and its physical dual. This is an actual new vanishing relation, stronger than discarding raising operators inside an unfinished product.

The polar rows remain explicit. For the holomorphic \(X\)-kernel, (15) is

\[
[T+L_0,J_X(a)]=-J_{D_xX}(a).
\tag{17}
\]

The right side is an actual polar global current. The regular cancellation (16) does not delete it.

## Finite first-jet differential carrier

The polar remainder has a finite actual return observation. Let

\[
z_r(a)=\operatorname{Tr}_{S_r}o(a),\qquad
R_r(a)=\operatorname{Tr}_{S_r}(a_hT),\qquad R_{-1}(a)=0.
\]

Cyclicity between adjacent finite grades and \([a_h,T]=h\,a_{h-1}\) give

\[
\boxed{R_r(a)-R_{r-1}(a)-h\,z_r(a)=0.}
\tag{18}
\]

All operators are multiplied before the trace. Therefore

\[
R_r(a)=h\sum_{j=0}^r z_j(a).
\tag{19}
\]

For the primal stress state this specializes to

\[
\boxed{
R_r(\omega)=\operatorname{Tr}_{S_r}(L_1L_{-1})
=2\sum_{j=0}^r j\,\dim S_j.
}
\tag{20}
\]

This stress first-jet row is determined by the complete lower-grade character. It is not a replacement of the original critical coefficient by a single rank.

For a retained scalar coefficient \(F\), put
\(f_h=[z^h]F(1+z)(1+z)^{h-1}\).
Taking the complete grade-\(r\) trace in (15) gives the exact polar observation

\[
\boxed{
\operatorname{Tr}_{S_r}J_{D_xF}(a)
=f_h\bigl(R_r(a)-R_{r-1}(a)\bigr).
}
\tag{21}
\]

This formula includes the adjacent-grade return of the raising translation. It does not replace \(T+L_0\) by \(L_0\) inside the mode operation.

With two actual state inputs, let \(a\in S_h\), \(b\in S_k\), and set

\[
R_r(a,b)=\operatorname{Tr}_{S_r}(a_h b_{k-2}),
\qquad R_{-1}(a,b)=0.
\]

The complete mode commutator gives the stronger evaluated relation

\[
\boxed{
R_r(a,b)-R_{r-1}(a,b)
-\sum_{j\ge0}\binom hj\,z_r(a_jb)=0.
}
\tag{22}
\]

The sum is finite. Its mode index is precisely the zero-mode index of \(a_jb\), because
\(h+k-2-j=\operatorname{wt}(a_jb)-1\).
The second return trace is transported to \(S_{r-1}\) by the actual maps
\(a_h:S_r\to S_{r-1}\) and \(b_{k-2}:S_{r-1}\to S_r\).
No perfect physical pairing is needed.

Equations (18) and (22) give a concrete finite differential carrier for the first-node-jet observation. For every state and return appearing in the selected face list, introduce degree-zero symbols
\(\mathsf z_r(a)\) and \(\mathsf R_r(a,b)\).
The degree-one generator \(\mathsf b_r(a,b)\) has boundary

\[
d\mathsf b_r(a,b)=
\mathsf R_r(a,b)-\mathsf R_{r-1}(a,b)
-\sum_j\binom hj\,\mathsf z_r(a_jb).
\tag{23}
\]

Map these symbols to their actual mode traces. Equation (22) proves that this is a chain map to \(R\), whose value on every displayed boundary is zero. The finite list is closed under the actual singular products in (23), all Hasse derivatives required by the selected kernel poles, and the finite original intermediate grades. It retains the original state labels; the literal row \(\alpha\omega=\sum_i u_i\circ v_i\) is included as a state relation before this observation is applied.

The carrier can therefore contain information beyond \(nD\): its non-stress rows include the actual OPE states \(a_jb\) and their lower-grade one-point traces. Equations (18)–(23) do not assert that the marked residual has a nonzero component there. They show precisely which additional data could enter a cancellation, and which regular or pure-stress rows have already been evaluated.

## The wild first-jet target keeps another component

The Tate coefficient normalization cannot be transferred unchanged to the good order-three chart. On a general model

\[
Y^2=X^3+A X^2+B X+C,
\]

the same balanced tree has

\[
N[-4(H_{12}H_{23}+X_1)]=4A.
\tag{24}
\]

The Tate model used in the preceding construction has the normalization \(4A=b_2=1\). On the good chart supplied by the geometric branch, \(A=\beta\), so the norm is \(4\beta\). Dividing that coefficient by \(4\beta\) would change the integral source.

The [actual geometric construction](wild-fay-projector-current.md) instead supplies a different norm-one polar selector. Its principal-part connecting target is

\[
\boxed{
\mathcal P_{\mathrm{wild}}
=R[[s]]/(\beta,s)^2
\simeq R/3R\ \oplus\ s\,(R/\beta R)
}
\tag{25}
\]

as an \(R\)-module in the stated ramified normalization. The constant component includes its \(\beta\)-layer; the \(s\)-component is additional.

The known stress comparison reaches the constant marked class. A map from the first-jet return carrier (23) to the \(s\)-component would have to be the actual orbit pullback and residue of the full state-valued collision faces. Such a map is not established by matching the scalar trace-one identities. This is the concrete possible additional target for the non-Virasoro OPE data in (22), rather than a second name for \(nD\bmod3\).


## Actual node observation with the cylinder factor retained

The [marked node calculation](marked-node-tate-evaluation.md) constructs maps on the whole periodic resolution of the nonflat node comparison. Ordinary multiplication followed by the Cartier trace or scalar residue factors through the ordinary tensor product, and its restriction to the positive derived node fiber is exactly zero. This is a proved evaluated vanishing, including after spectral Tate.

The first nonzero possible observations use explicit jet residues. If \(w=(w_1,w_2)\) belongs to the degree-one resolution term, the four rows are

\[
\lambda_{1,0}(w)=[y]w_2,\quad
\lambda_{1,1}(w)=[y^2]w_2,\quad
\lambda_{2,0}(w)=[x]w_1,\quad
\lambda_{2,1}(w)=[x^2]w_1.
\tag{26}
\]

They annihilate the next matrix \(\Psi_i\) exactly and extend by zero to chain maps \(D_\bullet\to R[1]\) on the entire periodic node complex. Their state outputs are the original branch modes \(a_{h-1}\), \(a_{h-2}\), and the complete opposite adjoint
\[
(-1)^h\sum_{j\ge0}(L_1^{[j]}a)_{h-j}.
\]
Consequently their balanced scalar caps are precisely the actual returns in (22), with every nonquasiprimary adjoint term retained.

The cylinder factor cannot be applied after taking a node-supported residue. Put \(F^{3n}D=q^{3n}D\). The actual shifted row is

\[
\lambda^{\langle3n\rangle}(q^{3n}w)=\lambda(w).
\tag{27}
\]

For a retained node cycle \(z\), the explicit matrix resolution gives \(dh(z)=qz\). In
\(\operatorname{Cone}(F^{3n}D\hookrightarrow D)\), the genuine cycle

\[
(-q^{3n-1}h(z),q^{3n}z)
\tag{28}
\]

maps to \(\lambda(z)\). Tensoring with the original state and dual labels gives a target in their degree-two shift. In the marked Tate totalization it therefore enters the same internal-degree-two row as the endpoint correction \(\mathcal E_3+d\mathcal A\). No \(q\)-localization or truncation of higher Tor has been used.

Thus the ordinary node residue contributes zero, while the specified first-jet maps are actual possible observations of the node correction. The task is to determine their coefficients in the complete selected global source; the existence of the four maps (26) does not claim that every such coefficient occurs.

## Completed evaluation of the point-cut coherence

The marked cut can be evaluated exactly on every retained closed mode path. Let

\[
A_1:S_r\to S_s,\qquad
A_2:S_s\to S_t,\qquad
A_3:S_t\to S_r,
\qquad
\mathcal T_A=\operatorname{Tr}_{S_r}(A_3A_2A_1).
\]

Rectangular trace cyclicity identifies the three unmarked cyclic caps. With the original mark \(e=\omega/12\), their values are

\[
\ell_r=\frac r{12}\mathcal T_A,\qquad
\ell_s=\frac s{12}\mathcal T_A,\qquad
\ell_t=\frac t{12}\mathcal T_A.
\]

The evaluation of the point-permutation one-chain is the actual Ward difference

\[
\boxed{
\ell_s-\ell_r=\frac{s-r}{12}\mathcal T_A.
}
\tag{29}
\]

The next permutation coherence evaluates to zero exactly:

\[
\boxed{
(\ell_s-\ell_r)+(\ell_t-\ell_s)+(\ell_r-\ell_t)=0.
}
\tag{30}
\]

This evaluates the selected point-bar relation without declaring the three cuts equal and without dividing by three. The first-jet marked recurrence also retains this correction: inserting \(e\) in (22) adds the actual term \(R_{r-1}(a,b)/12\) when the cut moves through the lowering mode.

The full kernel and propagator impose an additional exact energy relation. If the kernel contribution is \(q^\nu\), the selected constant coefficient has

\[
r+s+t+\nu=3n.
\tag{31}
\]

Therefore the completed cylinder-and-kernel observation has

\[
\boxed{
\ell_r+\ell_s+\ell_t
+\frac{\nu-3n}{12}\mathcal T_A=0.
}
\tag{32}
\]

The \(\nu\)-term is the actual logarithmic \(q\)-derivative of the retained kernel monomial; the \(-3n\)-term is the original vacuum shift. At the pure critical cut, (32) is \(3\mu-nD/4=0\), with \(\mu=nD/12\). Thus the completed norm observation vanishes while the individual marked class can remain nonzero. Removing the vacuum or kernel term would change this relation.

## The finite evaluated obstruction target

For the complete finite list \(\mathcal F\) of collision, Hasse, permutation, and node-jet paths actually used in the selected cubic source, the scalar residue target is

\[
\boxed{
\mathfrak J_{\mathcal F}
=
\sum_{\substack{(r,s,t,\nu;A_1,A_2,A_3)\in\mathcal F\\
r+s+t+\nu=3n}}
R\left[\frac r{12}\mathcal T_A\right]
+
\sum_{\mathcal F}R\left[
\frac{s-r}{12}\mathcal T_A\right]
\subset K/R.
}
\tag{33}
\]

Every kernel coefficient is included in its corresponding path before taking the trace. The source list contains the exact output states \(a_jb\) of (22), all required opposite adjoints, and the actual Ward insertion in (29). Additional physical-dual insertions retain their original inverse-Gram matrices in these paths.

For primal inserted states and literal dual caps, every \(\mathcal T_A\) is integral. Then

\[
\mathfrak J_{\mathcal F}\subseteq \tfrac1{12}R/R\simeq R/3R
\tag{34}
\]

at the ternary prime. The pure critical cyclic cap is precisely \([\mu]\). Thus the scalar target does not automatically acquire another independent summand merely because the node resolution is large. The additional information consists of the actual OPE values of the other path generators of the same finite target, subject to the differential relations (22), (29), and (32).

A concrete finite differential presentation retains these distinctions. Its degree-zero generators are the actual path caps \(\ell_{r,A}\), unmarked \(\mathcal T_A\), and first-jet return labels. Its relation rows are:

* The complete OPE return differential (23).
* The point-cut differences (29) and the closed three-cut row (30).
* The kernel-and-cylinder energy row (32).
* The original state equality \(\alpha\omega=\sum_i u_i\circ v_i\), together with the actual collision and Hasse rows producing the selected paths.
* The node matrix differential rows from (26), while the shifted relative cycles (28) remain generators with their prescribed jet values.

The matrices in this presentation come from actual modes, kernel coefficients, divided adjoints, and the original Gram data. Evaluation kills the displayed differential and Ward relation rows exactly; the node-jet cycles themselves need not evaluate to zero. The complete selected residual is a specified linear combination of its remaining path generators. Determining that combination requires the full global comparison; arbitrary first-jet values are not substituted for its coefficients.

This separates two facts. The regular term and permutation correction reduce to the known scalar and its integral Fermat contact. The polar and marked jet generators can retain additional OPE data, even though their final scalar values lie in the same bounded module (34). The geometric \(s\,R/\beta R\) component in (25) is a separate possible destination; an actual state-valued orbit-and-residue map is still required before identifying it with any of these generators.

## Present result

The regular-current stress rows, the completed point-cut coherence, and the ordinary positive-Tor node residue now have actual vanishing evaluations. The cyclic seam normalization is repaired by (4)–(10), with the original identity coevaluation distinguished from the permutation coevaluation. The first nontrivial node observations and their cylinder shifts are explicitly represented on the full periodic resolution.

The complete marked cubic residue has not been proved zero. Its regular row is still \(nD/4\bmod3R\), and its remaining polar/Hasse/node terms live in the concrete finite path target (33), with the full state relation and every cut correction retained. Establishing that their actual global combination cancels this row remains the required advance. No universal divisibility conclusion follows from the evaluated subrelations alone.
