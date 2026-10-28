# Cofinite holomorphic transgression with the original Bockstein

The actual cofinite residual quotient now accepts the selected insertion module at sufficient coefficient precision. Its primal-to-selected map has a concrete low-grade kernel: on the residual dyadic branch, it is multiplication by \(12\), with an \(R/4R\) vacuum kernel and an \(S_n/4S_n\) critical kernel. The original coevaluation on that kernel evaluates to \(nD/12\bmod R\). Thus the new quotient transports the selected obstruction into an explicit kernel; it does not annihilate it.

There is also a normalized full-state descendant relation on the current-free branch. Removing the weight-two vacuum-input part of the literal circle witness gives a relation with coefficient \(\alpha/2\) on \(T\omega\). Its elliptic lift retains an explicit \(q\)-dependent state correction. The correction prevents treating the reduced circle chain as a cycle that may automatically be divided.

These are author derivations awaiting independent review. The unit entry was reread in full. No nonunit is canceled, and the original current algebra, higher Tor, state row, dual frame and selected evaluator remain in the construction.

## The cofinite ideal and its divided insertion lattice

Use the actual trace-null, full-coordinate-stable ideal constructed in [restricted-conformal-tail.md](restricted-conformal-tail.md) and, at higher dyadic precision, [lifted-conformal-quotient.md](lifted-conformal-quotient.md). Write its coefficient modulus as \(\mu\), and let
\[
\overline S_\mu=S/\mu S,\qquad
I_{\mu,M}\subset\overline S_\mu,\qquad
B_{\mu,M}=\overline S_\mu/I_{\mu,M}.
\tag{1}
\]
The quotient has finite full \(C_2\) quotient. The ideal has a positive minimum state weight \(d\), which can be increased beyond any prescribed finite list. Its original primal and multipoint traces vanish modulo \(\mu\). These are accepted properties of the actual ideal, not consequences inferred from cofiniteness.

Let
\[
J_{\mu,M}=\{s\in S:s\bmod\mu\in I_{\mu,M}\}.
\]
It is an actual state ideal, with
\[
\mu S\subset J_{\mu,M},\qquad
J_{\mu,M,r}=\mu S_r\quad(r<d).
\tag{2}
\]
Its divided insertion lattice is
\[
\boxed{\mathcal L_{\mu,M}=\frac1\mu J_{\mu,M}.}
\tag{3}
\]
It is an \(S\)-module stable under the retained Hasse and coordinate actions. There is an exact sequence
\[
0\longrightarrow S\longrightarrow\mathcal L_{\mu,M}
\longrightarrow I_{\mu,M}\longrightarrow0.
\tag{4}
\]
The original trace extends integrally to (3):
\[
\mathsf Z_{\mathcal L}(j/\mu)=\mathsf Z_S(j)/\mu.
\tag{5}
\]
This is integral because the original evaluator annihilates the whole ideal modulo \(\mu\). The same argument applies to a multipoint trace with one divided insertion from (3) and all other insertions primal.

This is a genuine trace-preserving enlargement, but
\[
\boxed{\mathcal L_{\mu,M,r}=S_r\quad(r<d).}
\tag{6}
\]
It does not directly adjoin \(\omega/p\) or any other new fractional state in the preserved low grades.

Keep the original current envelope \(U_R\). A free right \(U_R\)-resolution gives degreewise exact coefficient complexes for
\[
0\longrightarrow J_{\mu,M}\longrightarrow S
\longrightarrow B_{\mu,M}\longrightarrow0.
\tag{7}
\]
The companion [insertion Bockstein construction](cofinite-insertion-bockstein.md) gives the explicit connecting map and retains its higher Tor. The normalized evaluator on the ideal source is
\[
\sigma_J=\frac{\sigma_S}{\mu},\qquad
\sigma_J(\mu s)=\sigma_S(s).
\tag{8}
\]
For a lifted residual cycle with \(dx=\mu y\), its connecting image is the actual chain \(\mu y\) in the \(J\)-source, and (8) evaluates it to \(\sigma_S(y)\). Division in the normalized evaluator preserves the original Bockstein; it is not a proof that the connecting image is zero.

