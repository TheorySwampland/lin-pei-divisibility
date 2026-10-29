# The marked conductor Bockstein on the original trace

There is a trace-only certificate for the fixed nonunit conductor \(\gamma\), weaker than divisibility of the complete current chain. It uses the original coefficient triangle, adjoins only independently certified trace-null rows, and sends a residual current cycle to
\[
\boxed{(\gamma R:3)/\gamma R.}
\]
The target Bockstein then recovers the unscaled original numerator. Neither \(\gamma\) nor a source coefficient is canceled in \(L_e/S\).

The accepted input is the complete actual relation
\[
dH=\gamma J-L,
\tag{1}
\]
where \(J=J_{\rm RET}\), and \(L\) contains all four marked mode returns or, in the original current realization, the complete combination \(\mathcal C_\gamma-\mathcal P_\gamma-\mathcal X_\gamma\). Every original branch, period, coordinate and vacuum row stays in \(L\). In particular the right-star third-kind current \(\theta_0=\eta/z=-dx/(2x)\), when used, has its actual creation return at \(P_0\); that row is included in \(L\), not removed as a vacuum-mark contribution.

This fifteenth-batch construction is an author derivation awaiting independent review. The [original-current coefficient Tor](current-image-tor.md), the [intrinsic marked chain](holomorphic-marked-return.md), and the [complete four-row witness](marked-return-holomorphic-witness.md) are accepted inputs and are not re-audited here.

## The original coefficient and trace triangle

Work over the original DVR \(R\) above three, retaining ramification. Let \(M\) be the actual primal marked insertion module and \(L_{\rm ins}\) the original one-selected-leg module, for example
\[
M=\mathcal B\otimes S,\qquad
L_{\rm ins}=\mathcal B\otimes L_e,\qquad
E=L_{\rm ins}/M,\qquad 3E=0.
\tag{2}
\]
The permutation-stable sum of single selected legs is equally allowed; an unrestricted tensor product of fractional legs is not substituted.

Use the original outgoing-current envelope \(U\) and a free right \(U\)-resolution \(P_\bullet\to R\). Set
\[
C_M=P_\bullet\otimes_UM,\qquad
C_L=P_\bullet\otimes_UL_{\rm ins},\qquad
C_E=P_\bullet\otimes_UE.
\tag{3}
\]
The original coefficient sequence is termwise exact. The first two complexes are termwise \(R\)-flat, without any flatness assumption on \(U\).

Retain the actual original trace maps
\[
\epsilon_M:C_M\longrightarrow R[0],\qquad
\epsilon_L:C_L\longrightarrow F[0],
\qquad F=\tfrac13R,
\tag{4}
\]
with \(\epsilon_L i=\epsilon_M\). These include the original physical evaluation, marks, scalar frame and coefficient selection appropriate to the fixed return. They annihilate full current boundaries. No new scalar functional is chosen to fit (1).

Use the original flat cone
\[
D=\operatorname{Cone}(C_M\xrightarrow{i}C_L),\qquad
D_q=(C_L)_q\oplus(C_M)_{q-1},
\]
\[
d_D(\ell,m)=(d\ell+i(m),-dm).
\tag{5}
\]
It models the actual relative current complex. The original trace has the strict two-term target
\[
\mathsf T=[\,R\xrightarrow{\rm incl}F\,],
\qquad R\text{ in homological degree }1.
\tag{6}
\]
The map \(\Phi:D\to\mathsf T\) is
\[
\Phi_0(\ell)=\epsilon_L(\ell),\qquad
\Phi_1(\ell,m)=\epsilon_M(m),\qquad
\Phi_q=0\quad(q\geq2).
\tag{7}
\]
Its zeroth homology is precisely the original relative trace
\[
H_0(D)\longrightarrow F/R.
\]
The final observation is the fixed numerator map
\[
\operatorname{num}_3:F/R\longrightarrow R/3R,
\qquad[a/3]\longmapsto a\bmod3R.
\tag{8}
\]

## Allow only certified trace-null rows

Choose a free \(R\)-module \(Z\) on named actual zero-cycles \(z_\lambda\in(C_L)_0\), together with their independently established identities
\[
\epsilon_L(z_\lambda)=0
\quad\text{in the original absolute target }F.
\tag{9}
\]
Write \(\rho:Z[0]\to C_L\) for their actual source map. The generators may encode known full current, cyclic or symmetry trace identities. They may not be declared trace-null merely because that would prove the desired marked numerator.

