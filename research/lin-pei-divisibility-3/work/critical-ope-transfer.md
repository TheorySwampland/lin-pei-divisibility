# Critical OPE transfer through relative translation

The original relative-translation complex has a genuine contraction, and the full midpoint OPE is a chain map to the formal de Rham complex in the separation coordinate. Its ordinary homological image is the residue. The selected critical coefficient is a higher pole and is not invariant under relative-translation boundaries. A universal stress channel detects that failure by a nonzero scalar on the entire quasiprimary multiplicity space.

The canonical harmonic projection nevertheless defines an actual corrected coefficient map and agrees with the critical product on the quasiprimary tensor square. The correction, the stress channel, their selected traces, and their original Gram factors are developed below. No integral perfectness, alternating derived duality, or corrected Jacobi identity is asserted. These are author derivations awaiting independent review.

## The actual source and full OPE

Let \(n\ge3\) be odd, let \(V\) be the target VOA with central charge \(24n\), and retain its normalized invariant form \(B_V\). Write

\[
T=L_{-1},\qquad Q_n=\ker L_1\cap V_n,\qquad
W=V\otimes V,
\qquad \mathsf D=T\otimes I-I\otimes T.
\]

Let \(\pi_n:V_n\to Q_n\) and \(\Pi_N:W_N\to K_N=\ker(L_1\otimes I-I\otimes L_1)\) be the original orthogonal projections from [the critical OPE construction](critical-exterior-parity.md#a-full-critical-ope-three-form) and [the relative-translation calculation](relative-translation-parity.md#exact-homology-and-the-symmetric-projection). The source differential is the actual map

\[
\mathcal C_N:
W_{N-1}\otimes\varepsilon\xrightarrow{\mathsf D}W_N.
\tag{1}
\]

Use the complete midpoint OPE

\[
\mathcal M_z(a\otimes b)=e^{-zT/2}Y(a,z)b.
\tag{2}
\]

Translation covariance gives the exact identity

\[
\boxed{\mathcal M_z\mathsf D=2\partial_z\mathcal M_z.}
\tag{3}
\]

Indeed \(Y(Ta,z)=\partial_zY(a,z)\) and \([T,Y(a,z)]=\partial_zY(a,z)\), so the uncentered relative insertion is \(2\partial_zY(a,z)b-TY(a,z)b\). Multiplication by \(e^{-zT/2}\) gives (3). All descendant terms of the exponential remain present. The underlying translation and skew-symmetry identities are recorded in [van Ekeren–Heluani, version 2, equations (2.4)–(2.5)](https://arxiv.org/html/1804.00017v2#S2).

On \(W_N\), define the finite coefficient map

\[
\begin{aligned}
\mathcal M_{N,m}(a\otimes b)
&=[z^{m-N}]\mathcal M_z(a\otimes b)\\
&=\sum_{j\ge0}\frac{(-1/2)^j}{j!}
T^j a_{N-m+j-1}b\in V_m.
\end{aligned}
\tag{4}
\]

The sum is finite because the state before \(T^j\) has weight \(m-j\). For \(m=n\), put \(\nu_{N,n}=\pi_n\mathcal M_{N,n}\). Since \(\pi_nT=0\), this is exactly

\[
\nu_{N,n}(a\otimes b)=\pi_n(a_{N-n-1}b).
\tag{5}
\]

Coefficient extraction in (3) gives

\[
\boxed{
\nu_{N,n}\mathsf D=2(n-N+1)\nu_{N-1,n}.
}
\tag{6}
\]

In particular, \(\nu_{2n,n}\) agrees with the critical product \(\mu\) on \(Q_n\otimes Q_n\), but its boundary value is \(-2(n-1)\nu_{2n-1,n}\). The following sections retain that value while constructing the actual contraction and its corrected coefficient map.

## The actual contraction and coefficient correction

Write \(\mathsf F=L_1\otimes I-I\otimes L_1\). For \(N\ge2\), the literal finite homotopy is

\[
\boxed{
h_N=
\sum_{j=1}^{N-1}
\frac{(-1)^{j+1}(2N-j-2)!}{j!(2N-2)!}
\mathsf D^{j-1}\mathsf F^j:
W_N\longrightarrow W_{N-1}.
}
\tag{7}
\]

It satisfies

\[
\mathsf Dh_N=I-\Pi_N,\qquad
h_N\mathsf D=I_{W_{N-1}},\qquad
h_N\Pi_N=0.
\tag{8}
\]

The first identity follows term by term from the explicit projection. The second uses injectivity of \(\mathsf D\) on positive grades, and the third uses \(\mathsf F\Pi_N=0\). Thus (7) is a genuine deformation retraction of (1) onto \(K_N[0]\), with its actual rational denominators and original adjoint \(\mathsf D^\dagger=\mathsf F\).

Applying the full OPE to (8) gives

\[
\boxed{
\mathcal M_z\Pi_N
=\mathcal M_z-2\partial_z(\mathcal M_z h_N).
}
\tag{9}
\]

In the selected degree this reads

\[
\boxed{
\nu_{2n,n}\Pi_{2n}
=\nu_{2n,n}+2(n-1)\nu_{2n-1,n}h_{2n}.
}
\tag{10}
\]

Equation (10) is an actual corrected binary coefficient map, not a declaration that the uncorrected map kills boundaries. It annihilates \(\mathsf DW_{2n-1}\). On \(Q_n\otimes Q_n\), \(h_{2n}=0\) and \(\Pi_{2n}=I\), so the corrected operation is exactly \(\mu\). On every other middle or off-critical component the displayed correction remains.

Full skew symmetry gives

\[
\mathcal M_z\sigma=\mathcal M_{-z},
\qquad
\mathcal M_{N,m}\sigma=(-1)^{N-m}\mathcal M_{N,m}.
\tag{11}
\]

Consequently the critical map for odd \(n\) acts on ordinary negative-flip tensors, and the preceding source coefficient acts on positive-flip tensors. This is the ordinary swap complex; the magnetic off-critical phase distinction remains as stated in [the previous comparison](relative-translation-parity.md#scope-of-the-magnetic-comparison).

## What the full chain map retains

For a precise target of (3), use the completed fixed-total-weight complex

\[
\mathcal E_N:
\prod_{m\ge0}V_m z^{m-N+1}
\xrightarrow{\ 2\partial_z\ }
\prod_{m\ge0}V_m z^{m-N},
\tag{12}
\]

in degrees \(-1,0\). The OPE supplies its degree \(-1\) component from \(W_{N-1}\) and its degree-zero component from \(W_N\). Its degree-zero homology is \(V_{N-1}z^{-1}\), obtained by residue; its degree \(-1\) homology is the constant copy of \(V_{N-1}\). This follows directly from differentiating each monomial. Equation (9), together with \(h_N\mathsf D=I\), is the explicit chain homotopy between that OPE map and its harmonic-source restriction.

The selected weight-\(n\) part of (12), at \(N=2n\), is

\[
V_n z^{1-n}\xrightarrow{\ -2(n-1)\ }V_n z^{-n}.
\tag{13}
\]

It is acyclic over \(\mathbb C\). Its contraction divides by \(2(n-1)\), so that acyclicity does not identify the critical coefficient with an integral zero at the prime two. In particular, residue is the actual homological evaluation of this local target. Taking a higher-pole coefficient is an additional operation with the boundary contact (6).

## A residue lift of the critical product

There is a useful positive construction beyond the raw higher-pole evaluation. Define the genuine residue map

\[
\begin{aligned}
\mathcal R_N(w)
&=\operatorname{Res}_z\mathcal M_z(w),\\
\mathcal R_N(a\otimes b)
&=\sum_{j\ge0}\frac{(-1/2)^j}{j!}T^j a_jb
\in V_{N-1}.
\end{aligned}
\tag{14}
\]

The finite sum includes every descendant contact. Equation (3) gives \(\mathcal R_N\mathsf D=0\), so it is a map from the actual relative homology, and \(\mathcal R_N\Pi_N=\mathcal R_N\).

Write \(n=2k+1\). On the critical quasiprimary square one has the exact identity

\[
\boxed{
\pi_nL_1^{n-1}\mathcal R_{2n}(a\otimes b)
=\lambda_n\mu(a,b),
\qquad
\lambda_n=\frac{(3k)!}{4^k k!},
\qquad a,b\in Q_n.
}
\tag{15}
\]

Here is a direct descendant calculation. For a quasiprimary output \(c\) of weight \(m>0\) in the OPE of \(a,b\in Q_n\), the coefficient of its ordinary descendant \(T^jc\) is

\[
\frac{(m)_j}{j!(2m)_j}.
\tag{16}
\]

Indeed \([L_1,a_{\ell}]=(2n-\ell-2)a_{\ell+1}\), while \(L_1T^jc=j(2m+j-1)T^{j-1}c\). These give the recursion for (16), with the quasiprimary coefficient fixed to one. Centering by \(e^{-zT/2}\) changes this descendant series into one with zero odd coefficients and even coefficient

\[
b_{m,2j}=\frac{1}{16^j j!(m+1/2)_j}.
\tag{17}
\]

For example, the coefficient recursion is \(b_{m,1}=0\) and
\(2j(2m+2j-1)b_{m,2j}=b_{m,2j-2}/4\), obtained by substituting (16) into its centered finite coefficient sum. Thus no unretained primary or descendant is used in (17).

In the residue, the weight-\(n\) quasiprimary channel occurs at descendant level \(n-1=2k\). Applying \(\pi_nL_1^{n-1}\) kills every other starting weight and multiplies this channel by

\[
A_n:=(n-1)!(2n)_{n-1}.
\]

The scalar is therefore

\[
\lambda_n
=\frac{(n-1)!(2n)_{n-1}}
{16^k k!(n+1/2)_k}
=\frac{(3k)!}{4^k k!},
\]

which proves (15). All quasiprimary multiplicity spaces are retained in this calculation.

Consequently

\[
\boxed{
\mathcal L_n
=\lambda_n^{-1}\pi_nL_1^{n-1}\mathcal R_{2n}:
K_{2n}\longrightarrow Q_n
}
\tag{18}
\]

is an actual homological lift recovering \(\mu\) on \(Q_n\otimes Q_n\). It also gives a fully specified map on the rest of the relative carrier by the finite formula (14). It is not asserted to equal the harmonic coefficient extension (10) on those other components; both agree on the critical quasiprimary square and annihilate source boundaries.

The normalization is not uniformly a dyadic unit. Legendre's formula gives

\[
\boxed{
v_2(\lambda_n)=s_2(k)-s_2(3k),
}
\tag{19}
\]

where \(s_2\) is the binary digit sum. Thus neither \(\lambda_n\) nor its inverse may be treated as universally integral or invertible at two.

## The original form of the residue channel

The actual inclusion of the recovered channel into the residue state is

\[
\iota_n(c)=b_{n,n-1}T^{n-1}c
=\frac{\lambda_n}{A_n}T^{n-1}c,
\qquad c\in Q_n.
\tag{20}
\]

Its pullback of the original VOA form is

\[
\boxed{
B_V(\iota_n(c),\iota_n(d))
=\gamma_n B_V(c,d),
\qquad
\gamma_n=\frac{\lambda_n^2}{A_n}.
}
\tag{21}
\]

Thus the original dual coevaluation on this channel carries the inverse Gram factor \(A_n/\lambda_n^2\). It has not been replaced by an independently normalized perfect coevaluation. The adjoint of the full lift (18) is, for the original forms,

\[
\mathcal L_n^\dagger
=\lambda_n^{-1}\mathcal R_{2n}^\dagger T^{n-1}|_{Q_n}.
\tag{22}
\]

The source comparison is equally fixed. On the full middle square, the map into \(K_{2n}\) is the actual \(\Pi_{2n}\), with the factor

\[
\frac{(2r)_\ell(2s)_\ell}{\binom{4n-2}{\ell}},
\qquad \ell=2n-r-s,
\tag{23}
\]

on the pair of quasiprimary strings starting in weights \(r,s\), as proved in [the original Gram calculation](relative-translation-parity.md#the-critical-injection-with-its-exact-gram-factor). Its ratio to the unprojected middle form includes the further factors \((n-r)!(2r)_{n-r}(n-s)!(2s)_{n-s}\) in the denominator. On \(Q_n\otimes Q_n\), that source ratio is one.

Under the literal exterior embedding \(a\wedge b\mapsto a\otimes b-b\otimes a\), the original tensor form is twice the determinant form, and (18) gives \(2\mu(a,b)\). Identifying this with the usual abstract exterior product \(\mu(a,b)\) requires the displayed factor \(1/2\), together with the original inverse Gram factor of the exterior coevaluation. No such factor is suppressed.

## A nonzero boundary on every quasiprimary multiplicity

For \(c\in Q_n\), use the actual stress insertion

\[
S_n(c)=\omega\otimes T^{n-3}c\in W_{2n-1}.
\tag{24}
\]

Commuting \(L_{n-3}\) across \(T^{n-3}\), every term except its final \(L_0\) term contains a positive power of \(T\), hence is killed by \(\pi_n\). Therefore

\[
\boxed{
\nu_{2n-1,n}S_n=n(n-2)!I_{Q_n},
\qquad
\nu_{2n,n}\mathsf DS_n=-2n(n-1)!I_{Q_n}.
}
\tag{25}
\]

The corresponding selected finite trace is \(-2n(n-1)!\dim Q_n\). This is nonzero whenever \(Q_n\ne0\), with no restriction on its automorphism representations. The original source factor is

\[
B_W(S_n(c),S_n(d))
=12n(n-3)!(2n)_{n-3}B_V(c,d).
\tag{26}
\]

Both corrected maps (10) and (18) kill \(\mathsf DS_n\). Thus they change the untransferred off-critical source value by exactly (25), while agreeing with \(\mu\) on \(Q_n\otimes Q_n\). This is a concrete contact, not a cohomological argument that the original coefficient was zero.

## An unconditional stress boundary and its critical trace

There is a retained channel even when \(Q_n=0\). Put

\[
\ell=2n-5,\qquad
s_n=\omega\otimes T^\ell\omega,
\qquad v_n=T^{n-2}\omega.
\tag{27}
\]

The full midpoint Virasoro OPE has singular part

\[
\mathcal M_z(\omega\otimes\omega)
=12n z^{-4}\mathbf1+2z^{-2}\omega+O(z^0).
\tag{28}
\]

In particular its \(z^{-1}\) coefficient is zero: the original \(T\omega\) pole is cancelled by the retained midpoint translation of \(2z^{-2}\omega\). Translation in the second input gives the full identity

\[
\mathcal M_z(s_n)
=(T/2-\partial_z)^\ell\mathcal M_z(\omega\otimes\omega).
\tag{29}
\]

To select the weight-\(n\) coefficient \(z^{1-n}\), the regular part of (28) cannot contribute a negative power after differentiation. The vacuum term either remains in weight zero or is killed by a positive power of \(T\). Thus only the literal \(2z^{-2}\omega\) term contributes, with \(n-2\) copies of \(T/2\) and \(n-3\) derivatives. It gives

\[
\boxed{
\mathcal M_{2n-1,n}(s_n)
=2^{3-n}\frac{(2n-5)!}{(n-3)!}\,v_n
=(2n-5)!!\,v_n.
}
\tag{30}
\]

This coefficient is an odd integer. It follows that

\[
\boxed{
\mathcal M_{2n,n}\mathsf Ds_n
=-2(n-1)(2n-5)!!\,v_n\ne0.
}
\tag{31}
\]

Nonvanishing is unconditional: \(B_V(\omega,\omega)=12n\) and the positive-weight translation string generated by \(\omega\) has no zero descendant. To place (31) literally in the exterior source, use

\[
\widetilde s_n=s_n+\sigma s_n,
\qquad e_n=\mathsf D\widetilde s_n\in W_{2n}^{-}.
\tag{32}
\]

Equation (11) shows that (30) and (31) double for these unnormalized symmetric and exterior embeddings. No half-projector has been used.

Define the specific critical trace functional of this complete OPE coefficient by

\[
\Theta_n(w)
=\operatorname{Tr}_{V_n}o(\mathcal M_{2n,n}(w)).
\tag{33}
\]

For odd \(n\), the actual derivative zero-mode formula gives
\(o(v_n)|_{V_n}=-n(n-1)!I_{V_n}\), as in [the retained stress contact](critical-exterior-parity.md#the-retained-descendant-square). With \(D=\dim V_n\), the selected boundary value is therefore

\[
\boxed{
\Theta_n(e_n)
=4n(n-1)(n-1)!(2n-5)!!\,D\ne0.
}
\tag{34}
\]

This is the original zero-mode trace of the specified retained state. It is not an identification of this one channel with the whole order-four Jacobi amplitude. It shows that no trace functional on the relative homology can agree with (33) on all source states: \(e_n\) is an actual boundary and its prescribed trace is nonzero. The harmonic transfer changes that value to zero through its explicit derivative contact. The factor relating (34) to \(nD\) is not a dyadic unit.

For the original Gram normalization, put

\[
G_s=(12n)^2\ell!(4)_\ell,
\qquad
G_v=12n(n-2)!(4)_{n-2}.
\]

Then

\[
\boxed{
\begin{aligned}
B_W(s_n,s_n)&=G_s,\\
B_W(\widetilde s_n,\widetilde s_n)&=2G_s,\\
B_V(v_n,v_n)&=G_v,\\
B_W(e_n,e_n)
&=2G_s\bigl(4n-2+\ell(\ell+3)(1-\delta_{n,3})\bigr).
\end{aligned}
}
\tag{35}
\]

The last formula follows from \(\mathsf F\mathsf D=\mathsf D\mathsf F+2(L_0\otimes I+I\otimes L_0)\). At \(n=3\), \(\mathsf F\widetilde s_n=0\); for \(n>3\), its two bidegrees are orthogonal and their contribution is \(\ell(\ell+3)\) times the source norm. Thus every displayed source is nondegenerate. Formula (34) inserts no inverse source Gram; normalizing a rank-one source coevaluation would introduce exactly the corresponding factor in (35).

## The remaining obstruction to a Lie transfer

The residue modulo \(TV\) gives the usual Lie product \(a_0b\), because all additional terms in (14) are translations. This quotient Lie structure is recorded in [van Ekeren–Heluani, §2.6](https://arxiv.org/html/1804.00017v2#S2). The lowering operation used in (18), however, does not factor through that quotient. The critical residue channel (20) is itself a target translation boundary.

More precisely, on the actual target descendant string,

\[
\boxed{
\lambda_n^{-1}\pi_nL_1^{n-1}T^{n-1}c
=\beta_n c,
\qquad
\beta_n=\frac{A_n}{\lambda_n}
=16^k k!(n+1/2)_k\ne0.
}
\tag{36}
\]

Its selected trace is \(\beta_n\dim Q_n\), and its original source form has factor \(A_n\). The scalar \(\beta_n=8^k k!\prod_{j=0}^{k-1}(2n+1+2j)\) is an explicit integer with substantial dyadic divisibility. Conversely, projecting the residue to the target quasiprimary space of weight \(2n-1\) before lowering makes this critical channel zero. The descendant carrying \(\mu\) is precisely one that the ordinary target translation quotient removes.

Thus (18) is a genuine binary lift through relative homology, but the known residue Lie quotient does not transfer its Jacobi identity through that lift. A higher repair would have to keep the target chains containing \(T^{n-1}Q_n\), as well as the unconditional traceful source boundary (32), and establish the required multi-input relation with those contacts present. The homotopy (7) alone supplies neither that relation nor an alternating self-duality. The explicit maps preserve every multiplicity and identify what a further OPE completion must retain; they do not establish the residual parity.