## The actual elliptic circle row has a retained correction

Start with the same literal full-state witness
\[
\alpha\omega=\sum_i u_i\circ v_i,\qquad
0\ne\alpha\in R,\qquad h_i=\operatorname{wt}u_i.
\tag{9}
\]
The actual integral Tate coordinate is
\[
X(x,q)=\frac{x}{(1-x)^2}
+\sum_{\ell\ge1}\frac{\ell q^\ell}{1-q^\ell}
(x^\ell+x^{-\ell}-2).
\tag{10}
\]
For \(z=x-1\), its outgoing current acts by
\[
\mathcal R_X(u,v)
=\operatorname{Res}_{z=0}
X(1+z,q)(1+z)^{\operatorname{wt}u-1}Y(u,z)v\,dz.
\tag{11}
\]
This is an actual current action from [integral-chiral-evaluation.md](integral-chiral-evaluation.md#residue-and-hasse-compatibility), whose trace vanishes by the full period and node identities.

Let \(\Gamma_\alpha\) be the sum of these actual current chains for the fields in (9). Expanding (10) gives the literal state-current relation
\[
\boxed{d\Gamma_\alpha=\alpha\omega+\mathcal R_\alpha(q),}
\tag{12}
\]
where
\[
\begin{aligned}
\mathcal R_\alpha(q)=
\sum_i\sum_{\ell\ge1}
\frac{\ell q^\ell}{1-q^\ell}
\sum_{j\ge0}
\Bigl[
&\binom{h_i-1+\ell}{j}
+\binom{h_i-1-\ell}{j}\\
&-2\binom{h_i-1}{j}
\Bigr](u_i)_jv_i.
\end{aligned}
\tag{13}
\]
The \(j=0\) and \(j=1\) coefficients vanish exactly. The remaining \(j\)-sum is finite by state truncation; at a fixed \(q\)-jet the \(\ell\)-sum is finite as well. Every singular product and actual witness field remains.

The evaluator therefore gives
\[
\boxed{\mathsf Z(\mathcal R_\alpha)=-\alpha\,\mathsf Z(\omega).}
\tag{14}
\]
This is an evaluated consequence of the actual current chain (12), not a current relation inferred merely from a scalar trace equality.

Suppose \(p\mid\alpha\). Reducing (12) modulo \(p\) gives
\[
d\overline{\Gamma_\alpha}=\overline{\mathcal R_\alpha}.
\tag{15}
\]
Thus \(\overline{\Gamma_\alpha}\) is not automatically a cycle. A Bockstein construction which drops the right side of (15) loses the full Ward correction. Choosing the cofinite cutoff above all states occurring in (13) preserves that correction literally in \(B_{p,M}\); cofiniteness does not make it disappear.

The ordinary labelled circle source has a different differential, with \(d_\circ W=\alpha\omega\). There the reduction of \(W\) can be a cycle and its coefficient Bockstein can be \((\alpha/p)\omega\). Transferring that construction to the actual elliptic current source requires (12)–(15). The two sources are not silently identified.

## A normalized descendant row on the current-free branch

Assume \(S_1=0\), and write \(\alpha=2a\). The fact that \(a\in R\) follows directly from the full weight-two state row, as proved by the exterior branch: the lowest weight of \(u\circ v\) is \(\operatorname{wt}v+1\). Only vacuum-input rows with \(u\in S_2\) can contribute to weight two, and
\[
u\circ\mathbf1=Tu+2u.
\]

Absorb the scalar vacuum coefficients into their first inputs, and let \(U_2\) be the sum of those weight-two first inputs. The exact weight-two component of (9) gives
\[
2U_2=\alpha\omega,\qquad U_2=a\omega,
\tag{16}
\]
since the original seed is torsion-free. Remove precisely these labelled rows, retaining all the other original terms in a chain \(W'\). Then there is the full-state identity
\[
\boxed{d_\circ W'=-aT\omega.}
\tag{17}
\]
No quasiprimary projection or finite collection of zero-mode tests replaces this equality.

This is an actual normalized first-descendant relation with one fewer factor of two in its coefficient. It does not lower the coefficient of the selected ordinary zero mode, because
\[
o(T\omega)=-2L_0,\qquad
o(d_\circ W')=\alpha L_0.
\tag{18}
\]
At the fixed mode \(1\), the same full state relation does give
\[
\sum_{i\in W'}(u_i\circ v_i)_1=aT,
\tag{19}
\]
with every inhomogeneous source row retained. Any use of (19) in a physical bar comparison must carry those complete state rows and their endpoints; it is not permission to divide the earlier bar-three chain by two.

The elliptic lift of the removed vacuum-input rows has no \(q\)-correction: \((u_i)_j\mathbf1=0\) for \(j\ge0\). Consequently the actual remaining current chain satisfies
\[
\boxed{d\Gamma'=-aT\omega+\mathcal R_\alpha(q).}
\tag{20}
\]
Thus even this normalized descendant relation carries the same complete elliptic correction. Equations (17) and (20) isolate the precise extra relation that a divided holomorphic Bockstein would need to use.

## A cofinite module for the selected insertion

Let
\[
I=I_\omega,\qquad
L_e=S+\frac1{12}I,\qquad E_e=L_e/S,
\tag{21}
\]
with the original selected state \(e_\omega=\omega/12\). For \(J=J_{\mu,M}\), set
\[
\boxed{
N_{\mu,e}=J+\frac1{12}(J\cap I)\subset L_e.
}
\tag{22}
\]
Both ideals in the intersection retain their full state and coordinate closure. Hence (22) is an actual \(S\)-module, and
\[
J\cdot L_e\subset N_{\mu,e}
\tag{23}
\]
for every mode: a mode from \(J\) sends \(S\) into \(J\), and sends \(I/12\) into \((J\cap I)/12\). Therefore
\[
\boxed{L_e/N_{\mu,e}\text{ is an actual module for the cofinite VOA }S/J.}
\tag{24}
\]
This does not assert ordinary finite generation of the selected module or higher-current acyclicity.

The original mixed trace obeys
\[
\mathsf Z_e(N_{\mu,e})
\subset\frac{\mu}{12}R[[q]].
\tag{25}
\]
At a dyadic prime, \(\mu=16\) suffices for the raw one-\(e_\omega\) evaluator modulo four, with the original primal evaluator retained. Two raw \(e_\omega\) insertions require \(\mu=64\), since the full multipoint denominator is \(12^2\). These are coefficient precisions furnished by the actual lifted central ideals; they do not assume a quotient dual or a perfect physical propagator.

The relative \(K/R\)-valued evaluator alone can descend at lower precision. That weaker statement must be distinguished from a comparison retaining the primal vacuum, as follows.

## The additional primal kernel is explicit

The original map \(S\to L_e/N_{\mu,e}\) has kernel
\[
\boxed{
K_{\mu,e}=S\cap N_{\mu,e}
=J+\bigl((J\cap I):_S12\bigr),
}
\tag{26}
\]
where the colon consists of \(s\in S\) with \(12s\in J\cap I\). Thus the exact sequence is
\[
0\longrightarrow S/K_{\mu,e}
\longrightarrow L_e/N_{\mu,e}
\longrightarrow E_e/\operatorname{im}(N_{\mu,e})
\longrightarrow0.
\tag{27}
\]
Replacing its first term by \(S/J\) would omit \(K_{\mu,e}/J\). This additional module must remain in the derived current comparison.

The companion computes its actual low-grade normalization. Assume the residual dyadic case \(n\in R^\times\), choose \(\mu=2^r\), \(r\ge2\), and take the cutoff \(d>n+1\). Since
\[
\omega_3\omega=12n\,\mathbf1,\qquad
\omega_1u=nu\quad(u\in S_n),
\]
the ideal \(I_\omega\) contains \(12R\mathbf1\) in grade zero and all of \(S_n\) in grade \(n\). Therefore
\[
\begin{aligned}
K_{\mu,e,0}&=\frac{\mu}{12}R\mathbf1,\\
K_{\mu,e,n}&=\frac{\mu}{12}S_n,
\end{aligned}
\qquad
\boxed{
(K_{\mu,e}/J)_0\cong R/4R,\quad
(K_{\mu,e}/J)_n\cong S_n/4S_n.
}
\tag{28}
\]
The factor \(12\) has been retained; its odd factor is a unit only after the stated dyadic localization.

In grade \(n\), identifying
\[
(L_e/N_{\mu,e})_n\cong S_n/\mu S_n,
\qquad x/12\longmapsto x,
\]
makes the original primal map exactly multiplication by \(12\). Its kernel and cokernel are both \(S_n/4S_n\). In grade zero, modulus four kills the primal vacuum, modulus eight retains only a modulo-two vacuum, and modulus sixteen retains the required modulo-four vacuum. This is an actual endpoint calculation, not a hypothetical issue with an arbitrary integral model.

The original kernel coevaluation gives the exact selected value. Put \(\lambda=\mu/12\), and retain the original dual frame:
\[
k_n=\lambda\sum_i\varphi_i\otimes u_i.
\]
Its normalized Euler observation is
\[
\boxed{
\frac1\mu\sum_i\varphi_i\bigl(L_0(\lambda u_i)\bigr)
=\frac{nD}{12}\pmod R.
}
\tag{29}
\]
Thus the actual change-of-insertion kernel retains the selected residue at every precision. Increasing the precision does not make this canonical observation zero.

## What changes after the cofinite quotient

Choose the cutoff above every intermediate energy grade of the specified finite mode paths, and above the state weights in the retained circle and bar-three rows. The actual low-grade modules and all those path matrices are then unchanged. A state from \(J\) has mode action divisible by \(\mu\) whenever both the source and target grades are in that retained range, since its residual action lands in the ideal below its minimum weight.

Consequently ideal rows themselves have zero residual finite paired-mode and characteristic defects. The preexisting mixed Ward rows retain their original matrices and their defect
\[
e_2(R_0)-\operatorname{Tr}(CR_0).
\tag{30}
\]
The cofinite quotient does not change this expression for the preserved rows. The ninth-batch even observation of the specific corrected bar-three coherence is likewise transported unchanged; its full divided value has not thereby been proved zero.

These statements concern the fixed seed used to construct the quotient. A new refinement of that seed can alter the primal mode order and its row defects. The companion characteristic branch constructs such a refinement for primal state-current rows. It does not turn an original functional-dual cap into a primal mode word; the critical multiplication-by-twelve map and the kernel observation (29) still have to be retained for the refined seed.

A new filling could still arise through the actual ideal-current connecting term or the retained higher Tor. Equations (7)–(8), (26)–(29) specify where such a filling must enter. They also show why a connecting boundary whose evaluator is merely normalized by division transports the same marked class. Ordinary change to the quotient's own current algebra may identify degree-zero coinvariants, but it does not remove these higher coefficient terms.

The actual [own-current comparison](cofinite-current-comparison.md) also applies to the module (24). It retains a separate derived change-of-envelope correction, beginning with its enveloping-ideal conormal module. That correction is distinct from the coefficient kernel \(K_{\mu,e}/J\) in (26). Neither kernel is discarded, and the evaluated selected class is carried through the comparison with its original normalization.

The positive results are the trace-preserving divided insertion (3), the actual elliptic correction (12)–(13), the normalized full descendant relation (17), and the cofinite selected-module diagram (22)–(29). No new vanishing of the selected Bockstein is established. In the constructions completed here, the cofinite quotient retains the obstruction on an explicit vacuum and critical kernel.
