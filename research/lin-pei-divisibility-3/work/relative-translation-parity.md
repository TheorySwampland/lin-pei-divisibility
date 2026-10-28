# Relative translation homology and the critical symmetric square

The actual relative-translation Koszul complex has an explicit homology at total degree \(2n\). Its degree-zero homology is the kernel of the original adjoint relative translation, with a nondegenerate symmetric form. The critical \(\operatorname{Sym}^2V_n\) component maps injectively into this homology through the actual relative highest-weight projection. Thus the translation differential does not remove that component or turn its pairing into an alternating one.

The construction retains every diagonal \(\operatorname{Aut}(V)\) multiplicity, every descendant string, and all off-critical bidegrees. It gives an exact boundary for this particular Koszul mechanism, not a proof of the remaining parity. These are author derivations awaiting independent review.

## The actual relative Möbius algebra

Write \(T=L_{-1}\), \(F=L_1\), and put \(W=V\otimes V\), graded by total conformal weight. Use the original tensor-product invariant form \(B_W=B_V\otimes B_V\), with \(B_V(\mathbf1,\mathbf1)=1\). The algebraic invariant-form facts used here are symmetry and \(L_m^\dagger=L_{-m}\); see [Carpi–Kawahigashi–Longo–Weiner, version 4, §4.3, equation (80) and Proposition 4.6](https://arxiv.org/html/1503.01260v4#S4.SS3). Those statements do not assume unitarity. Define

\[
\mathsf D=T\otimes I-I\otimes T,\qquad
\mathsf F=F\otimes I-I\otimes F,\qquad
\mathsf H=L_0\otimes I+I\otimes L_0.
\tag{1}
\]

These are genuine VOA-derived operators, satisfying

\[
\boxed{
[\mathsf F,\mathsf D]=2\mathsf H,\qquad
[\mathsf H,\mathsf D]=\mathsf D,\qquad
[\mathsf H,\mathsf F]=-\mathsf F,
\qquad \mathsf D^\dagger=\mathsf F.
}
\tag{2}
\]

Let \(\sigma\) swap the tensor factors. It is a selfadjoint isometry and anticommutes with both \(\mathsf D\) and \(\mathsf F\). Every operator in (1), the swap, and the form commute with diagonal VOA automorphisms.

Relative translation is not itself a square-zero operator. Its actual one-generator Koszul complex in total degree \(N\) is

\[
\mathcal C_N:\quad
W_{N-1}\otimes\varepsilon\xrightarrow{\ \mathsf D\ }W_N,
\tag{3}
\]

in cohomological degrees \(-1,0\), with the exterior generator \(\varepsilon\) assigned conformal weight one. The swap acts as \(-\sigma\) on the domain and as \(\sigma\) on the target, making (3) equivariant. This ghost sign is forced by \(\sigma\mathsf D=-\mathsf D\sigma\), rather than chosen to alter a trace.

## Exact homology and the symmetric projection

For \(N\ge2\), \(\mathsf D:W_{N-1}\to W_N\) is injective and

\[
\boxed{
H^{-1}(\mathcal C_N)=0,
\qquad
H^0(\mathcal C_N)\simeq
K_N:=\ker(\mathsf F:W_N\to W_{N-1}),
\qquad
W_N=\mathsf DW_{N-1}\perp K_N.
}
\tag{4}
\]

The only translation kernel in the full graded space is the vacuum in degree zero. It gives the separate exception \(H^{-1}(\mathcal C_1)=\mathbb C\varepsilon\).

One proof uses the ordinary positive-weight Möbius decomposition, conjugated by the original isometry \(I\otimes(-1)^{L_0}\), which takes diagonal translation to (1). More explicitly, on a relative lowest-weight vector of weight \(r>0\),

\[
\mathsf F\mathsf D^j x
=j(2r+j-1)\mathsf D^{j-1}x.
\tag{5}
\]

All displayed scalars are nonzero in characteristic zero. The vacuum is the only weight-zero string, and it is trivial. Grade-by-grade elimination using (5) gives the decomposition, without assuming a unitary structure on \(V\).

The full projection is

\[
\boxed{
\Pi_N=
\sum_{j=0}^{N-1}
\frac{(-1)^j}{\binom{2N-2}{j}}
\mathsf D^{[j]}\mathsf F^{[j]}.
}
\tag{6}
\]

Here \(X^{[j]}=X^j/j!\). The operator fixes \(K_N\), kills \(\mathsf DW_{N-1}\), is selfadjoint for the original form, and commutes with \(\sigma\). Consequently the induced form on \(K_N\), and separately on its two swap eigenspaces, is nondegenerate and symmetric. This is the form on the canonical orthogonal representative of each homology class: the unprojected form on \(W_N\) does not itself descend through the quotient by \(\mathsf DW_{N-1}\). Formula (6) records the original rational denominators; it is not an integral saturation statement.

## The retained character

Put \(A(q)=\sum_{r\ge0}d_rq^r\), where \(d_r=\dim V_r\). If \(a_N=[q^N]A(q)^2\), exactness in (4) gives, for \(N\ge2\),

\[
\dim K_N=a_N-a_{N-1}.
\]

Since translation reverses swap parity, the swap trace has a plus sign between adjacent grades. Including the vacuum exception gives

\[
\boxed{
\sum_{N\ge0}\dim K_Nq^N=(1-q)A(q)^2+q,
\qquad
\sum_{N\ge0}\operatorname{Tr}_{K_N}(\sigma)q^N
=(1+q)A(q^2)-q.
}
\tag{7}
\]

In particular, at the requested total degree,

\[
\boxed{
\operatorname{Tr}_{K_{2n}}\sigma=d_n,
\qquad
\dim K_{2n}^{\pm}
=\frac{a_{2n}-a_{2n-1}\pm d_n}{2}.
}
\tag{8}
\]

Thus the critical seed dimension survives as the exact swap character of the homology. It is not annihilated by the descendant cancellation.

The parity needed for the two numbers in (8) to be integers is automatic: \(a_{2n}\equiv d_n\pmod2\) and \(a_{2n-1}\equiv0\pmod2\), by pairing the unequal bidegrees in \(W\). Thus that integrality adds no congruence on \(d_n\).

## The full Möbius multiplicity

Define the actual quasiprimary space

\[
P_r=\ker(L_1:V_r\longrightarrow V_{r-1}),\qquad r\ge1.
\tag{9}
\]

The positive-weight Möbius decomposition is

\[
V=\mathbb C\mathbf1\ \oplus\!
\bigoplus_{r\ge1}\bigoplus_{j\ge0}T^jP_r.
\tag{10}
\]

For completeness, \(L_1V_1=0\) follows by pairing with \(T\mathbf1=0\). Inductively, the previously constructed descendant strings in grade \(r\) are nondegenerate: on a string beginning in \(P_s\),

\[
B_V(T^j x,T^j y)=j!(2s)_j B_V(x,y),
\qquad x,y\in P_s.
\tag{11}
\]

Here \((a)_j=a(a+1)\cdots(a+j-1)\), and \((a)_0=1\). Their orthogonal complement is precisely \(P_r\), which is therefore nondegenerate. Different starting weights give orthogonal strings at any common grade. This proves (10) and its nondegeneracy directly from the Möbius relations and the original form; no unitary decomposition theorem is needed. Every summand is preserved by diagonal \(\operatorname{Aut}(V)\), with its complete multiplicity space.

For \(x\in P_r\), \(y\in P_s\), \(r,s>0\), define the actual relative quasiprimary state

\[
\boxed{
\mathcal Q_{r,s,k}(x,y)=
\sum_{j=0}^k
\binom{2r+k-1}{k-j}
\binom{2s+k-1}{j}
T^jx\otimes T^{k-j}y.
}
\tag{12}
\]

Its weight is \(r+s+k\). If \(c_j\) denotes its displayed coefficient, then

\[
c_{j+1}(j+1)(2r+j)
=c_j(k-j)(2s+k-j-1).
\]

This is exactly the cancellation in \(\mathsf F\mathcal Q_{r,s,k}=0\). Swap acts by

\[
\sigma\mathcal Q_{r,s,k}(x,y)
=\mathcal Q_{s,r,k}(y,x),
\tag{13}
\]

with no additional sign depending on \(k\). For each ordered pair of strings, these quasiprimary states and all their \(\mathsf D\)-descendants give the whole tensor product: at excess grade \(k\), both sides have \(k+1\) copies of \(P_r\otimes P_s\), and the distinct relative starting weights are orthogonal and nondegenerate by (5).

Consequently the complete equivariant decomposition, for \(N>0\), is

\[
\boxed{
\begin{aligned}
K_N^+&\simeq P_N
\oplus\!\bigoplus_{\substack{1\le r<s\\r+s\le N}}P_r\otimes P_s
\oplus\!\bigoplus_{1\le r\le N/2}\operatorname{Sym}^2P_r,\\
K_N^-&\simeq P_N
\oplus\!\bigoplus_{\substack{1\le r<s\\r+s\le N}}P_r\otimes P_s
\oplus\!\bigoplus_{1\le r\le N/2}\Lambda^2P_r.
\end{aligned}
}
\tag{14}
\]

The \(P_N\) summands come from \(\mathbf1\otimes P_N\) and \(P_N\otimes\mathbf1\). The unequal-string summands come from the two ordered pairs, with \(k=N-r-s\), and the equal-string summands have \(k=N-2r\). This retains arbitrary \(\operatorname{Aut}(V)\) representations and multiplicities. In particular, taking an exterior square of a multiplicity space does not make its induced bilinear form alternating: the form inherited from the tensor square is symmetric on both swap eigenspaces.

## The critical injection with its exact Gram factor

Take \(1\le r,s\le n\), and put

\[
u=n-r,\qquad v=n-s,\qquad k=u+v=2n-r-s,
\qquad b_{r,s,k}=\binom{4n-2}{k}.
\]

The actual projection of a middle-bidegree descendant is

\[
\boxed{
\Pi_{2n}\bigl(T^ux\otimes T^vy\bigr)
=\frac{\mathcal Q_{r,s,k}(x,y)}{b_{r,s,k}}.
}
\tag{15}
\]

To obtain both the coefficient and the form, write

\[
A_j=j!(2r)_j(k-j)!(2s)_{k-j}.
\]

The coefficients in (12) satisfy \(c_jA_j=(2r)_k(2s)_k\), independently of \(j\). Vandermonde's identity also gives

\[
\sum_{j=0}^k c_j
=\binom{2r+2s+2k-2}{k}=b_{r,s,k}.
\]

Thus the full Gram contraction, including every bidegree in (12), is

\[
\begin{aligned}
&B_W\!\left(\mathcal Q_{r,s,k}(x,y),
\mathcal Q_{r,s,k}(x',y')\right)\\
&\qquad=(2r)_k(2s)_k b_{r,s,k}
B_V(x,x')B_V(y,y').
\end{aligned}
\tag{16}
\]

Pairing a single middle-bidegree tensor with (12) has coefficient \((2r)_k(2s)_k\), which proves (15). In particular the exact pullback form is

\[
\boxed{
\begin{aligned}
&B_W\!\left(\Pi_{2n}(T^ux\otimes T^vy),
\Pi_{2n}(T^ux'\otimes T^vy')\right)\\
&\qquad=\kappa_{r,s,k}
B_V(x,x')B_V(y,y'),\\
&\kappa_{r,s,k}
=\frac{(2r)_k(2s)_k}{\binom{4n-2}{k}}.
\end{aligned}
}
\tag{17}
\]

Relative to the original form on that middle-bidegree summand, the factor is

\[
\boxed{
\rho_{r,s}^{(n)}
=\frac{(2r)_k(2s)_k}
{\binom{4n-2}{k}\,u!(2r)_u\,v!(2s)_v}.
}
\tag{18}
\]

These nonzero positive rational factors describe scalar Gram conversions; they do not assert positivity of \(B_V\), and they have not been replaced by one. Distinct ordered pairs of strings are orthogonal. Equations (15)–(18) therefore prove the equivariant, nondegenerate injections

\[
\boxed{
\operatorname{Sym}^2V_n\hookrightarrow K_{2n}^+,
\qquad
\Lambda^2V_n\hookrightarrow K_{2n}^-.
}
\tag{19}
\]

Every middle-degree multiplicity survives. Additional homology comes from the vacuum pair and from pairs with one starting weight greater than \(n\); it does not cancel the images in (19).

In particular, on the actual quasiprimary square \(P_n\otimes P_n\), one has \(u=v=k=0\), so \(\Pi_{2n}\) is the identity and \(\kappa=\rho=1\). Thus any later critical OPE or Chevalley–Eilenberg construction on \(P_n\) meets its original tensor-square pairing inside this homology. The remaining quasiprimary squares and descendant pairs retain the explicit factors (17) and (18).

## The derived duality sign

Use the cochain-dual convention \((\mathcal C_N^\vee)^j=\operatorname{Hom}(\mathcal C_N^{-j},\mathbb C)\), with the Hom differential. The dual complex lies in degrees \(0,1\), and its differential identifies with \(-\mathsf F\) under the original forms. The map

\[
\mathcal C_N\longrightarrow\mathcal C_N^\vee,
\qquad
\phi^0=B_{W_N}\Pi_N,
\qquad \phi^{-1}=0,
\tag{20}
\]

is a chain map: \(\Pi_N\mathsf D=0\) and \(\mathsf F\Pi_N=0\). It is a quasi-isomorphism because its map on the only homology is the nondegenerate form on \(K_N\). Its transpose sign is \(+1\), since \(\Pi_N^\dagger=\Pi_N\). Thus this is an actual symmetric self-duality of the derived complex.

The exterior generator in (3) does not change that sign on degree-zero homology. If \(K_N\ne0\), an odd-shift self-duality \(\mathcal C_N\simeq\mathcal C_N^\vee[1]\) is impossible: their nonzero cohomology lies in different degrees. An unshifted alternating self-duality would require an additional skew pairing on \(K_N\); none is supplied by the Koszul differential and the original contragredient form.

There is also an exact boundary for all complete relative-coordinate returns. Normal ordering with (2) expresses any degree-zero word in \(\mathsf D,\mathsf F,\mathsf H\) as a sum of \(\mathsf D^j p_j(\mathsf H)\mathsf F^j\). Compression by \(\Pi_N\) kills every \(j>0\) term and evaluates the remaining polynomial at \(N\). Including \(\sigma\) therefore gives

\[
\boxed{
\Pi_N\bigl\langle\mathsf D,\mathsf F,\mathsf H,\sigma\bigr\rangle_0\Pi_N
=\operatorname{span}_{\mathbb C}\{I_{K_N},\sigma|_{K_N}\}.
}
\tag{21}
\]

Both operators are selfadjoint for the original complex bilinear form. Hence the skew-adjoint part of this compressed algebra is zero. The identity includes arbitrary complete excursions through other conformal weights; no truncated descendant path or chosen matrix algebra is used. Full VOA OPE operations can lie outside this relative-coordinate algebra, and (21) makes no assertion about them.

## The arithmetic normalization boundary

On the descendant string \(\mathsf D^{N-r}K_r\subset W_N\), \(1\le r<N\), the eigenvalue of \(\mathsf D\mathsf F\) is

\[
\lambda_r=(N-r)(N+r-1).
\]

It is zero on \(K_N\). Therefore the following identity has literal integer polynomial coefficients:

\[
\boxed{
\prod_{r=1}^{N-1}\left(\lambda_r I-\mathsf D\mathsf F\right)
=(2N-2)!\,\Pi_N.
}
\tag{22}
\]

Indeed \(\prod_{r=1}^{N-1}\lambda_r=(2N-2)!\). Equation (22) produces a scaled projection on any supplied \(\mathsf D,\mathsf F\)-stable lattice; it does not establish the existence or perfectness of such a lattice. At \(N=2n\), the scale is \((4n-2)!\), which is even for every \(n\ge1\). Clearing the displayed denominators therefore cannot silently be treated as a perfect unscaled pairing at the prime two. Neither the exact form (17) nor the complex (20) supplies the missing integral self-duality.

## Scope of the magnetic comparison

The [actual magnetic block](magnetic-clifford-boundary.md#the-even-commutator-boundary) uses, on seed total degree \(2n\),

\[
g(a_r\otimes b_s)=(-1)^{n+r}b_s\otimes a_r.
\tag{23}
\]

Its common middle bidegree has \(r=s=n\), where \(g=\sigma\), so the residual \(\operatorname{Sym}^2V_n\) and \(\Lambda^2V_n\) are the literal spaces used in (19). The comparison in this note is confined to that common carrier. The off-critical magnetic embeddings retain the phases in (23).

In particular, extending the displayed action to adjacent grades gives

\[
g\mathsf D=-(T\otimes I+I\otimes T)g.
\tag{24}
\]

Thus (3) is the complex for ordinary swap and is not a magnetic-equivariant complex with its original differential. The projection (15) need not preserve a magnetic eigenspace off the middle bidegree.

For an explicit check on any proposed phase transport, put \(J=i^{L_0\otimes I}\). On \(W_{2n}\), \(g=J\sigma J^{-1}\), but its pullback form is

\[
B_W(Jx,Jy)=B_W\!\left(x,(-1)^{L_0\otimes I}y\right).
\tag{25}
\]

This is a symmetric form with a bidegree-dependent sign, not an isometry of the original tensor form. On the middle bidegree its factor is \((-1)^n\). No phase-transported differential or pairing is substituted into (3)–(22).

## Research consequence

The complete relative-translation Koszul mechanism has computable homology and a symmetric derived duality. It retains the full critical symmetric square with the Gram factor (18), and retains \(\operatorname{Sym}^2P_n\) without any rescaling. Its complete relative-coordinate returns have zero skew-adjoint part after passage to homology. This gives an exact boundary for the proposed translation route while preserving a concrete carrier for further full OPE operations. The residual magnetic parity and the universal divisibility target remain unresolved.
