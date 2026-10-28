# Integral vacuum projectivity and a quadratic sphere homotopy

There is an actual integral vacuum splitting for torsion-free modules of vacuum generic type, and an explicit integral sphere chain taking the critical coevaluation to its dimension times the vacuum. Its tensor square has a coherent symmetric primitive without division by two. The distinguished quadratic value

\[
a_n=nq(t)=\frac{n^2D^2}{24}\bmod R
\]

is exactly the obstruction to extending the selected evaluator across that primitive's second symmetry relation. The first extension condition is \(6\mid nD\); the second is \(12\mid nD\). This identifies a finite, original-source chain on which an additional global holomorphic relation must act.

No relation forcing the second extension condition is proved here. The primitive is integral, but the required quadratic evaluator has not been extended across it. These are new author derivations awaiting independent review. The unit [ENTRY.md](../ENTRY.md) was reread in full for this batch. The [global conformal seed](conformal-dvr-seed.md), [marked quadratic carrier](discriminant-quadratic.md), and [complete trace identity](critical-order.md) are adopted with their stated scope.

## Integral vacuum projectivity

Fix a conformal DVR seed \(S\subset V_K\), where \(R\) has fraction field \(K\), each \(S_r\) is finite free, and \(S_0=R\mathbf1\). Consider graded \(S\)-modules \(M\) with finite free grades and physical grading \(L_0|_{M_r}=rI\), whose generic fibers are finite direct sums of \(V_K\). Write this exact category as \(\mathcal E_S\); its exact sequences are exact in every grade. Holomorphicity and rationality ensure that every ordinary generic module is of vacuum type. The following assertion does not require a flat integral Zhu algebra.

**Vacuum projectivity lemma.** There is a natural isomorphism

\[
\boxed{\operatorname{Hom}_S(S,M)\cong M_0,\qquad
e\longmapsto s_e,\qquad s_e(a)=a_{-1}e.}
\tag{1}
\]

Consequently \(S\) is projective in \(\mathcal E_S\).

Every \(e\in M_0\) is vacuum-like after extension to \(K\): under \(M_K\simeq V_K^{\oplus r}\), it is a linear combination of vacuum vectors. Therefore

\[
a_m e=0\quad(a\in S,\ m\ge0),\qquad L_{-1}e=0
\tag{2}
\]

already over \(R\), since \(M\) is torsion-free. Weak associativity acting on \(e\) now proves that \(a\mapsto a_{-1}e\) is an \(S\)-module map: set the second coordinate to zero in that identity, then cancel the auxiliary power of the first coordinate. This uses only the original module identities and no division by an integer. Conversely a module map is determined by its value on \(\mathbf1\), because \(a=a_{-1}\mathbf1\). This proves (1).

For a surjection \(M\twoheadrightarrow S\), choose a degree-zero lift \(e\) of \(\mathbf1\). Formula (1) is an integral section. This is a literal creation-operator splitting, rather than a characteristic-zero section with untracked denominators.

There is also a canonical vacuum-generated submodule

\[
\iota_M:S\otimes_R M_0\longrightarrow M,\qquad
a\otimes e\longmapsto a_{-1}e.
\tag{3}
\]

It is an isomorphism over \(K\) and injective over \(R\), because its source is torsion-free. Its cokernel is therefore torsion in every grade. This is precisely the part that projectivity does not remove.

For the literal contragredient \(S^\vee\), the generic identification with \(V_K\) is the normalized invariant form. Since \((S^\vee)_0=R\), map (3) becomes

\[
S\longrightarrow S^\vee,\qquad a\longmapsto B(a,-).
\tag{4}
\]

