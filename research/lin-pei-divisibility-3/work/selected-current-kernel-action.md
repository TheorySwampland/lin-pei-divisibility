# The selected action of the current kernel

The retained current kernel has canonical actions on an actual selected insertion extension. Its first action is a lift-action map from the conormal module; its second action uses genuine multiplication relations in the enveloping ideal. The scalar-current relation couples the current conormal to the original \(nD/12\) residue. It does not replace that residue by a new unit-normalized zero.

The divided-center contacts give concrete local columns for these maps. Their unit returns are real, but a local mode is not automatically an outgoing elliptic current. A global use must retain its entire Laurent expansion, descendant correction, and original vacuum normalization.

This note records the completed eleventh-batch construction and the completed local calculations. The companion [conormal insertion transgression](conormal-insertion-transgression.md) contains the full balancing and derived proofs. These are author derivations awaiting independent review. No current-envelope flatness, perfect pairing, new vertex order, or higher-Tor vanishing is assumed.

## The original insertion and the full integral kernel

Retain the original seed \(S\), its actual Hasse ideal \(I_\omega\), and
\[
e=\omega/12,\qquad
L_e=S+\frac1{12}I_\omega.
\tag{1}
\]
Let \(\mu\) be the chosen coefficient modulus, and let \(J_{\rm st}\subset S\) be the inverse image of the actual cofinite central ideal modulo \(\mu\). Use the actual selected submodule
\[
N_e=J_{\rm st}+\frac1{12}(J_{\rm st}\cap I_\omega),
\qquad Q_e=L_e/N_e.
\tag{2}
\]
The [cofinite insertion construction](cofinite-insertion-bockstein.md) proves that \(Q_e\) is a module over the quotient VOA \(S/J_{\rm st}\), with its original modes. Its coefficient kernels, including the original critical-grade and vacuum kernels, remain part of the source.

Let \(U\) be the original integral outgoing-current envelope, and let \(V\) be the quotient's own current envelope at the stated coefficient modulus. Put
\[
\mathfrak J=\ker(U\longrightarrow V).
\tag{3}
\]
This is the full integral kernel. It contains the scalar \(\mu\), as well as the current-ideal part. The literal sequence
\[
0\longrightarrow N_e\longrightarrow L_e
\longrightarrow Q_e\longrightarrow0
\tag{4}
\]
cannot be regarded as a sequence over \(U/\mu U\), because \(L_e\) is an integral lattice.

One may separate the maps
\[
U\longrightarrow\Gamma=U/\mu U\longrightarrow V.
\tag{5}
\]
The current-change correction for \(\Gamma\to V\) is the one constructed in [the cofinite current comparison](cofinite-current-comparison.md). The full correction for \(U\to V\) also includes coefficient reduction. The companion gives the exact transitivity triangle
\[
V\otimes_\Gamma^{\mathbf L}\mathcal E_{U,\Gamma}
 \otimes_\Gamma^{\mathbf L}V
\longrightarrow
\mathcal E_{U,V}
\longrightarrow
\mathcal E_{\Gamma,V}
\longrightarrow[1].
\tag{6}
\]
Thus a scalar-\(\mu\) return is not relabelled as a new pure-current relation.

## The first actual lift-action

More generally, let
\[
0\longrightarrow N\longrightarrow L\longrightarrow Q\longrightarrow0
\tag{7}
\]
be an actual \(U\)-module sequence, with \(\mathfrak JQ=0\). For \(q\in Q\), choose an actual lift \(\ell\in L\). There is a canonical \(V\)-balanced map
\[
\boxed{\quad
\tau_1:(\mathfrak J/\mathfrak J^2)\otimes_VQ
\longrightarrow N/\mathfrak JN,
\qquad
[j]\otimes q\longmapsto[j\ell].
\quad}
\tag{8}
\]
Its image is \(\mathfrak JL/\mathfrak JN\).

The formula retains the action before quotienting. If the lift changes by \(n\in N\), its return changes by \(jn\in\mathfrak JN\). If \(j\) changes by a product in \(\mathfrak J^2\), its return again lies in \(\mathfrak JN\), because \(\mathfrak JL\subset N\). Balancing is the actual module identity \((ju)\ell=j(u\ell)\). These facts require no PBW theorem.

For the scalar class,
\[
\boxed{\quad
\tau_1([\mu]\otimes q)=[\mu\ell].
\quad}
\tag{9}
\]
The fact that \(\mathfrak J\) acts as zero on \(Q\) therefore does not make its lift-action zero.

The formula applies directly to (4). It retains every original mode and module channel. In particular, a low-grade identification of the quotient cannot discard the kernel of the original map \(S/J_{\rm st}\to Q_e\).

## The second actual transgression

