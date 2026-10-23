# Native cyclic lift period

Status: an actual all-degree Hochschild bar maps into the global unit-path collision sector. Its natural allowed-unit insertion is computed on every path: it is a homotopy for multiplication by the scalar denominator, and its square is nonzero. On the actual colored primitive, the same operation identifies the first proposed mixed-identity defect with the integral lift-period. An explicit homotopy on a free carrier resolution identifies that period with the degree-two unit-path class retained by the selected cofiber. This supplies a native OPE representative and a concrete comparison obstruction, rather than a Connes operator asserted on the current complex. The full native cyclic enhancement remains unconstructed. Written 2026-10-23.

## The actual sector

The [entry](../ENTRY.md) was reread in full, continuing from `9e0a74f`. Retain

\[
I_0=dR\mathbf1,\qquad M=U/C,
\qquad v\in U_k,\quad k>0,\quad d\bar v=0.
\tag{1}
\]

All coefficient rings below may be extended to the accepted separated-mark ring at a fixed sewing truncation. The scalar \(d\) is retained as the generator of the allowed scalar-state lattice. A current labelled by \(d\mathbf1\) is not replaced by an unrestricted unit current.

Use the actual integral global kernels

\[
H_t(z)=Z(z/t)-Z(z),
\quad
K_t(z,w)=Z(z/w)-Z(z)+Z(w)-Z(t).
\tag{2}
\]

The full residue calculations below are proved in [the Cauchy unit-path comparison](cauchy-unit-path-comparison.md). They concern the constructed integral global collision diagram, including its node sewing and specified old-source chains. They do not assert that this displayed diagram already computes the entire integral Beilinson–Drinfeld chiral homology complex.

## An associative bar inside the unit-path sector

For a coefficient \(u\in M\), let \(T_n(u)\) have \(n\) integrated labels \(d\mathbf1\), main coefficient \(\epsilon u\), auxiliary vacuum, and kernel

\[
F_n(z_1,\ldots,z_n)
=K_t(z_1,z_2)\cdots K_t(z_{n-1},z_n)H_t(z_n).
\tag{3}
\]

Put \(T_0(u)=\epsilon u\otimes\mathbf1\). The actual scalar fields have only their \((-1)\)-product. Their complete marked and diagonal residues give

\[
\boxed{
bT_n(u)=
\begin{cases}
dT_{n-1}(u),&n>0\text{ even},\\
0,&n\text{ odd}.
\end{cases}}
\tag{4}
\]

For clarity, the contributions for \(n\ge2\) are the first-main face \(+d\), the last-auxiliary face \((-1)^n d\), and the adjacent collision faces \(\sum_{i=1}^{n-1}(-1)^i d\). Interior and last-main residues are zero, as are nonadjacent scalar collision faces. Their sum is (4). At \(n=1\), the two marked actions cancel. These are actual scalar OPE and kernel identities, not a Lie-algebra exterior-power substitution.

There is consequently an explicit associative comparison. Let

\[
\mathcal A_d=R[e]/(e^2-de),
\tag{5}
\]

and give \(M\) its symmetric \(\mathcal A_d\)-bimodule structure through \(e\mapsto d\). This is the unitization of the nonunital scalar-state algebra \(dR\), with \(e\) the retained label. Its normalized Hochschild chain module is

\[
C_n(\mathcal A_d,M)=M\otimes(Re)^{\otimes n}.
\]

The Hochschild boundary on \(u|e|\cdots|e\) is multiplication by
\(d\sum_{i=0}^n(-1)^i\), exactly as in (4). Therefore

\[
\boxed{
u|e|\cdots|e\longmapsto T_n(u)
}
\tag{6}
\]

is an actual integral chain map in every degree. It uses the true scalar state-product \((d\mathbf1)_{-1}(d\mathbf1)=d(d\mathbf1)\). It is not an algebra map sending a global current to an element of its enveloping algebra: that different multiplication has not been identified with the state-product collision.

The map is injective on this path carrier. Antisymmetrize the scalar kernel over the integrated variables and take the successive auxiliary residues in the reverse path order. Only the identity path contributes, with value one. The resulting functional respects the field-permutation relation, kills exact scalar differentials, and returns \(u\). No division by \(n!\) is used, including at two and three.