Its cokernel is the actual discriminant module \(S^\#/S\). Projectivity does not split (4), because its quotient is torsion and lies outside \(\mathcal E_S\). It is thus compatible with the proven failure of perfect critical pairings and flat integral Zhu reduction.

The generic-vacuum condition is essential to this proof. The lemma does not claim that every integral chiral or node object belongs to \(\mathcal E_S\), nor that a global coinvariant sheaf is an invertible arithmetic Hodge line. Torsion at a node may survive in the cokernel of its vacuum-generated part.

## A finite sphere primitive with the original dual

The two-point sphere residue complex has

\[
C_0=S^\vee\otimes_R S,\qquad
S^\vee=\bigoplus_{r\ge0}\operatorname{Hom}_R(S_r,R),
\]

and first differential

\[
d_1(z^m a\otimes\varphi\otimes v)
=\varphi\otimes a_m v-(\varphi\circ a_m)\otimes v.
\tag{5}
\]

The coordinate places the two module insertions at zero and infinity. Formula (5) follows from the contragredient residue at infinity; its operations are integral on the seed. The characteristic-zero complex and residue formula are in Cardoso–van Ekeren–Guzman–Heluani, [arXiv:2408.06444v1, Proposition 3.2, §4 and Remark 4.1](https://arxiv.org/html/2408.06444v1#S4). Their Theorems 1.1–1.2 identify the first homology dual with module extensions and give its rationality vanishing over \(\mathbb C\). No integral homology-vanishing assertion is imported here.

Let \(u_1,\ldots,u_D\) be an \(R\)-basis of \(S_n\), with literal linear dual \(\varphi_1,\ldots,\varphi_D\). Let \(\varphi_0\) extract the vacuum coefficient. Define

\[
c_n=\sum_i\varphi_i\otimes u_i,\qquad
c_0=\varphi_0\otimes\mathbf1,\qquad
h_n=\sum_i z^{-1}u_i\otimes\varphi_i\otimes\mathbf1.
\tag{6}
\]

Creation gives \((u_i)_{-1}\mathbf1=u_i\). The functional \(\varphi_i\circ(u_i)_{-1}\) is supported in degree zero and takes value one on \(\mathbf1\). Hence

\[
\boxed{d_1h_n=c_n-Dc_0.}
\tag{7}
\]

This is a literal integral vacuum primitive for the critical coevaluation. Under the original invariant form, \(S^\vee\simeq S^\#\), and \(\varphi_i\) corresponds to the original \(B\)-dual state \(u^i\). Thus (6) retains the inherited inverse-Gram coevaluation, written in its natural module-dual source. No perfect seed pairing is substituted.

For \(v\in S_r\) and \(\varphi\in S_r^\vee\), the same proof gives

\[
d_1(z^{-1}v\otimes\varphi\otimes\mathbf1)
=\varphi\otimes v-\varphi(v)c_0.
\tag{8}
\]

Evaluation kills every boundary in (5), so

\[
\boxed{C_0^{(0)}/d_1(C_1^{(0)})\cong R,\qquad
C_0^{(0)}=\bigoplus_{r\ge0}S_r^\vee\otimes_R S_r.}
\tag{9}
\]

Here the dual of grade \(r\) has global degree \(-r\). In particular \(h_n\) has total global degree zero: its inserted state contributes \(n\), and its dual endpoint contributes \(-n\). The multiplier \(n\) cannot be obtained by treating this closed source as an Euler eigenvector of weight \(n\). The parallel [Euler calculation](euler-marked-source.md) records the corresponding mode-path and cylinder-shift contacts.

## The selected value is a boundary evaluation

Use the even seed from [discriminant-quadratic.md](discriminant-quadratic.md), and set

\[
M=S_2,\qquad A=M^\#/M,\qquad
t=\tau+M,\qquad \tau=\frac D{12}\omega.
\]

For an equal-grade tensor define the actual trace-state functional

\[
\Theta(\varphi\otimes v)(a)=\varphi(o(a)v)\qquad(a\in M).
\tag{10}
\]

It belongs to \(M^*=\operatorname{Hom}_R(M,R)\), identified with \(M^\#\) through the original form. The complete trace-state characterization gives

\[
\Theta(c_n)=\tau,\qquad
\Theta(Dc_0)=0,\qquad
\boxed{\Theta(d_1h_n)=\tau.}
\tag{11}
\]

For a generic-fiber state \(b\), write \(F_b(\varphi\otimes v)=\varphi(o(b)v)\). The exact failure of an insertion to annihilate boundaries is

\[
F_b d_1(z^m a\otimes\varphi\otimes v)
=\varphi([o(b),a_m]v).
\tag{12}
\]

Since \(o(\tau)=(D/12)L_0\), this becomes

\[
F_\tau d_1(z^m a\otimes\varphi\otimes v)
=\frac D{12}(\operatorname{wt}(a)-m-1)\varphi(a_m v).
\tag{13}
\]

On the finite primitive (6), it gives

\[
F_\tau d_1h_n=\frac{nD^2}{12}=B(\tau,\tau),
\qquad
\boxed{a_n=nq(t)=\frac n2F_\tau d_1h_n\bmod R.}
\tag{14}
\]

An integral primitive is therefore available. The missing arithmetic is in the evaluator: \(F_\tau\) is generally \(K\)-valued, and the half in (14) remains part of the selected normalization.

A linear descent is too strong. If \(\Theta\) extended to a chain map into \([M\longrightarrow M^\#]\), with \(M\) in homological degree one, (11) would imply \(\tau\in M\). The actual \(c=72\), \(D=200\) example has \(\tau=(50/3)\omega\), which cannot belong to any mode-closed seed at three although its selected quadratic value vanishes. The required operation must be quadratic and selected, rather than an integral linear inverse to the original invariant pairing.

## A coherent integral square

Write

\[
c=c_n,\qquad v=Dc_0,\qquad h=h_n,\qquad dh=c-v.
\]

In the tensor product chain complex define

\[
K=h\otimes c+v\otimes h,\qquad J=h\otimes h.
\tag{15}
\]

Let \(\sigma\) be the Koszul swap. Direct expansion gives

\[
\boxed{
dK=c\otimes c-v\otimes v,\qquad
(\sigma-1)K=dJ,\qquad
(\sigma+1)J=0.
}
\tag{16}
\]

The final identity retains the odd homological degree of \(h\), so \(\sigma J=-J\). These are integral identities: the symmetric primitive is the pair \((K,J)\), not the averaged chain \((K+\sigma K)/2\).

For precision, use the periodic \(C_2\)-resolution with differentials alternating \(\sigma-1\) and \(\sigma+1\). Give group degree \(p\), internal homological degree \(q\), total degree \(q-p\), and total differential \(d+(-1)^q\delta\). Then \(K\) in bidegree \((0,1)\) and \(J\) in bidegree \((1,2)\) form a primitive for \(c\otimes c-v\otimes v\) in the homotopy-fixed total complex. Equation (16) verifies every nonzero component of its total differential.

This supplies a finite quadratic source with its symmetry correction, rather than an unmarked assertion of sphere contractibility.

## Primary and secondary obstruction

Work in the free small complex on \(h\) in degree one and \(c,v\) in degree zero, with \(dh=c-v\). Equations (6)–(7) map it to the actual sphere source. On its degree-zero tensor square use the original evaluator

\[
F_0(x\otimes y)=\frac n2B(\Theta(x),\Theta(y))\bmod R.
\tag{17}
\]

Thus

\[
F_0(c\otimes c)=a_n,\qquad
F_0(c\otimes v)=F_0(v\otimes c)=F_0(v\otimes v)=0.
\tag{18}
\]

An extension to a degree-zero cocycle on the homotopy-fixed square would have to provide \(F_1,F_2\), on internal degrees one and two, with

\[
F_0d=F_1(\sigma-1),\qquad
F_1d=-F_2(\sigma+1).
\tag{19}
\]

The first equation is solvable **if and only if** \(2a_n=0\) in \(K/R\). Necessity follows by applying it to \(h\otimes c+c\otimes h\): the right side vanishes and the left side is \(2a_n\). For sufficiency, assign

\[
F_1(c\otimes h)=a_n,\qquad
F_1(h\otimes c)=F_1(v\otimes h)=F_1(h\otimes v)=0.
\tag{20}
\]

The remaining sign is valid exactly because \(-a_n=a_n\).

Every solution of the first equation has

\[
\begin{aligned}
F_1dJ
&=F_1(c\otimes h-h\otimes c)
 -F_1(v\otimes h-h\otimes v)\\
&=a_n.
\end{aligned}
\tag{21}
\]

But \((\sigma+1)J=0\). The second equation of (19) therefore forces \(a_n=0\), and no value of \(F_2\) can absorb a nonzero residual class. Conversely, if \(a_n=0\), the three functionals may all be zero on this small source. Thus (21) identifies the exact secondary obstruction.

The arithmetic strength is explicit:

\[
2a_n=\frac{(nD)^2}{12}\bmod R,\qquad
a_n=\frac{(nD)^2}{24}\bmod R.
\tag{22}
\]

Vanishing at both relevant primes gives

\[
\boxed{
\begin{array}{ccl}
\text{primary extension of }F_0&\Longleftrightarrow&6\mid nD,\\
\text{extension through the secondary relation}&\Longleftrightarrow&12\mid nD.
\end{array}}
\tag{23}
\]

The first condition requires \(v_2(nD)\ge1\) and \(v_3(nD)\ge1\); the second requires \(v_2(nD)\ge2\) and \(v_3(nD)\ge1\). At three, two is a unit, so the primary condition removes the entire obstruction. At two, the secondary relation detects its possible remaining order-two value.

The earlier premise \(\mathcal T_2\in R\) is sufficient for primary extension, because \(2a_n=n\mathcal T_2\). The exact primary condition is the weaker \(n\mathcal T_2\in R\). Neither is proved merely by exhibiting (15).

## Remaining global compatibility

The sphere construction proves (7), (9), and (16) over the original DVR. These identities are available before holomorphicity is used and cannot alone exclude the rational nonholomorphic affine boundary. Holomorphicity contributes generic vacuum exhaustion and the integral projectivity lemma, but the marked evaluator (17) crosses the torsion duality defect (4).

The explicit datum still required from a global construction is a selected quadratic sewing evaluator whose restrictions are (17) and (19). It must extend across the actual chain

\[
\boxed{J=h_n\otimes h_n}
\tag{24}
\]

with the inherited inverse-Gram identification and physical grade retained. Compatibility at (24) would force \(nq(t)=0\) by (21), without requiring \(t=0\), a perfect seed, or coefficientwise Fourier integrality.

Known derived nodal factorization does not yet construct this extension. Nafcha's global gluing theorem is a derived tensor-product theorem at nodal curves; the paper separates it from formal-neighborhood sewing, which would require triviality of the node deformation and its derived enhancement. See [arXiv:2603.30037v3, Theorem 1.3 and subsequent discussion](https://arxiv.org/html/2603.30037v3#S1.SS1). That theorem is therefore not an already integral smoothing homotopy.

The parallel local construction in [integral-nodal-source.md](integral-nodal-source.md) retains the torsion node cone and maps its marked identity to \(t\). Equations (1)–(4) explain what vacuum projectivity can split and why the torsion quotient remains. A global coinvariant lattice may consequently have a noninvertible vacuum section ideal at an arithmetic node; none of the arguments here replace it by a freely chosen rank-one lattice or assume integral derivatives in an arbitrary sewing coordinate.

The [finite holomorphic Zhu source](holomorphic-trace-source.md) supplies a second actual relation on the same original coevaluations: a witness \(\alpha\omega=\sum_i u_i\circ v_i\) gives \(\alpha n c_n\) as a sum of lower-grade mode transfers. Comparing that relation with (7) must retain its clearing scalar \(\alpha\) and the explicit Ward commutator of that note. Vacuum projectivity does not permit division by \(\alpha\) on the torsion quadratic observation. A successful comparison would instead have to use the finite transfers to supply the missing secondary correction in (19).

The remaining question is sharply localized: construct the genuine global holomorphic correction that extends the original quadratic evaluator over (24). The finite primitive and its symmetry coherence identify the required source, but do not yet provide that correction or prove the universal divisibility.

## A marked self-extension test using the holomorphic witness

A focused follow-up tests whether the selected obstruction can be put into a torsion-free self-extension to which (1) applies. There is a natural actual candidate, built from the finite holomorphic circle witness, but its first creation-mode equation is already equivalent to the target.

Retain the literal state identity from [holomorphic-trace-source.md](holomorphic-trace-source.md),

\[
\alpha\omega=\sum_i u_i\circ v_i,\qquad 0\ne\alpha\in R.
\]

Write \(U_{i,s}\) and \(V_{i,s}\) for the actual degree-\(s\) modes used there. The integral operator

\[
N=\sum_i o(u_i\circ v_i)
=\sum_{i,s\ge1}s(U_{i,s}V_{i,-s}-V_{i,s}U_{i,-s})
=\alpha L_0
\tag{25}
\]

is locally finite on every grade. Let \(P=P_n\) be the actual grade-\(n\) projector and put

\[
H=\frac{D}{12\alpha}PN
=\frac{nD}{12}P.
\tag{26}
\]

Its restriction to \(V_n\) is exactly \(o(\tau_n)|_{V_n}\), and it is zero on all other grades. No arbitrary scalar endomorphism has replaced the selected operator.

Define a \(K\)-linear self-extension of \(V_K\) by \(V_K\) on \(V_K\oplus V_K\) by

\[
Y_E(a,z)=
\begin{pmatrix}
Y(a,z)&[H,Y(a,z)]\\
0&Y(a,z)
\end{pmatrix}.
\tag{27}
\]

It is a genuine module: (27) is the conjugate of the diagonal action by the shear
\(\left(\begin{smallmatrix}1&H\\0&1\end{smallmatrix}\right)\).
Since \([H,L_0]=0\), its conformal grading is the original physical grading on both summands. Its vacuum lift is \(e=(0,\mathbf1)\), because \(H\mathbf1=0\). Its unique module section with that lift is

\[
s_H(a)=(Ha,a).
\tag{28}
\]

The integral question is whether (27) preserves the specified lattice \(S\oplus S\). The complete commutator from (25) is

\[
\begin{aligned}
[N,a_m]=\sum_{i,s\ge1}s\bigl(
&U_{i,s}[V_{i,-s},a_m]+[U_{i,s},a_m]V_{i,-s}\\
&-V_{i,s}[U_{i,-s},a_m]-[V_{i,s},a_m]U_{i,-s}
\bigr)
=\alpha d\,a_m,
\end{aligned}
\tag{29}
\]

where \(d=\operatorname{wt}(a)-m-1\). Every commutator on the right is an actual mode commutator with its complete Borcherds expansion. In particular, the off-diagonal coefficient is

\[
\boxed{
[H,a_m]=\frac{D}{12\alpha}
\left(P[N,a_m]+[P,a_m]N\right).
}
\tag{30}
\]

Equation (30) retains the Ward term \(P[N,a_m]\); commuting the witness past the insertion while dropping that term changes the extension.

Assume \(D>0\), and choose a primitive basis vector \(u\in S_n\). On the vacuum, \(N\mathbf1=0\), while \([N,u_{-1}]\mathbf1=\alpha n u\). Hence the first relevant creation coefficient is

\[
\boxed{[H,u_{-1}]\mathbf1=\frac{nD}{12}u.}
\tag{31}
\]

It belongs to \(S_n\) if and only if \(nD/12\in R\). Conversely, that condition makes \(H\) integral, and therefore every coefficient of (27) integral. Thus this natural marked candidate defines an \(R\)-module extension on the required lattice **exactly when the local target already holds**. If \(D=0\), both the candidate and the target are trivial.

The integral witness precursor \(PN=\alpha nP\) does define an integral split extension. Rescaling its cocycle by \(D/(12\alpha)\) produces (27), but integrality of that rescaling is not implied by the precursor's splitting. The scalar \(\alpha\) cancels in the exact creation equation (31), leaving the original factor twelve. The full Ward correction contributes the entire right side of (31): the projection term \([P,u_{-1}]N\mathbf1\) is zero. This is why omitting the correction would erase precisely the obstruction being tested.

More generally, for any grade-preserving generic splitting operator \(H'\) normalized by \(H'\mathbf1=0\),

\[
[H',a_{-1}]\mathbf1=H'a.
\tag{32}
\]

Consequently, if its inner cocycle is integral on the actual seed, the normalized splitting is integral on every state before invoking projectivity. Equation (1) then recovers the same splitting. Without the normalization, write \(H'\mathbf1=h_0\mathbf1\); the exact criterion is that \(H'-h_0I\) preserve \(S\). Adding an integral operator or changing the scalar splitting therefore cannot remove its fractional relative part. Replacing the underlying extension lattice by a rationally sheared one can conceal the coefficient in (31), but does not realize it as an integral observation on the retained original source.

For the cubic trace one may use \(H^2\) in (27); its selected splitting trace is \(\mathcal T_3\). The analogous creation coefficient is \((nD/12)^2u\), which is integral over a DVR if and only if \(nD/12\) is integral. That variant has the same first obstruction.

This follow-up therefore constructs a genuine marked generic self-extension and identifies its exact failed integral equation. It does not realize the marked value as an obstruction to splitting an already integral torsion-free extension. A different successful construction would have to prove the integrality of its creation coefficients from an additional holomorphic relation, with the Ward term retained.
