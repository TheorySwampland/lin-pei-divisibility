# The cofinite insertion quotient and its coefficient Bockstein

The cofinite residual quotient has a precise mixed-characteristic insertion model over the original current algebra. If \(J_M\subset S\) is the inverse image of its central ideal, then the original primal evaluator has an integral divided restriction

\[
\sigma_J=\frac{\sigma|_{J_M}}p,
\qquad
\sigma_J(ps)=\sigma(s).
\]

Consequently its coefficient connecting map retains the original modulo-\(p\) Bockstein. The quotient does not cancel the holomorphic clearing scalar \(\alpha\). The actual stress mark has evaluated connecting class \((12/p)nf_V\nu\); at two this records the parity layer and supplies no automatic modulo-four lift.

The actual lifted conformal quotient also supplies insertion modules modulo \(2^r\). The same construction applies at that higher precision. It retains a one-\(\omega/12\) trace modulo four at \(r=4\), and a two-\(\omega/12\) trace at \(r=6\), with their fractional values and the original modulo-twelve Bockstein still present.

For the actual selected module \(L_e=S+\tfrac1{12}I_\omega\), there is a sharper finite calculation. On the critical grade, with \(n\) a unit, the map from the primal cofinite quotient is exactly multiplication by \(12\). Its kernel and cokernel are \(S_n/4S_n\). The killed kernel contains the original coevaluation multiplied by \(2^r/12\), whose normalized Euler return is still \(n\dim V_n/12\bmod R\).

There is also a concrete finite-source statement. If \(2pM>n+1\), the complete \(\alpha T\) bar-three transgression and every one of its actual endpoint grades reduce exactly as they do modulo \(pS\). The cofinite tail contributes no new relation to that displayed row. Any new boundary using higher coefficient grades has a specified \(J_M\)-valued correction, and its divided original evaluation must be retained.

The unit [ENTRY.md](../ENTRY.md) was reread in full. These are author derivations awaiting independent review. No current-envelope flatness, quotient-dual propagator, replacement of the original current algebra, or higher-homology vanishing is assumed. The original \(\alpha\), Bockstein and physical pairings are not rescaled.

## The insertion module over the original current algebra

Fix a DVR \(R\) of residue characteristic \(p\in\{2,3\}\), uniformizer \(\pi\), and fraction field \(K\). Put

\[
A=R/pR,\qquad d=2pM.
\]

The coefficient ring is \(R/pR\), including its possible nilpotents after ramification; it is not replaced by \(R/\pi R\).

Use the full-coordinate seed \(S\) and the central state ideal of [restricted-conformal-tail.md](restricted-conformal-tail.md). Thus, in \(S_A=S/pS\),

\[
a_M=(c_p)_{-1}^{M}\mathbf1,\qquad
I_M=\operatorname{span}_A\{(a_M)_{-r}u:r\ge1,\ u\in S_A\},
\qquad
B_M=S_A/I_M.
\tag{1}
\]

The ideal is stable under every original state mode and coordinate action. It begins in weight \(d\), and \(B_M\) is full-\(C_2\)-cofinite in the stated residual sense.

Let

\[
J_M=\{s\in S:s\bmod pS\in I_M\}.
\tag{2}
\]

This is an actual module for the original full outgoing current algebra. Its grades are finite free \(R\)-modules, since they are submodules of finite free grades and contain \(pS_h\). The three coefficient sequences are

\[
\boxed{
\begin{gathered}
0\longrightarrow J_M\longrightarrow S\longrightarrow B_M\longrightarrow0,\\
0\longrightarrow S\xrightarrow{\theta}J_M\longrightarrow I_M\longrightarrow0,
\qquad \theta(s)=ps,\\
0\longrightarrow I_M\longrightarrow S_A\longrightarrow B_M\longrightarrow0.
\end{gathered}
}
\tag{3}
\]

Here \(I_M\) and \(B_M\) remain modules for the original algebra via reduction. The map to the current algebra of the quotient is not used for higher derived tensors.

The low-grade statement is an equality of actual coefficient lattices:

\[
\boxed{(J_M)_h=pS_h,\qquad (B_M)_h=S_h/pS_h\quad(h<d).}
\tag{4}
\]

In particular the vacuum in \(J_M\) is \(p\mathbf1\), not an unscaled new vacuum.