Form the trace-only quotient cone
\[
D_Z=\operatorname{Cone}(C_M\oplus Z[0]\longrightarrow C_L),
\qquad(m,z)\longmapsto i(m)+\rho(z).
\tag{10}
\]
Its low degrees are
\[
(D_Z)_0=(C_L)_0,\qquad
(D_Z)_1=(C_L)_1\oplus(C_M)_0\oplus Z,
\]
\[
d_{D_Z}(h,p,z)=dh+i(p)+\rho(z).
\tag{11}
\]
Above degree one it retains the original \(C_M,C_L\) complexes and their syzygies. The free labels \(Z\) retain their own possible source relations as cone homology; they are not assumed independent after insertion.

There is a natural map from the original relative cone \(D\) to \(D_Z\). Adding \(Z\) is a trace-only operation justified by (9). It is not a statement that \(z_\lambda\) is a boundary in the original current source.

The original trace extends to
\[
\Phi_Z:D_Z\longrightarrow\mathsf T,
\qquad
(\Phi_Z)_1(h,p,z)=\epsilon_M(p),
\tag{12}
\]
with the same degree-zero map and zero higher components. Equation (9) proves the chain-map identity. All terms of \(D_Z\) are \(R\)-flat; the scalar Koszul reduction by \(\gamma\) can therefore be computed by the literal quotient \(D_Z/\gamma D_Z\).

## The residual cycle furnished by a complete correction

A first piece of certificate data is an actual decomposition of the complete correction \(L\):
\[
\boxed{
L=i(p)+dB+\rho(z),
\qquad
p\in(C_M)_0,\quad
B\in(C_L)_1,\quad z\in Z.
}
\tag{13}
\]
It allows a primal trace row and certified trace-null cycles. It neither requires \(p\) to be a multiple of \(\gamma\) as a state nor requires \(\rho(z)\) to be a current boundary.

Combining (1) and (13) gives the named cone chain
\[
K=(H+B,p,z)\in(D_Z)_1
\]
with the exact differential
\[
\boxed{d_{D_Z}K=\gamma J.}
\tag{14}
\]
Thus
\[
\bar K=K\bmod\gamma D_Z
\]
is an actual residual cycle, and the coefficient Bockstein satisfies
\[
\boxed{
\beta_\gamma[\bar K]=[J]
\quad\text{in }H_0(D_Z)[\gamma].
}
\tag{15}
\]
This identity is formed on the original torsion-free lifts. There is no division by \(\gamma\) inside the three-torsion insertion quotient.

Changing the decomposition (13), while keeping \(L\) fixed, changes \(K\) by an integral cycle in \(D_Z\). Changing a current lift by an actual degree-two syzygy changes the corresponding residual class by a boundary. These are the first two permitted identifications of the residual cycle.

## The exact trace Bockstein target

Reduce the actual trace map (12) modulo \(\gamma\):
\[
D_Z/\gamma D_Z\longrightarrow
\mathsf T/\gamma\mathsf T
=
[\,R/\gamma R\longrightarrow F/\gamma F\,].
\tag{16}
\]
Its degree-one homology is
\[
\boxed{
H_1(\mathsf T/\gamma\mathsf T)
=
\frac{R\cap\gamma F}{\gamma R}
=
\frac{(\gamma R:3)}{\gamma R},
}
\tag{17}
\]
where
\[
(\gamma R:3)=\{a\in R:3a\in\gamma R\}.
\]
This gives the new exact map on actual residual current cycles
\[
\boxed{
\Omega_\gamma:
H_1(D_Z/\gamma D_Z)
\longrightarrow(\gamma R:3)/\gamma R.
}
\tag{18}
\]
For an arbitrary residual cycle represented by \((h,p,z)\), its explicit value is
\[
\boxed{
\Omega_\gamma[(h,p,z)\bmod\gamma]
=\epsilon_M(p)\bmod\gamma R.
}
\tag{19}
\]
The cycle condition implies that this value lies in the colon ideal of (17). Equation (19) uses the actual primal component of the retained cone chain; it is not defined by assigning the desired scalar to \(J\).

The map kills actual residual boundaries. In degree two, their primal component is \(-dm\), whose original primal trace is zero. It also kills reductions of integral degree-one cycles: for such a cycle, (12) is a degree-one cycle in \(\mathsf T\), and the inclusion \(R\hookrightarrow F\) makes that cycle zero.

The target Bockstein is an isomorphism
\[
\beta_\gamma^{\mathsf T}:
H_1(\mathsf T/\gamma\mathsf T)
\xrightarrow{\sim}(F/R)[\gamma],
\tag{20}
\]
since \(H_1(\mathsf T)=0\). Its numerator form is completely explicit. If \(a\in(\gamma R:3)\), write
\[
3a=\gamma b\quad(b\in R).
\]
Then
\[
\boxed{
\operatorname{num}_3\beta_\gamma^{\mathsf T}
(a\bmod\gamma R)
=b\bmod3R.
}
\tag{21}
\]
The division in (21) is the division of a known divisible integral element defining a Bockstein. It is not cancellation of a nonunit acting on \(E\) or \(F/R\).

