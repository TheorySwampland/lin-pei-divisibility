# Charged exterior norm return

Author derivation, 2026-10-27, batch 42. The [entry](../ENTRY.md) and current next step were read in full. The entire mixed charged convolution admits an actual exterior-square transfer before any neutral coevaluation is cleared. An integral operator built from the permutation reflection splits its exterior correction into twice an actual return and a specified reflection commutator. This is a norm identity on the complete mode carrier, including both original coefficient extractions and every positive charged level.

The resulting formula is not a universal divisibility proof. Its remaining term contains a physical neutral square and an actual reflection boundary. The selected square on both physical paths, the opposite-top contribution, and the corrections \(\Omega\) and \(e_2\) are matched explicitly below. The conductor statement uses literal three-sector maps, or the displayed integral operator premise; it does not require an integral full magnetic state algebra and does not divide a Gram-normalized Tate class.

## Actual complete mode carrier

Use

\[
h=nm,\qquad N=2h,\qquad H=P^+_h,
\qquad \mathcal U=\bigoplus_{a=0}^{2N}U_a,
\qquad W=H\otimes\mathcal U.
\tag{1}
\]

Choose the original invariant-form dual charged top bases \(u_k\in H\) and \(v^j\in P^-_h\). Write \(r\) for the actual neutral reflection on \(\mathcal U\), and also for \(1_H\otimes r\) on \(W\). For \(0\le a\le2N\), \(0\le i\le N\), define the operator on \(H\otimes U_a\) by its \(H\)-matrix blocks:

\[
\boxed{
(K_{a,i})_{jk}
=(-1)^h(v^j)_{N-a+i-1}(u_k)_{a-i-1}.}
\tag{2}
\]

Its literal path is

\[
U_a\xrightarrow{\ (u_k)_{a-i-1}\ }
P^+_{h+i}
\xrightarrow{\ (v^j)_{N-a+i-1}\ }U_a.
\tag{3}
\]

There is one dual charged-top insertion and no neutral inverse Gram matrix in (2). Extend each operator by zero on the other neutral grades, and set

\[
\begin{aligned}
K(x,y)&=\sum_{a=0}^{2N}\sum_{i=0}^{N}x^ay^iK_{a,i},\\
S_{a,i}&=\operatorname{Tr}_H K_{a,i},\qquad
S(x,y)=\operatorname{Tr}_H K(x,y),\\
\mathfrak e_N(F)&=[x^Ny^N]F-[x^{2N}y^0]F.
\end{aligned}
\tag{4}
\]

The finite truncation contains every term required by \(\mathfrak e_N\). The actual two-mode trace identities give, coefficient by coefficient,

\[
\boxed{
\mathcal C(x,y)=\operatorname{Tr}_{\mathcal U}K(x,y),\qquad
\mathcal R(x,y)=\operatorname{Tr}_{\mathcal U}(rK(x,y)).}
\tag{5}
\]

Consequently the complete original defect is

\[
\frac{E_0}{m}
=\mathfrak e_N\operatorname{Tr}_H
\left((\operatorname{Tr}_{\mathcal U}K)
(\operatorname{Tr}_{\mathcal U}(rK))\right).
\tag{6}
\]

Equation (6) is the original mixed \(\mathcal C\mathcal R\) convolution, not the unreflected square or one central summand.

## Mixed partial trace identity

For any operator \(A\) on \(W\), define the integral exterior derivation

\[
\mathfrak d(A)(w\wedge z)=Aw\wedge z+w\wedge Az.
\tag{7}
\]

The partial interchange of the two \(H\) factors induces the integral involution

\[
\iota_H((a\otimes u)\wedge(b\otimes v))
=(b\otimes u)\wedge(a\otimes v)
\quad\text{on }\bigwedge^2W.
\tag{8}
\]