In particular, the homology of this actual path subcomplex is

\[
H_0=M,\qquad H_{2r+1}=M/dM,\qquad
H_{2r}=M[d]\quad(r\ge1).
\tag{7}
\]

Other colored or nonunit chains can change its image in the larger collision homology. Formula (7) is a calculation of the specified embedded subcomplex, not a survival assertion in the full native object.

## Allowed-unit insertion is not Connes rotation

Define the actual operation \(S_d\) by prepending a label \(d\mathbf1\) and multiplying the kernel by \(K_t(z_{\rm new},z_1)\). On paths,

\[
S_dT_n(u)=T_{n+1}(u).
\]

Equation (4) proves

\[
\boxed{bS_d+S_db=d\,\mathrm{id}\quad\text{in positive degree}.}
\tag{8}
\]

There is a degree-zero exception: both terms on \(T_0\) are zero. The positive-degree truncation is a subcomplex because \(bT_1=0\).

Even after restricting coefficients to \(M[d]\), so that (8) becomes anticommutation, the second mixed identity fails:

\[
\boxed{S_d^2T_1(u)=T_3(u)\ne0\quad(u\ne0).}
\tag{9}
\]

The ordered residue just described detects the right-hand side as \(u\). On the path subcomplex with coefficient module \(M[d]\), every differential in (4) is zero, so this defect is not a boundary within that restricted sector either. In the larger coefficient module or collision diagram, additional boundaries remain possible. Thus insertion of the allowed unit, even with its correct global kernel and torsion coefficient, is not itself a strict Connes operator.

There is an exact comparison recording both identities. Let \(C\) be the positive-degree path complex and take the Moore cone

\[
\mathcal M_d=\operatorname{Cone}(d:C\to C),
\qquad D(x,y)=(bx+dy,-by).
\]

The degree-one operator

\[
E(x,y)=(0,x)
\]

satisfies

\[
DE+ED=d\,\mathrm{id},\qquad E^2=0.
\tag{10}
\]

The actual unit insertion gives the chain map

\[
\boxed{
F:\mathcal M_d\longrightarrow C,
\qquad F(x,y)=x+S_dy.
}
\tag{11}
\]

Indeed, (8) gives \(bF=FD\). Its exact compatibility defect with the degree-one operators is

\[
\boxed{FE-S_dF=-S_d^2\operatorname{pr}_2.}
\tag{12}
\]

After reduction modulo \(d\), the source of (11), equipped with \(E\), is a genuine mixed complex. The target equipped with the raw insertion \(S_d\) is not, and (9)–(12) give a detected obstruction to calling (11) a mixed comparison. This construction introduces neither division by \(d\) nor a Connes operator on the full chiral complex.

## The colored primitive supplies the missing degree

Return to the integral colored primitive from [the preceding construction](colored-unit-current-primitive.md). In the relative cone it is

\[
\widehat P(v)=(P(v),-\Omega(v)),
\qquad b\widehat P(v)=\sigma(\bar v)=T_1(\bar v).
\tag{13}
\]

The same actual operation defines

\[
Z_d(\bar v)=S_d\sigma(\bar v)=T_2(\bar v),
\qquad R_d(v)=S_dP(v).
\]

The ternary kernel is \(K_t(x,y)G_t(y,z)\), where \(G_t\) is the genuine colored primitive kernel. Its full residue calculation gives

\[
bR_d(v)=dP(v)-Z_d(\bar v)+O_d(\bar v).
\tag{14}
\]

Here \(O_d\) is an actual old degree-two collision chain. It has a diagonal pole, so it is not silently treated as an old Chevalley chain. Adjoin this specified chain to the old source, with its computed differential. In the case \(d\bar v=0\), it is a cycle. With

\[
\widehat R_d(v)=(R_d(v),-O_d(\bar v)),
\]

equation (14) becomes the exact relative identity

\[
\boxed{
b\widehat R_d(v)=\widehat P(dv)-Z_d(\bar v),
\qquad bZ_d(\bar v)=0.
}
\tag{15}
\]

The first term is the actual lift-period chain: \(dv\in C\), so its boundary is zero, but its integrated dual label is retained in \(U\). Hence