## A free-resolution model and its explicit connecting map

Let \(U\) be the original integral current envelope, and let \(N\) be the fixed right module used in the original current construction. Choose a free right \(U\)-resolution \(F_\bullet\to N\), and set

\[
C_\bullet(Q)=F_\bullet\otimes_U Q
\tag{5}
\]

for each insertion module \(Q\) in (3). Every \(F_i\) is a sum of copies of \(U\), so (3) gives degreewise exact sequences after (5). This uses freeness over \(U\), not flatness of \(U\) over \(R\).

The homology of (5) is the actual \(\operatorname{Tor}^U(N,Q)\). The usual coefficient connecting construction is the free-resolution proof of the Tor sequence; compare [Stacks, Lemma 10.75.2](https://stacks.math.columbia.edu/tag/00M0). Here it is retained at the chain level:

\[
\boxed{
\partial_J[\bar x]=[dx]\in H_{k-1}(C(J_M)),
}
\tag{6}
\]

where \(\bar x\in C_k(B_M)\) is a cycle and \(x\in C_k(S)\) is any lift. Since \(\bar x\) is closed, \(dx\) has its actual coefficients in \(J_M\). Changing the lift by a \(J_M\)-chain changes (6) by its differential.

The quotient has \(p\bar x=0\). The exact nullhomotopy of \(p\) on the connecting class is

\[
\boxed{p\,dx=d(px),\qquad px\in C_k(J_M).}
\tag{7}
\]

This proves that the image of (6) is killed by \(p\); it does not divide that image by \(p\).

For an explicit cone model, use

\[
\operatorname{Cone}_k=
C_k(S)\oplus C_{k-1}(J_M),\qquad
D(s,j)=(ds+j,-dj).
\tag{8}
\]

The map \((s,j)\mapsto \bar s\) is a quasi-isomorphism to \(C(B_M)\). A lifted cycle is \((x,-dx)\), and the connecting representative is \(dx\). Formulas (6)–(8) apply in every homological degree, so no uncomputed higher Tor group is silently discarded.

There is a useful compatibility with ordinary reduction. If \(\bar x\) is already a cycle in \(C(S_A)\), then

\[
dx=py
\]

for a unique integral chain \(y\), and

\[
\boxed{
\partial_J[\bar x\text{ in }B_M]=[py]
=\theta_*[y]
=\theta_*\beta_p[\bar x].
}
\tag{9}
\]

The other sequence in (3) gives a second explicit connecting map: if \(\bar j\in C_k(I_M)\) lifts to \(j\in C_k(J_M)\) with \(dj=py\), its connecting value is \([y]\in H_{k-1}(C(S))\). Thus any loss of an original Bockstein under \(\theta_*\) must be supplied by a specific higher \(I_M\)-cycle and this divided differential. It is not a consequence of residual cofiniteness alone.

## The normalized restriction of the original evaluator

Let

\[
\sigma:C(S)\longrightarrow L
\]

be the original primal current evaluator, with its original Hodge line and Ward normalization. On a Tate chart its target is the corresponding integral series module; globally one takes the same Čech/current total source as in [derived-current-bockstein.md](derived-current-bockstein.md).

The original residual evaluator annihilates \(I_M\). Hence

\[
\sigma(C(J_M))\subseteq pL.
\]

Since \(L\) has no \(p\)-torsion, division on this image defines an integral chain map

\[
\boxed{
\sigma_J:C(J_M)\longrightarrow L,\qquad
\sigma_J(j)=\frac{\sigma(j)}p.
}
\tag{10}
\]

For the globally descended evaluator this is a sheafwise construction. The accepted coefficientwise trace vanishing works over \(R/pR\). The needed \(q\)-expansion injectivity on the finite free state filtrations extends from the residue field to \(R/pR\) by its finite \(\pi\)-adic filtration. Thus nilpotents in \(A\) do not change (10).

The exact comparison is

\[
\begin{array}{ccccccccc}
0&\longrightarrow&C(J_M)&\longrightarrow&C(S)&\longrightarrow&C(B_M)&\longrightarrow&0\\
&&\downarrow\sigma_J&&\downarrow\sigma&&\downarrow\bar\sigma\\
0&\longrightarrow&L&\xrightarrow{\ p\ }&L&\longrightarrow&L/pL&\longrightarrow&0.
\end{array}
\tag{11}
\]

In particular,

\[
\boxed{\sigma_J\theta=\sigma.}
\tag{12}
\]

Naturality of the connecting maps, or direct substitution of \(dx\), gives

\[
\boxed{
\sigma_J\partial_J=\beta_p^{L}\bar\sigma,
\qquad
\sigma_J\partial_J[\bar x]=\sigma(y)\quad(dx=py).
}
\tag{13}
\]

Over a local chart whose target is concentrated in degree zero and \(p\)-torsion-free, the positive-current boundary evaluates to zero as required by Ward invariance. The selected global classes instead lie in the cohomology of the Hodge/Čech target, where torsion can remain. This distinction is retained in the next calculation.

The evaluator in (10) is the divided restriction of the original primal evaluator. It is not the ordinary character of \(B_M\), nor an evaluator obtained from a new pairing on its dual.

## The actual stress connecting class

Use the original weight-two frames and vacuum from the global construction:

\[
\check d w=12n\,r\,v,\qquad
[r]=\nu,\qquad
\sigma(v)=f_V.
\tag{14}
\]

Because \(p\mid12\), their images in \(B_M\) give a global residue-class mark. Formula (6), now with the Čech degree included, gives

\[
\partial_J[\bar w]
=
12n[r\,v]
=
\frac{12n}{p}[r\,(p v)].
\tag{15}
\]

The normalized return sends \(pv\) to the original \(f_V\). Therefore

\[
\boxed{
\sigma_J\partial_J[\bar w]
=\frac{12n}{p}f_V\nu.
}
\tag{16}
\]

For a first-copy stress insertion and a second-copy vacuum, the identical construction gives

\[
\boxed{
\sigma_J^{(2)}\partial_J[\bar w^{(1)}]
=\frac{12n}{p}f_V^2\nu.
}
\tag{17}
\]

The factor is \(12n/p\); the coefficient \(n\) of the original modulo-twelve Bockstein has not been recovered by canceling the remaining factor \(12/p\).

With the accepted terminal coefficient \(a_n\equiv\dim V_n\pmod{24}\) and \(\operatorname{Ann}(\Delta^n\nu)=12R\), (16) detects \(na_n\bmod p\). At three this is the ternary layer of the original mark. At two it detects parity. On the residual even-\(D\), odd-\(n\) branch it is already zero and does not determine \(D/2\bmod2\). The same distinction applies to (17).

This is also the explicit Koszul normalization. The map

\[
K_{12}\longrightarrow K_p,\qquad
\epsilon_{12}\longmapsto\frac{12}{p}\epsilon_p
\]

sends the original stress representative to the one with coefficient \(12n/p\). It is an integral map and is not an inverse identification. The one-element Koszul convention is that of [Stacks, Section 15.31](https://stacks.math.columbia.edu/tag/062D).

## A divided circle becomes a connecting class

The coefficient calculation also applies literally to the labelled circle presentation

\[
Z_1(S;Q)=\bigoplus_{h\ge0}S_h\otimes_R Q
\xrightarrow{d_\circ}Q,
\qquad
d_\circ[u,v]=u\circ v.
\tag{18}
\]

This is a two-term source presentation, not an assertion identifying it with the full derived current source. The first factor is \(R\)-free, so the coefficient sequences are exact in (18).

At three, retain the actual divided circle chain from [ternary-conformal-transgression.md](ternary-conformal-transgression.md#the-circle-kernel-under-cartier):

\[
\begin{aligned}
B_2(u,v)
={}&[T^{[2]}u,v]+(h-1)[Tu,v]
+\binom{h-1}{2}[u,v],\\
d_\circ B_2(u,v)&=3F_2(u,v).
\end{aligned}
\tag{19}
\]

Its reduction in \(B_M\) is a circle cycle. The actual coefficient connecting map is

\[
\boxed{
\partial_J[\overline{B_2(u,v)}]
=[3F_2(u,v)]\in H_0(Z_\circ(S;J_M)).
}
\tag{20}
\]

Through the inclusion \(\theta\), this is the original integral \(F_2(u,v)\) class multiplied by three. The normalized state observation is exactly

\[
\frac{\sigma(3F_2(u,v))}{3}=\sigma(F_2(u,v)).
\tag{21}
\]

Thus the divided circle exposes its original contact; it does not make that contact a boundary. The torus trace is not declared to be a cocycle on the bare circle presentation. When (19) is transported to a current source, its complete descendant and Ward comparison must accompany (21).

Choose \(M\) so that \(d\) exceeds the finite weights occurring in the chosen residue row. Then (4) shows that (20) has exactly the same low-state coefficient lift as ordinary reduction modulo three. The cofinite tail cannot supply an extra local factor of three in this displayed chain.

## The original clearing scalar remains visible

For the fixed holomorphic witness retain

\[
d_\circ H_\alpha=\alpha\omega,\qquad 0\ne\alpha\in R.
\tag{22}
\]

Because \(\omega\) is primitive in its conformal line and \(d>2\),

\[
\alpha\omega\in J_M
\quad\Longleftrightarrow\quad
\alpha\in pR.
\tag{23}
\]

If \(\alpha=p\beta\), the reduction of \(H_\alpha\) is a cycle and its connecting class is

\[
\boxed{
\partial_J[\bar H_\alpha]=[\alpha\omega]
=\theta_*[\beta\omega].
}
\tag{24}
\]

The normalized state observation is \(\beta\sigma(\omega)\). In the original unshifted trace, before Hodge multiplication, its \(q^n\) coefficient is \(\beta n\dim V_n\). This divides the known differential by \(p\) once. It does not cancel an arbitrary nonunit \(\beta=\alpha/p\).

Ramification makes the distinction sharper. A nonunit \(\alpha\) need not lie in \(pR\); it can remain a nonzero zero-divisor in \(R/pR\). In that case \(H_\alpha\) itself is not a reduced cycle by (23).

The complete scalar calculation in the fixed two-term witness carrier is explicit. Let

\[
W=[Rh\xrightarrow{\alpha}Rx],
\qquad
p=g p_0,\quad \alpha=g a_0,\quad gR=(p,\alpha).
\]

Then

\[
\begin{gathered}
H_1(W/pW)=\operatorname{Ann}_{R/pR}(\alpha)
=(p_0R)/(pR),\\
\boxed{\beta_p[p_0h]=[a_0x]\in R/\alpha R,}\\
\operatorname{Ann}_R[a_0x]=gR.
\end{gathered}
\tag{25}
\]

Indeed \(d(p_0h)=p\,a_0x\). Formula (25) can expose an unscaled class when \(a_0\) is a unit; it still produces a Bockstein class, not its vanishing. The coefficient \(p_0\) on the original witness is retained. No scalar is replaced by a Fermat quotient or canceled after a new clearing.

This computation concerns the named witness carrier and its map to the actual source. No injection of its homology into the full current homology is asserted.

## The actual elliptic current keeps its correction

The labelled ordinary circle in (18) must be distinguished from its actual elliptic current transport. For the fixed full holomorphic witness, the original outgoing-current chain \(\Gamma_\alpha\) has

\[
\boxed{
d\Gamma_\alpha=\alpha\omega+\mathcal R_\alpha(q),
}
\tag{25a}
\]

where the complete state correction is

\[
\begin{aligned}
\mathcal R_\alpha(q)
={}&\sum_i\sum_{r\ge1}\frac{r q^r}{1-q^r}
\sum_{j\ge2}
\left[
\binom{h_i-1+r}{j}
+\binom{h_i-1-r}{j}
-2\binom{h_i-1}{j}
\right](u_i)_jv_i.
\end{aligned}
\tag{25b}
\]

The \(j=0,1\) coefficients cancel; every displayed \(j\ge2\) term is an actual state. The state sum is finite by lower truncation, and the \(r\)-sum is coefficientwise finite. Thus a single choice of \(M\) above the weights of these finitely many states preserves the whole correction series in the quotient.

In particular, \(p\mid\alpha\) does not make \(\bar\Gamma_\alpha\) a cycle: its remaining boundary is \(\overline{\mathcal R_\alpha}\). The cofinite quotient does not kill that correction when its weights lie below \(d\).

If an actual current chain \(\bar Y\) fills the correction, choose an integral lift \(Y\). The correct connecting representative is then

\[
\boxed{
\partial_J[\bar\Gamma_\alpha-\bar Y]
=[\,\alpha\omega+\mathcal R_\alpha-dY\,]\in H_0(C(J_M)).
}
\tag{25c}
\]

On the original Tate current complex, Ward invariance gives
\(\sigma(\mathcal R_\alpha)=-\alpha\sigma(\omega)\) and
\(\sigma(dY)=0\). Hence the normalized observation of (25c) is zero by this retained cancellation. It does not isolate or annihilate \((\alpha/p)\sigma(\omega)\). The global Čech stress connecting class in (16) is a different source calculation and remains as stated.

Thus (20) and (24) are exact connecting calculations in the labelled circle presentation. Their use in the full current source requires (25a)–(25c), with the original correction and any actual filling retained.

## The actual bar-three row is unchanged below the tail

Keep the original mode category or current envelope and the original left coefficient module; only the right insertion module is replaced by \(B_M\). The actual target holomorphic relation gives

\[
d\mathcal W_0=\mathcal Z_{\mathrm{top}}-\alpha z_\omega
\tag{26}
\]

with the exact fields, descendants and signs of [physical-coherence-evaluation.md](physical-coherence-evaluation.md#an-explicit-bar-three-transgression-to-the-top-relation). Quotienting the insertion module gives the same equation

\[
d\overline{\mathcal W}_0
=\overline{\mathcal Z}_{\mathrm{top}}
-\bar\alpha\,\bar z_\omega.
\tag{27}
\]

All right endpoints in (26) have grade zero, and its internal paths use grades zero and one. The current labels have not been replaced by labels in the quotient's current algebra. Therefore the only new coefficient relation on this displayed row is reduction modulo \(p\). The tail ideal supplies none.

For the critical lift \(\mathcal W_m\), \(m\le n\), every path and every right endpoint in its full four-term differential has grade at most \(n+1\). If \(d>n+1\), equation (4) gives the same conclusion for the entire retained critical row, including the two endpoint sums. In particular no term \(\mathcal Z_{\mathrm{top}}\), \(\alpha z_\omega\), or critical endpoint contact can be deleted merely because \(B_M\) is cofinite.

These are strict identities of the actual residue/bar representatives. Absolute higher Tor is computed by the free-resolution model (5); no assumption that an ordinary relative bar computes it is made. Passing to a chosen derived comparison must retain these named finite rows and their endpoint corrections.

If the right side of (27) vanishes as a reduced chain, its connecting representative is precisely

\[
\mathcal Z_{\mathrm{top}}-\alpha z_\omega
\]

with coefficients in \(J_M\). There is no normalized boundary for \(z_\omega\) obtained by suppressing either term.

## A new higher boundary retains a divided tail correction

Higher chains may enter grades at or above \(d\), so the preceding finite-row statement does not assert that all low-grade homology injects into the quotient. Their possible effect has a concrete retained form.

Suppose an integral cycle \(x\in C_k(S)\) becomes a boundary in \(C(B_M)\). Choose an actual lifted chain \(y\in C_{k+1}(S)\). Then

\[
\boxed{x-dy=j,\qquad j\in C_k(J_M),\qquad dj=0.}
\tag{28}
\]

Thus the new quotient boundary replaces the old class by the specified insertion-ideal cycle \([j]\); it does not set that integral class to zero. Under the original evaluator,

\[
\boxed{\sigma(x)=p\,\sigma_J(j)}
\tag{29}
\]

as cohomology classes, with the original Ward differential understood. The value \(\sigma_J(j)\) is the contact that a division by \(p\) retains.

Likewise, a cycle \(\bar j\) in the tail \(I_M\) whose lift obeys \(dj=py\) has connecting value \([y]\), as after (9). Any claimed removal of the selected original Bockstein by a higher tail relation must supply this actual chain and show the required vanishing of its divided evaluator. The ordinary residual trace identity \(\bar\sigma(I_M)=0\) supplies only the factor \(p\) in (29).

For a fractional selected observation with denominator four, a numerator relation \(\sigma(x)=2\sigma_J(j)\) leaves the half-class \(\sigma_J(j)/2\bmod R\). At three, a divided circle similarly retains (21). The cofinite quotient provides a genuine finite residual insertion source, but neither normalization is removed by its coefficient exact sequence alone.

## The actual higher dyadic modulus

The lifted conformal construction supplies the same insertion model at modulus
\(m=2^r\), not only at \(p=2\). With
\[
C=(L_{-2}^2-L_{-4})\mathbf1,\qquad
a_1=C,\qquad a_{r+1}=(a_r)_{-1}a_r,\qquad
b_r=(a_r)^{(-1)2^{r-1}},
\]
the state \(b_r\bmod2^r\) is central and primary for the full coordinate action, and has weight \(4^r\). Its power generates the actual trace-null ideal
\[
I_{r,M}=(b_r^{(-1)M})
\subset S/2^rS.
\]
The resulting quotient is full-\(C_2\)-cofinite and preserves grades below \(4^rM\). These inputs are proved in [lifted-conformal-quotient.md](lifted-conformal-quotient.md). At modulus four the optimized state \(C_{-1}C+2T^{[4]}C\) has weight eight and gives the corresponding cutoff \(8M\).

Let \(J_{r,M}\subset S\) be the inverse image. Every argument (3)–(13) applies with \(p\) replaced by \(m=2^r\), including
\[
\boxed{
\sigma_{J,m}=\frac{\sigma|_{J_{r,M}}}{m},\qquad
\partial_{J,m}[\bar x]=[dx],\qquad
dx=my\Longrightarrow
\sigma_{J,m}\partial_{J,m}[\bar x]=\sigma(y).
}
\tag{30}
\]

Thus higher precision preserves the normalized connecting value; it does not turn it into a zero value.

For the fixed fractional insertion \(e=\omega/12\), an original primal trace numerator is divided by \(12\). For \(k\) such prescribed insertions, the denominator is \(12^k\). Modulo \(2^r\), the original trace-null ideal therefore gives an unambiguous fractional return modulo four whenever
\[
\boxed{
2^rR\subseteq 4\cdot12^kR
\quad\Longleftrightarrow\quad r\ge2k+2.
}
\tag{31}
\]

The ideal equality is valid at every dyadic ramification, since \(3\) is a unit. In particular \(r=4\) suffices for one insertion and \(r=6\) for two. This statement uses the original primal multipoint evaluator and its specified denominator. The resulting class belongs to \(12^{-k}L/4L\); no integrality of that fractional class, or replacement by a quotient-dual contraction, is inferred.

The selected stress normalization remains modulo twelve. In particular \(w\bmod2^r\) is an ordinary global stress mark only when \(2^r\mid12n\), or when its full coordinate correction has been filled. For odd \(n\) and \(r\ge3\), that divisibility fails, so (16) cannot be rewritten with a nonintegral coefficient \(12n/2^r\).

The two Koszul parameters can instead be retained together. For \(r\ge2\), write \(2^r=12s\) with \(s=2^{r-2}/3\in R\). In
\[
K_{12}\otimes K_{2^r},
\qquad d\epsilon=12,\quad d\eta=2^r,
\]
the actual new generator
\[
\boxed{\eta-s\epsilon}
\tag{32}
\]
is closed and square-zero. Thus
\[
K_{12}\otimes K_{2^r}
\cong K_{12}\otimes\Lambda(\eta-s\epsilon)
\]
as DG algebras, with zero differential on the second generator. The original \(K_{12}\) stress Bockstein and the additional derived-reduction degree are both retained. Higher-modulus cofiniteness does not identify them or justify canceling the original denominator.

## The selected insertion retains an explicit primal kernel

Let \(m=2^r\), \(r\ge2\), and abbreviate \(J=J_{r,M}\). Retain the actual Hasse-stable left-mode ideal
\[
I=I_\omega=\langle\omega\rangle,
\qquad
L_e=S+\tfrac1{12}I
\]
from [cofinite-module-coherence.md](cofinite-module-coherence.md). Define
\[
\boxed{
N_e=J+\tfrac1{12}(J\cap I),\qquad
K=S\cap N_e
=J+\bigl((J\cap I):_S12\bigr).
}
\tag{33}
\]

For \(j\in J\) and \(x\in I\), every mode \(j_a x\) belongs to both \(J\) and \(I\). Therefore \(J\) annihilates \(L_e/N_e\). This is an actual insertion module over the cofinite algebra \(S/J\), with the original modes. The primal map has the exact kernel \(K/J\):
\[
0\longrightarrow K/J
\longrightarrow S/J
\longrightarrow S/K
\longrightarrow0,
\qquad
0\longrightarrow S/K
\longrightarrow L_e/N_e
\longrightarrow L_e/(S+N_e)
\longrightarrow0.
\tag{34}
\]

Applying the same free right-current resolution gives the two corresponding coefficient triangles and their explicit connecting maps (6). Neither \(K/J\) nor the last quotient may be deleted.

The original mixed evaluator sends \(N_e\) into \((m/12)L\). Thus its relative \(K/R\)-valued version vanishes on \(N_e\) already for \(r\ge2\). This relative vanishing does not preserve the original normalized primal vacuum, as the following actual calculation shows.

Assume \(n\in R^\times\), as on the remaining odd-\(n\) branch. Since
\[
\omega_3\omega=12n\mathbf1,
\]
the grade-zero ideal \(I_0\) contains \(4R\mathbf1\). The cofinite tail begins above zero, so \(J_0=mR\mathbf1\subset I_0\) for every \(r\ge2\). Therefore
\[
\boxed{
K_0=(N_e)_0=\frac m{12}R\mathbf1,\qquad
(K/J)_0\cong R/4R,\qquad
(S/K)_0\cong R/2^{r-2}R.
}
\tag{35}
\]

At \(r=2\) the primal vacuum is killed. At \(r=3\) it retains only \(R/2R\). At \(r=4\) it retains \(R/4R\). This is the actual vacuum kernel, not merely a precision estimate for a scalar trace. On the original normalized Tate current source, the primal vacuum has its nonzero original return; its loss cannot be inferred harmless from the relative \(K/R\)-evaluator, which already kills integral vacuum values.

There is an exact critical-grade analogue preserving the whole original frame. Put \(P=S_n\), and choose the tail cutoff above \(n\). Skew symmetry and Hasse stability make \(I\) a vertex ideal. Hence
\[
\omega_1u=nu\in I
\quad(u\in P),
\qquad\text{so}\qquad I_n=P.
\]
Since \(n\) is a unit and \(J_n=mP\), one obtains
\[
(L_e)_n=\tfrac1{12}P,\qquad
(N_e)_n=K_n=\tfrac m{12}P.
\]
Identifying \((L_e/N_e)_n\) with \(P/mP\) by \(x/12\mapsto x\), the original primal map is
\[
\boxed{
P/mP\xrightarrow{\ \times12\ }P/mP.
}
\tag{36}
\]

Both its kernel and cokernel are canonically isomorphic, via the displayed scalar maps, to \(P/12P=P/4P\). In particular
\[
\boxed{(K/J)_n\cong P/4P.}
\tag{37}
\]
No perfect physical Gram matrix is required.

Write \(\lambda=m/12\in R\), and retain the literal dual frame \(u_i,\varphi_i\) of \(P\). The original kernel coevaluation is
\[
\mathfrak k_n
=\lambda\sum_i\varphi_i\otimes u_i
\quad\text{in }P^\vee\otimes_R(P/mP).
\tag{38}
\]
Every right coefficient lies in \(K_n/J_n\), so (38) is killed by the selected quotient map (36). Its original normalized Euler observation is nevertheless
\[
\boxed{
\frac1m\sum_i\varphi_i\bigl(L_0(\lambda u_i)\bigr)
=\frac{n\,\operatorname{rank}_R P}{12}
\pmod R.
}
\tag{39}
\]

Division by \(m\) here is the fixed map \(R/mR\to K/R\), \(a\mapsto a/m\), applied to the original integral return. The factors \(m\) cancel only in this explicit evaluation of the specified kernel element; no nonunit is canceled in a source relation. The original invariant form still identifies each \(\varphi_i\) with its original physical dual state. Neither a new dual basis for \(P/4P\) nor a perfect quotient pairing is substituted.

Thus the selected quotient contains an actual rank-\(D\) kernel on which the normalized original mark is exactly the Lin–Pei residue. Increasing the modulus retains that residue rather than proving its vanishing. Compatibility of this original observation with the selected quotient would require annihilating (39), or retaining an additional proved comparison term with precisely that value.

The available progress is the exact connecting model (6), the normalized evaluator diagram (11), the evaluated stress class (16), the current correction (25c), and the explicit selected kernel (36)–(39). A new marked vanishing must evaluate the retained tail cycle, fill the retained current correction, or resolve this original kernel contact. Cofiniteness and coefficient normalization alone supply none of those conclusions.