It is defined on the exterior quotient; no rational symmetrizer is used. The [marked-square comparison](charged-marked-square-return.md#integral-partial-interchange) supplies the analogous unmarked identity. With the actual reflection mark, the complete mixed version is

\[
\boxed{
\begin{aligned}
&\operatorname{Tr}_H\left(
(\operatorname{Tr}_{\mathcal U}K)
(\operatorname{Tr}_{\mathcal U}(rK))\right)\\
&\qquad=\operatorname{Tr}_{\mathcal U}(rS^2)
+\operatorname{Tr}_{\wedge^2W}
\left(\iota_H\mathfrak d(r)\bigwedge^2K\right).
\end{aligned}}
\tag{9}
\]

Here \(K\) may be the full polynomial matrix (4). To prove (9), on \(W^{\otimes2}\) let \(s_H,s_{\mathcal U}\) be the two partial interchanges, \(s=s_Hs_{\mathcal U}\), and \(r_1,r_2\) the reflections on the two neutral factors. The two scalar terms in (9) are respectively the traces of \(s_Hr_2(K\otimes K)\) and \(s_{\mathcal U}r_2(K\otimes K)\). Conjugation by \(s\) permits replacing \(r_2\) by \(r_1\) in their difference. Thus twice that difference is

\[
\operatorname{Tr}_{W^{\otimes2}}
\left(s_H(1-s)(r_1+r_2)(K\otimes K)\right),
\tag{10}
\]

which is twice the exterior trace in (9). Cancellation of this equality over the characteristic-zero field proves (9). Every displayed side is an integral polynomial in the matrices, so (9) introduces no division into its lattice application.

Put

\[
\begin{aligned}
\mathcal P
&=\mathfrak e_N\operatorname{Tr}_{\mathcal U}(rS^2),\\
\mathcal X
&=\mathfrak e_N\operatorname{Tr}_{\wedge^2W}
\left(\iota_H\mathfrak d(r)\bigwedge^2K\right).
\end{aligned}
\tag{11}
\]

Then (6) and (9) give \(E_0/m=\mathcal P+\mathcal X\). The physical-grade term is explicitly

\[
\boxed{
\mathcal P
=\sum_{i=0}^{N}
\operatorname{Tr}_{U_h}(rS_{h,i}S_{h,N-i})
-\operatorname{Tr}_{U_N}(rS_{N,0}^{2}).}
\tag{12}
\]

In particular, the positive-level partners \(i\ne h\) remain. The exterior term likewise retains all pairs \(a+b=N\) and \(a+b=2N\): the integral decomposition
\(\wedge^2W=\bigoplus_a\wedge^2(H\otimes U_a)\oplus\bigoplus_{a<b}(H\otimes U_a)\otimes(H\otimes U_b)\)
has their original coefficient weights. No diagonal-grade approximation occurs in (11).

## Integral permutation norm

Now use the actual canonical neutral lattice

\[
U_R=(S_R^{\otimes m})^{C_m}.
\tag{13}
\]

A homogeneous seed basis gives its necklace basis. The physical reflection permutes that basis with fixed necklaces and exchanged chiral pairs. On \(\mathcal U_R\), let \(f\) project onto the span of the fixed basis vectors, and let \(e\) project onto one chosen basis vector from each exchanged pair. Extend both by \(1_H\) on \(W_R\). They are integral grade-preserving projections satisfying

\[
f^2=f,\qquad rf=fr=f,\qquad
e+rer=1-f.
\tag{14}
\]

The map \(f\) is a basis projection. It is not the rational reflection projector \((1+r)/2\), and no orthogonality for the invariant form is asserted. Write \(R_2=\wedge^2r\). Define the following explicit integral operator on the same exterior lattice:

\[
\boxed{
\mathcal B_r
=\mathfrak d(re)+\mathfrak d(f)\mathfrak d(e)
+\bigwedge^2f.}
\tag{15}
\]

Then

\[
\boxed{
\mathfrak d(r)=\mathcal B_r+R_2\mathcal B_rR_2.}
\tag{16}
\]

This is an integral conjugation norm identity. To check it, the first summand and its conjugate add to
\(\mathfrak d(re+er)=\mathfrak d(r)-\mathfrak d(f)\).
The second pair adds to

\[
\mathfrak d(f)\mathfrak d(1-f)
=2\mathfrak d(f)-\mathfrak d(f)^2
=\mathfrak d(f)-2\bigwedge^2f,
\tag{17}
\]

where \(\mathfrak d(f)^2=\mathfrak d(f)+2\wedge^2f\) follows from \(f^2=f\). The last pair is \(2\wedge^2f\), proving (16). All operators in (15) act only on the neutral tensor positions, so

\[
[\mathcal B_r,\iota_H]=0,
\qquad [R_2,\iota_H]=0.
\tag{18}
\]

The choice of one member of each pair affects the norm preimage \(\mathcal B_r\). The complete sum (16), and hence the final scalar, is independent of that choice. The construction uses no inverse Gram matrix and no conductor for a half-projector.

## Complete norm and boundary

Define the two actual four-mode returns

\[
\boxed{
\begin{aligned}
\Psi
&=\mathfrak e_N\operatorname{Tr}_{\wedge^2W}
\left(\mathcal B_r\iota_H\bigwedge^2K\right),\\
\mathcal O
&=\mathfrak e_N\operatorname{Tr}_{\wedge^2W}
\left(\mathcal B_r\iota_H
\left[\bigwedge^2(rKr)-\bigwedge^2K\right]\right).
\end{aligned}}
\tag{19}
\]

Trace cyclicity, (16), and (18) prove

\[
\mathcal X=2\Psi+\mathcal O,
\qquad
\boxed{\frac{E_0}{m}=\mathcal P+\mathcal O+2\Psi.}
\tag{20}
\]

This is the whole coefficient-extracted identity. It gives an actual factor of two for the norm part, while retaining the difference between the two evaluator placements in \(\mathcal O\).

The boundary in (19) is an actual mode commutator. Put

\[
\Delta K=rKr-K=[r,K]r.
\tag{21}
\]

For operators \(A,B\), write
\(\wedge^2(A,B)(w\wedge z)=Aw\wedge Bz+Bw\wedge Az\).
Then the exact expansion is

\[
\bigwedge^2(rKr)-\bigwedge^2K
=\bigwedge^2(K,\Delta K)+\bigwedge^2\Delta K.
\tag{22}
\]

Thus \(\mathcal O\) involves the actual reflected two-mode words, including their quadratic boundary term. It is not inferred to vanish from coevaluation symmetry. Likewise, the norm identity (16) does not make \(\mathfrak d(r)\) an even matrix.

## Selected conductor and physical path

Let \(c=\pi^d\). A sufficient literal hypothesis is the finite three-sector map package of [the canonical top construction](permutation-top-lattice.md#integral-three-sector-construction): choose finite free neutral and charged lattices for every path (3), take \(u_k\) in the positive top lattice and \(cv^j\) in the negative top lattice, and require the displayed creation and annihilation maps to preserve those lattices. Require the canonical neutral reflection and necklace projections (14) to preserve the chosen neutral lattice. Then

\[
cK_{a,i}\in\operatorname{End}_R(H_R\otimes(U_R)_a)
\tag{23}
\]

for every required index. The displayed operator condition (23) itself is sufficient for (24) below. A bound only on the traced matrices \(\mathcal C_{a,i},\mathcal R_{a,i}\) does not establish (23).

Every scalar in (19)–(20) is homogeneous quadratic in this integral operator, and \(\mathcal B_r\) is integral. Consequently

\[
\boxed{c^2\mathcal P,\quad c^2\Psi,\quad c^2\mathcal O\in R.}
\tag{24}
\]

This does not assert a universal bound on \(d\). It establishes the complete comparison at the selected conductor whenever its literal map premise holds, without demanding integral action of every fused state on the full magnetic extension.

For the comparison with the selected relative square, retain both actual paths

\[
U_h\longrightarrow P^+_N\longrightarrow U_h,
\qquad
P^-_h\longrightarrow U_N\longrightarrow P^-_h.
\tag{25}
\]

On \(K_{\rm sel}=U_h\oplus P^-_h\), put

\[
\begin{aligned}
(T_{\rm sel})_0
&=(-1)^h r\sum_j(v^j)_{N-1}(u_j)_{-1}-D r,\\
(T_{\rm sel})_-
&=(-1)^{h+1}\sum_j(v^j)_{N-1}r(u_j)_{-1}+I,
\qquad D=\dim H.
\end{aligned}
\tag{26}
\]

The same literal three-sector map package controls both lines, giving \(cT_{\rm sel}\) integral. The neutral operator premise (23) alone need not control the second path in (25); that path remains a separate requirement for this comparison.

Here is an explicit matching with the exterior relative carrier, rather than only an equality of final scalar traces. Let \(\mathscr L_+\) and \(\mathscr L_-\) have blocks

\[
(-1)^h r(v^j)_{N-1}(u_k)_{-1},
\qquad
(-1)^h(v^j)_{N-1}r(u_k)_{-1}
\tag{27}
\]

on \(H\otimes U_h\) and \(H\otimes P^-_h\), respectively. Put
\(\mathscr L_{\rm rel}=\mathscr L_+\oplus(-\mathscr L_-)\),
\(M=\mathcal R_{h,h}-\mathcal R_{N,0}\), and
\(J=D r\oplus(-I)\).
Actual cyclicity and adjointness give

\[
\operatorname{Tr}_{K_{\rm sel}}\mathscr L_{\rm rel}=M,
\qquad
\operatorname{Tr}_H\mathscr L_{\rm rel}=T_{\rm sel}+J.
\tag{28}
\]

Both identities and the marked versions are derived in [the actual marked-square record](charged-marked-square-return.md). In particular, define

\[
\begin{aligned}
\mathcal E_{\rm rel}
&=\operatorname{Tr}_{\wedge^2(H\otimes K_{\rm sel})}
(\iota_H\wedge^2\mathscr L_{\rm rel}),\\
\mathcal B_{\rm rel}
&=\mathcal U_N-\mathcal V_N
+\operatorname{Tr}_H(\mathcal R_{N,0}M)
+\mathcal E_{\rm rel}
+\operatorname{Tr}_{K_{\rm sel}}(T_{\rm sel}J)-e_2(J).
\end{aligned}
\tag{29}
\]

The paired sums \(\mathcal U_N,\mathcal V_N\) are the complete ones in [the relative Frobenius identity](charged-relative-frobenius.md#exact-square-and-secondary-term). With \(q=\operatorname{Tr}T_{\rm sel}\), \(V=\operatorname{Tr}J\), and \(\mathcal Q_{\rm sel}=\operatorname{Tr}(T_{\rm sel}^2)\), the exact comparison is

\[
\boxed{
\begin{aligned}
\mathcal B_{\rm rel}&=\Omega+e_2(T_{\rm sel})+Vq,\\
\mathcal Q_{\rm sel}+\Xi+V^2+2\mathcal B_{\rm rel}
&=\mathcal P+\mathcal O+2\Psi.
\end{aligned}}
\tag{30}
\]

Thus both selected paths and every original coefficient contribute to the same comparison. The term \(\mathcal P\) is not silently identified with \(\mathcal Q_{\rm sel}\): it contains the additional positive-level pairs in (12) and one reflection in its physical square.

Since the actual vacuum correction satisfies \(V\in2\mathbb Z\), equations (24)–(30), under the common map premise, give

\[
\boxed{
\begin{aligned}
c^2\frac{E_0}{m}
&\equiv c^2(\mathcal P+\mathcal O)+2c^2\Psi\pmod{4R},\\
c^2(\mathcal Q_{\rm sel}+\Xi+2\Omega+2e_2(T_{\rm sel}))
&\equiv c^2(\mathcal P+\mathcal O)+2c^2\Psi\pmod{4R},\\
c^2(\mathcal Q_{\rm sel}+\Xi)
&\equiv c^2(\mathcal P+\mathcal O)\pmod{2R}.
\end{aligned}}
\tag{31}
\]

The first line is also the exact equality (20) reduced modulo four. The second and third are the matching with the actual marked-square route. They preserve \(\Omega\), \(e_2\), and the stress-square contributions contained in these actual mode words.

## Relation to actual singular return

The boundary in (21) has a direct mode interpretation. Over the coefficient field, let \(F_{jk}=B(u_j,\sigma u_k)\), and write \(t_H\) for transpose in the reflected top form \(F\). For an arbitrary integer \(i\), put

\[
p=N-a+i-1,\quad q=a-i-1,\quad i^*=2a-N-i.
\tag{32}
\]

Reflection of the charged fields, followed by their actual commutator, gives the block identity

\[
\boxed{
\begin{aligned}
rK_{a,i}r&=(K_{a,i^*})^{t_H}
+\sum_{\ell=0}^{N-1}\binom p\ell\mathcal A_{a,\ell},\\
(\mathcal A_{a,\ell})_{jk}
&=(-1)^h\sum_{l,t}(F^{-1})_{jl}F_{tk}
\,o((u_l)_\ell v^t)\big|_{U_a}.
\end{aligned}}
\tag{33}
\]

Indeed, the reflected block is
\((-1)^h\sum_{l,t}(F^{-1})_{jl}F_{tk}(u_l)_p(v^t)_q\),
while the transposed partner reverses these two modes. Their difference is precisely the displayed VOA commutator. If \(i^*<0\), its charged intermediate grade lies below the top and that partner is zero. If \(i^*\ge0\), it remains. Formula (33) is an identity over the field, not an assertion that the form transpose is integral: the conductor proof uses the original expressions \(K\) and \(rKr\), so no extra inverse \(F\) is introduced.

At \(a=h,i=0\), both mode indices in (32) are \(h-1\). This is the actual top product appearing in [the four-top crossing](charged-four-top-crossing.md). Inside the entire coefficient extraction it pairs with \((h,N)\) in the first sum and \((3h,0)\) in the second. A relation for that top product therefore controls a specified placement in (19), rather than the whole boundary by itself. The neutral lower returns, the same-charge correction when present, and the other positive-level partners must still be retained.

## Remaining combined relation

The new norm identity is (16), and its complete actual application is (20). Under the stated map premise, the first arithmetic question becomes

\[
c^2(\mathcal P+\mathcal O)\in2R.
\tag{34}
\]

If this holds, the next factor requires the actual half-return
\(c^2(\mathcal P+\mathcal O)/2+c^2\Psi\) to be even. Equation (31) identifies that secondary question with the retained selected correction; it does not discard \(\Omega\) or \(e_2\).

No universal proof of (34), no uniform three-sector conductor, and no full magnetic integral model have been established here. The gain is a complete integral mode carrier and an explicit norm plus reflection-boundary identity before original Gram clearing. Its selected normalization \(c^2\) is obtained directly from the actual maps. The original tensor normalization used in the necklace Tate formula remains a different construction and is never divided to obtain (31). The universal Lin–Pei proposition remains unresolved.