\[
\boxed{[Z_d(\bar v)]=[\widehat P(dv)]\in H_2(Y),}
\tag{16}
\]

where \(Y\) denotes this precisely enlarged relative collision diagram.

The proposed mixed identity on the primitive is therefore not an unspecified condition. With \(S_d\widehat P=\widehat R_d\), it is

\[
\boxed{
bS_d\widehat P+S_db\widehat P
=\widehat P(dv).
}
\tag{17}
\]

Its defect is exactly the integral lift-period. If all dual positions are instead quotiented to \(M\), then \(P(dv)=0\) as a chain and (17) vanishes on this displayed input. That changes the coefficient model. It does not remove the square defect (9), the cyclic root relations, or the arithmetic pairing comparison.

## An explicit representative of the cofiber obstruction

The preceding relation gives a concrete homotopy on the free carrier resolution. Let

\[
L_2=R\xrightarrow{d}L_1=R,
\qquad H_1(L)=R/dR,
\]

and define the actual endpoint map

\[
f:L\longrightarrow Y,
\qquad f_1(1)=\sigma(\bar v),\quad f_2(1)=0.
\tag{18}
\]

It is a chain map because \(d\bar v=0\). Define the degree-one homotopy

\[
H_1(1)=\widehat P(v),\qquad
H_2(1)=-\widehat R_d(v).
\]

Using (13) and (15), one obtains

\[
\boxed{
g=f-(bH+H\partial_L),\qquad
g_1=0,\qquad g_2(1)=-Z_d(\bar v).
}
\tag{19}
\]

Thus the actual native endpoint map is explicitly homotopic, on its free resolution, to a map concentrated in degree two whose value is the unit-insertion class. The cone isomorphism is \((y,l)\mapsto(y+H(l),l)\). Consequently,

\[
\boxed{
H_2\operatorname{Cone}(f)
\cong
\frac{H_2(Y)\oplus R}
{\langle([Z_d(\bar v)],d)\rangle}.
}
\tag{20}
\]

It sits in the exact sequence

\[
0\longrightarrow H_2(Y)
\longrightarrow H_2\operatorname{Cone}(f)
\longrightarrow R/dR\longrightarrow0.
\]

The derived lift obstruction is therefore represented by

\[
\boxed{[Z_d(\bar v)]\pmod{dH_2(Y)}.}
\tag{21}
\]

This identifies the earlier abstract lift-period extension with an actual OPE unit-path class. The chosen source is \(R/dR\) mapping to the endpoint carrier. If \(\bar v\) has a smaller annihilator, (21) is the obstruction for this specified source; no smaller scalar label or cancellation of the resulting factor is inferred.

If the allowed linking normalization assigns \(\mu\) to this endpoint and \(d\mu=0\), the selected cofiber still has the closed map

\[
\widehat\mu:\operatorname{Cone}(f)\longrightarrow(F/R)[2],
\qquad \widehat\mu_2(y,r)=r\mu.
\tag{22}
\]

It evaluates \((-\widehat P(v),1)\) to \(\mu\). The presentation (20) retains the actual class \(Z_d\); (22) kills pure \(Y\)-classes rather than claiming they vanish. In particular, vanishing or divisibility of (21) alone would not prove \(\mu=0\). The native normalization-preserving comparison remains additional.

The degree distinction is now explicit. The candidate image of \(B\sigma\) is the degree-two chain \(Z_d\). The candidate image of \(BP\) is the degree-three chain \(\widehat R_d\), whose boundary is given by (15). The normalized cofiber period is in degree two because of the source resolution and cone shift in (18)–(22), not because \(BP\) was relabelled as a degree-two chain.

## Further cyclic identities have concrete defects

The [native face test](native-cyclic-face-test.md) gives two independent checks on a strict cyclic construction. Constant unit insertion has zero collision residue and therefore is not the required degeneracy. Cauchy unit insertion repairs the residue but gives

\[
b[D_{\epsilon v};\mathbf1\otimes\mathbf1]
=i_{\rm aux}(v)-i_{\rm main}(v).
\tag{23}
\]

This difference of root copies is nonzero even when both use torsion coefficients. Root transport must therefore be included in a cyclic comparison; it is not an identity of the current chain modules.

Nor can one replace the full collision differential by the bar differential of the ordinary normal product. The actual one-dual-color associator on the conformal vector is