Put
\[
K_2=\ker\!\left(
\mathfrak J\otimes_U\mathfrak J
\xrightarrow{\rm mult}\mathfrak J\right).
\tag{10}
\]
For a genuine relation \(\sum_i a_i b_i=0\), the next coefficient transgression is
\[
\boxed{\quad
\tau_2\left(
\left(\sum_i a_i\otimes b_i\right)\otimes q\right)
=\sum_i a_i\otimes b_i\ell
\in
\operatorname{Tor}_1^U(V,N).
\quad}
\tag{11}
\]
The target is represented as
\[
\operatorname{Tor}_1^U(V,N)
=\ker\!\left(\mathfrak J\otimes_UN\longrightarrow N\right).
\]
Changing \(\ell\) by \(n\in N\) changes (11) by
\[
\sum_i a_i\otimes b_i n
=\left(\sum_i a_i b_i\right)\otimes n=0.
\]
Thus this is a canonical map on the stated relation source. It is not an assertion that every degree-two Tor class is simply a tensor of \(K_2\) with \(Q\); the additional derived tensor terms remain in the companion construction.

There is a particularly concrete relation for every \(\xi\in\mathfrak J\):
\[
\eta_{\mu,\xi}
=\mu\otimes\xi-\xi\otimes\mu
\in K_2.
\tag{12}
\]
Its transgression is
\[
\boxed{\quad
\tau_2(\eta_{\mu,\xi}\otimes q)
=\mu\otimes\xi\ell-\xi\otimes\mu\ell.
\quad}
\tag{13}
\]
This is an actual scalar-current compatibility class. It retains the interaction of the current action with the coefficient Bockstein.

The maps (8) and (11) are the first layers of the derived coefficient boundary restricted to the current-change fiber. The companion retains the full derived map, not only these two visible layers.

## The normalized original evaluation

Let \(\sigma:L_e\to\mathcal K\) denote the original mixed evaluator on a fixed Tate chart, or its full Hodge/Čech version. Write \(\mathcal A\) for the original integral target. Choose the actual coefficient precision so that
\[
\sigma(N_e)\subseteq\mathcal A.
\tag{14}
\]
Then
\[
\bar\sigma:Q_e\longrightarrow\mathcal K/\mathcal A
\]
is defined. The normalized restriction
\[
\lambda_N(n)=\frac{\sigma(n)}{\mu}\pmod{\mathcal A}
\tag{15}
\]
annihilates \(\mathfrak JN_e\). For scalar multiples this uses (14); for actual outgoing current factors it uses the original Ward identity. Therefore (15) evaluates (8) without changing its coefficient normalization.

The scalar column gives
\[
\boxed{\quad
\lambda_N\tau_1([\mu]\otimes q)=\bar\sigma(q).
\quad}
\tag{16}
\]
For the selected stress insertion its original critical observation is
\[
[q^n]\sigma(e)=\frac{nD}{12},
\qquad D=\dim V_n.
\tag{17}
\]
Thus the scalar conormal column retains the Lin–Pei residue.

For a pure **outgoing** ideal current \(\xi\), the full Ward identity instead gives
\[
\sigma(\xi\ell)=0,
\qquad
\lambda_N\tau_1([\xi]\otimes q)=0.
\tag{18}
\]
This is a statement about the entire outgoing current, not each of its local mode coefficients.

The second transgression remains informative before forgetting the current conormal. Pushing (13) through (15) gives
\[
\boxed{\quad
\tau_2(\eta_{\mu,\xi}\otimes q)
\longmapsto
-[\xi]\otimes\bar\sigma(q)
\in
(\mathfrak J/\mathfrak J^2)\otimes_V
(\mathcal K/\mathcal A),
\quad}
\tag{19}
\]
for an outgoing \(\xi\) of augmentation zero. The first term in (13) evaluates to zero by Ward invariance; the second retains the original residue through (16).

For \(q=[e]\), the critical value in (19) is
\[
-[\xi]\otimes\left(\frac{nD}{12}\bmod R\right).
\tag{20}
\]
No nullhomotopy of (12), primitive functional on its current conormal, or vanishing of (20) is asserted. In particular, the existence of the relation source does not set its coefficient transgression to zero.

## The actual divided-center columns

Use the fixed integral states
\[
C^{(2)}=(L_{-2}^2-L_{-4})1,\qquad
C^{(3)}=L_{-2}^3 1,
\]
and their singular divided operators
\[
D_j^{(p)}=\frac{C_j^{(p)}}p.
\tag{21}
\]
The completed calculations in [the lifted conformal quotient](lifted-conformal-quotient.md) and [the ternary divided-center action](ternary-divided-center-action.md) give actual operators on the intrinsic selected module, with the fixed original lift.

At two,
\[
\boxed{
D_3^{(2)}e=(12n+1)e,\qquad
D_5^{(2)}e=-2n\,1.
}
\tag{22}
\]
At three,
\[
\boxed{
D_5^{(3)}e=8(9n+2)e,\qquad
D_7^{(3)}e=16n\,1.
}
\tag{23}
\]
The first return in each line is a unit multiple of the selected physical insertion modulo the relevant prime. The second line also has a unit vacuum return when \(3\nmid n\).

These are local operator columns. For example, the exact dyadic relation is
\[
C_3^{(2)}e=2(12n+1)e.
\tag{24}
\]
In the local lift-action calculation it is \((12n+1)\) times the scalar-\([2]\) column on \(e\). Likewise \(C_5^{(2)}e=-4n\,1\) is \(-2n\) times the scalar-\([2]\) vacuum column. The ternary returns have the same interpretation with scalar \([3]\).