Naturality gives the commutative square
\[
\begin{array}{ccc}
H_1(D_Z/\gamma D_Z)&\xrightarrow{\Omega_\gamma}
&H_1(\mathsf T/\gamma\mathsf T)\\
\big\downarrow\beta_\gamma&&\big\downarrow\beta_\gamma^{\mathsf T}\\
H_0(D_Z)[\gamma]&\xrightarrow{H_0(\Phi_Z)}
&(F/R)[\gamma].
\end{array}
\tag{22}
\]
For the actual cycle (14), it yields
\[
\boxed{
\operatorname{num}_3\,\epsilon_{\rm rel}([J])
=
\operatorname{num}_3\beta_\gamma^{\mathsf T}
\Omega_\gamma[\bar K].
}
\tag{23}
\]
The class on the left is the original relative observation, because the added rows were certified by (9).

For a ramified DVR, (17) is retained literally. If \(t=v_\pi(\gamma)\) and \(e=v_\pi(3)\), its length is \(\min(t,e)\). In particular, when \(\gamma\in3R\), the target Bockstein can still recover every class of \(R/3R\). The vanishing of multiplication by \(\gamma\) on that relative target does not erase the residual cycle (14).

## A sufficient trace-only saturation certificate

Let \(\mathcal N_\gamma\) be any subgroup of
\(H_1(D_Z/\gamma D_Z)\) generated by named residual cycles with independently supplied nullhomologies under the actual map (16). Equivalently, their value under (19) is proved to lie in \(\gamma R\) from their retained primal trace rows. No assertion about their being boundaries in the original current source is required.

A sufficient certificate is
\[
\boxed{
[\bar K]\in
\operatorname{im}\!\left(
H_1(D_Z)\longrightarrow H_1(D_Z/\gamma D_Z)\right)
+\mathcal N_\gamma.
}
\tag{24}
\]
Then (18) vanishes on \([\bar K]\), and (23) gives zero original normalized relative trace of \(J\).

At the level of named chains, one may exhibit
\[
\bar K=d\bar Q+\bar c+\bar n,
\tag{25}
\]
where \(c\) is an actual integral cycle and \(\bar n\) is a certified \(\Omega_\gamma\)-null residual cycle. This uses the full current differential for \(\bar Q\), including every original relation and higher syzygy.

Condition (24) is weaker than \(K\in\gamma(D_Z)_1\). It allows nonzero residual homology and nondivisible state coefficients, provided their remaining trace Bockstein is independently null. It is also weaker than making \([J]\) vanish in the original relative current homology. The added \(Z\)-rows and the allowed \(\mathcal N_\gamma\) encode only specified trace-null information.

For the simplest bounded implementation, (13) followed by an actual scalar-line homotopy
\[
\epsilon_M(p)\equiv0\pmod{\gamma R}
\tag{26}
\]
already supplies (24) with \(\bar n=\bar K\). The useful content is the source decomposition (13) and the independently established primal trace divisibility, not declaring the final marked trace zero. More elaborate certificates can establish (24) using current syzygies and known trace-null residual cycles without divisibility of the complete chain.

## The retained original source

The construction uses the original current envelope throughout. The full coefficient cone \(D\), its map to \(D_Z\), and the original trace target (6) stay in the diagram. Higher current homology and coefficient Tor are not replaced by an ordinary reduced-current algebra, a matrix image, or a flat residual module.

The existing original coefficient bridge at three remains compatible with (22): its source class is first mapped through the original relative cone and only then through the explicitly declared trace-only quotient. A vanishing established after adding \(Z\) is claimed as a trace statement, not as disappearance of that original coefficient-Tor edge.

If a subsequent own-current or vacuum-propagation comparison is used to prove (13) or (25), its actual comparison cone and higher Tor must accompany the proposed chains. The map (18) annihilates genuine boundaries because it is induced by the original chain map; it does not certify a proposed boundary after those corrections have been omitted.

The complete third-kind creation at \(P_0\), the original four reversed rows, the differentiated period, all cross-actions, and the node-label contact belong to \(L\) in (13). The new certificate supplies no reason to exclude any of them.

## The bounded result

The new object is the map (18), computed by the primal component of an actual residual conductor cycle and linked by (22) to the original numerator map. Equations (13), (14) and (24) are a concrete trace-only saturation certificate for the fixed \(\gamma\), with source replacements and their trace-null status explicitly recorded.

No decomposition (13) or saturation (24) for the complete VOA return is asserted here. The construction identifies the exact target and the finite chain data that a new holomorphic relation must provide. It does not cancel \(\gamma\) or replace the original marked return by a scalar model.