\[
\operatorname{Assoc}(\omega,\omega,\epsilon\omega)
=\epsilon\left(2L_{-3}^2\mathbf1
+4L_{-4}L_{-2}\mathbf1+cL_{-6}\mathbf1\right).
\tag{24}
\]

Applying \(L_6\) to its uncolored state gives \(56c+35c^2/2=672n(15n+2)\ne0\) at \(c=24n\). Thus the naive normal-product Hochschild differential fails to square to zero on actual inputs. The full OPE collision differential remains valid; its additional faces cannot be discarded to impose a strict associative model.

Root rotation also needs actual deck data. For \(L(x,y)=K(x,y)-H(x)\) and \(\mathcal G(x,y)=H(y)L(x,y)\), re-rooting at \(y\) uses \((x,y,t)\mapsto(1/y,x/y,t/y)\). The scalar pullback is

\[
\rho\mathcal G=
\bigl(Z(x/y)-Z(x/t)\bigr)L(y,x),
\qquad
(\rho\mathcal G)(x,Qy)-(\rho\mathcal G)(x,y)=L(y,x).
\tag{24a}
\]

The anomaly has auxiliary residue \(-1\), so it cannot be discarded as an old kernel. The exact Fay correction is

\[
\rho\mathcal G+\bigl(Z(y)-Z(t)\bigr)L(y,x)
=P(t)-P(x/y).
\tag{24b}
\]

The right-hand side is global and has only a moving-diagonal double pole. The correction summand itself is not global; this is therefore explicit deck compatibility data, not already a cyclic root map or an old-source homotopy. It explains why a root permutation must be lifted with its coordinate and deck terms rather than applied to state tensors alone.

There is also a genuine relative mixed comparison on the current side. The [current coefficient bar](current-coefficient-cyclic-bar.md) constructs the actual bimodule \(\mathsf N=\mathsf M\otimes U(\mathfrak g)\), its square-zero associative extension, and the old-source map. It gives integral current-to-bar maps through degree two and a genuine Connes operator there. Extending that map to the actual primitive is exactly the bar filling

\[
bp=z_\sigma+f\Phi_1(\Omega).
\tag{25}
\]

The small scalar/dual-current subdiagram detects the absolute logarithmic class \(-\bar v\,dc\); survival after the other current and old-source relations remains unproved. Equation (25) is a concrete additional OPE comparison, not supplied by the current antisymmetrization. If filled, it defines \(B(P,-\Omega)\) in that relative mixed bar with the correct degree-three boundary. It still needs comparison with the native punctured-normalization bimodule.

## The scalar Tate comparison now includes its deck homotopy

The separate [Tate deck cyclic lift](tate-deck-cyclic-lift.md) advances the scalar data used in the comparison. At \(p=2,3\), it constructs actual normalized negative cyclic chains

\[
X=\chi(G)+F\star\chi(t),\qquad
J=A,\qquad DX=0,\quad(T-1)X=DJ.
\tag{26}
\]

Here \(T(G)=tG\), \(T(Z)=Z-1\), \(F\) is an explicit finite lift of \(Z^p-1\), and \(A\) lifts \(\chi(tG)-\chi(t)-\chi(G)\). The integral shuffle and cyclic-shuffle product supplies the chain identities. The full nodal branch chains vanish, and the deck homotopy can be normalized compatibly with them.

For the actual endpoint coefficient \(f=f_{2,n+1}(t,Q)\), the fixed-connection scalar obstruction is \((\partial_tf)v_0\). It vanishes at even dyadic weights with \(2v_0=0\), so the actual moving coefficient has a scalar Tate cyclic lift there. The nodal derivative obstructs the same fixed-connection lift for nonzero three-torsion coefficients and for odd dyadic weights. A separately specified gauge-conjugate cyclic model handles a general geometric unit \(f\), but its connection has not been identified with the native VOA coefficient connection.

These are actual scalar bar/deck results. They do not repair (9), identify the root copies in (23), supply (25), or identify the scalar bar with the native chiral complex. The substantive native result of this note is the all-degree unit-path comparison (6) and the explicit OPE-to-cofiber homotopy (19), with its detected mixed-identity and square defects. No selected phase is declared zero.