This identifies the apparent unit contribution precisely. It acts on the divided physical insertion; it is not a new integral endomorphism of the original critical lattice \(S_n\). It does not close the two lattices into a vertex order.

To use (22) or (23) in the outgoing-current map (18), one must first exhibit the full outgoing current containing that local coefficient. Its other Laurent coefficients and state descendants remain in the same action. Deleting them would replace a Ward identity by a different operator equation.

## Lift ambiguity is retained by the scalar conormal

The distinction is visible in an exact ternary calculation. Changing the integral lift by
\[
C^{(3)}\longmapsto C^{(3)}+3T^{[4]}\omega
\tag{25}
\]
changes the divided local current by
\[
\frac{J_f(C^{(3)}+3T^{[4]}\omega)-J_f(C^{(3)})}{3}
=J_{\partial^{[4]}f}(\omega).
\tag{26}
\]
The right side is the actual Hasse stress current, with its original normalization.

For \(f=z^7\), this adds \(35n\,1\) to the local vacuum return. For \(f=z^5\), it adds \(10e\) to the selected return. Thus an isolated residue coefficient can change, even though the complete current-lift comparison is specified exactly.

In the full integral conormal this is the scalar-\([3]\) component times the original stress action. The maps (8), (11), and (19) retain it. A calculation in only the reduced current kernel would lose precisely this coefficient information.

The complete ternary source gives another useful distinction:
\[
d_3=C^{(3)}/3\in L_e,\qquad
U(f)d_3\equiv f_1^6d_3+2n\beta(f)^3\,1
\pmod{3L_e},
\tag{27}
\]
where
\[
\beta(f)=f_3/f_1-f_2^2/f_1^2.
\]
Ordinary positive modes can vanish while the actual Hasse coefficient
\(L_2^{[3]}d_3=2n\,1\) remains. The full coordinate extension cannot be replaced by ordinary restricted Lie action.

## The dyadic quadratic interface

The dyadic calculation gives the actual state
\[
d_2=C^{(2)}/4
=3\bigl(L_{-2}e-T^{[2]}e\bigr)\in L_e.
\tag{28}
\]
Its full coordinate law is
\[
U(f)d_2\equiv f_1^4d_2+n\beta(f)^2\,1
\pmod{2L_e}.
\tag{29}
\]
This is a genuine Hasse vacuum extension. It can have a unit contact for odd \(n\), even when all ordinary positive mode observations vanish.

The raw evaluator can be computed from the accepted Ward operator. With
\[
S_j(q)=\sum_{r\geq1}\frac{r^j q^r}{1-q^r},
\]
the completed expression is
\[
\boxed{\quad
\mathsf Z(d_2)
=\frac{\Theta(\Theta-1)P}{4}
+S_1\Theta P+n(S_3-S_1)P.
\quad}
\tag{30}
\]
Hence its fractional critical coefficient is
\[
\frac{n(n-1)D}{4}\pmod R.
\tag{31}
\]
This is already integral on the remaining odd-\(n\), even-\(D\) branch. The nonzero Hasse extension (29) is therefore not detected by simply reusing that one scalar coefficient.

There is also a precise coefficient-lattice issue in the corrected quadratic source. If \(D=2d\), its retained marked row is
\[
h=\frac d3(C^{(2)}+\omega).
\]
Inside \(L_e\) it has the identity
\[
\boxed{\quad
h=\frac{4d}{3}(d_2+3e).
\quad}
\tag{32}
\]
The actual quadratic source uses its specified physical module \(M_D\), with marked state \(\tau=D\omega/12\). Formula (32) does not assert \(d_2\in M_D\). Using it as a primitive in that source would require an actual coefficient-extension comparison and its normalized quadratic return. The original kernel cannot be discarded by enlarging the module.

The existing quadratic target retains a nonzero first homology term. Thus the second transgression (11) is a legitimate place to seek an additional correction, but no morphism from it to that quadratic homology term is constructed here. The local identities alone do not supply such a morphism.

## The actual holomorphic witness remains

Retain the fixed literal holomorphic witness and its full elliptic transport,
\[
dH_\alpha=\alpha\omega,\qquad
d\Gamma_\alpha=\alpha\omega+\mathcal R_\alpha(q).
\tag{33}
\]
Neither \(\alpha\) nor the descendant and endpoint correction \(\mathcal R_\alpha\) is removed. The conormal and coefficient maps are linear and natural for actual module maps, so they transport this named row with those coefficients unchanged.

An equality of finite vacuum operators does not replace (33). Nor is a zero matrix action enough to identify a labelled expression with an element of
\(\ker(\mathfrak J\otimes_U\mathfrak J\to\mathfrak J)\). The multiplication relation required by (11) must hold in the actual envelope, with its original labels and module channels.

The completed construction therefore supplies actual maps and actual unit local contacts, but not the missing outgoing-current or quadratic boundary. A further step must exhibit the complete labelled relation whose transgression cancels the scalar column while preserving the original vacuum. Until that relation is supplied, the normalized return remains \(nD/12\bmod R\).
