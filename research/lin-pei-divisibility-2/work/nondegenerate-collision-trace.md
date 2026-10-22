# Nondegenerate collision trace

Status: a canonical finite coefficient class from the corrected OPE trace state, an exact logarithmic extension separating the two dyadic conditions, and a precise integral crossing obstruction. An actual global sewing comparison and its cancellation from holomorphicity remain unproved. Written 2026-10-22.

## Scope

The target is still \(12\mid n\dim V_n\) for the full class in the [problem statement](../input/01-lin-pei-divisibility.md). The [coordinate hull theorem](../../lin-pei-divisibility/work/genus-zero-coordinate-hull.md#statement) already supplies the required DVR model \(M\) at two and three. Its invariant form \(B\) is integral and generically nondegenerate, and every graded piece is finite free of the original rank. It does not assert a perfect form. Put

\[
N=M^\vee
=\{v\in V_K:B(v,M)\subseteq R\}.
\tag{1}
\]

The canonical coevaluation belongs to \(M_h\otimes_RN_h\). The dual \(N\) is an \(M\)-module and is stable under the divided translation and positive Möbius operators. These are the available integral structures throughout this note.

The [square-zero example](square-zero-ope-model.md) shows why a construction using only integral OPE operations and scalar modularity is insufficient: it must exploit the generically nondegenerate form or another consequence of holomorphicity. The construction below uses that form, but does not yet prove the required consequence of holomorphicity.

## Finite coefficient class

Write \(d_n=\dim V_n\). The accepted [full grade trace Casimir](../../lin-pei-divisibility/work/full-grade-trace-casimir.md#exact-trace-state) is

\[
\kappa_n=(-1)^n\sum_{i,j,k\geq0}(-1)^j
 \bigl(E^{(k)}e_i\bigr)_{2n-j-k-3}E^{(j)}e^i
 \in N_2,
\qquad E^{(j)}=\frac{L_1^j}{j!},
\tag{2}
\]

where \(e_i,e^i\) are the canonical dual bases of \(M_n,N_n\). Its defining identity and critical specialization are

\[
B(\kappa_n,x)=\operatorname{Tr}_{V_n}x_1,
\qquad
\kappa_n=\frac{d_n}{12}\omega,
\qquad
B(\kappa_n,\omega)=n d_n.
\tag{3}
\]

The Möbius corrections in (2) are retained. The raw contraction without those corrections is not used.

There is a finite quotient on which the actual translation part of the cyclic action disappears. Set

\[
\mathcal Q
=N\Big/\sum_{j\geq1}T^{(j)}N,
\qquad
C=\mathcal Q_2=N_2/TN_1,
\qquad T^{(j)}=\frac{L_{-1}^j}{j!}.
\tag{4}
\]

The sum is homogeneous. The second equality uses \(N_0=R\mathbf1\) and \(T^{(2)}\mathbf1=0\). Thus \(C\) is a finite \(R\)-module; it need not be free. The divided-power identity \(T^{(i)}T^{(j)}=\binom{i+j}{i}T^{(i+j)}\) makes the quotient translation stable, and \(e^{xT}\) acts on it as the identity. Consequently the accepted translation-twisted cyclic action \(e^{xT}\sigma\) descends to the coefficient action \(\sigma\).

The functional

\[
\ell_\omega:C\longrightarrow R,
\qquad [v]\longmapsto B(v,\omega)
\tag{5}
\]

is integral and well-defined: \(\omega\in M_2\), and
\(B(Tv,\omega)=B(v,L_1\omega)=0\). More generally, the functional supported in weight two kills every positive divided translation.

Use the established [finite collision boundary](collision-finite-trace.md#a-finite-collision-boundary-retains-order-four)

\[
D=(\lambda^2-1)\subset\mathbb P^1_R,\quad
g(\lambda)=-\lambda^{-1},\quad
P=\Gamma(D,\omega(D)|_D),
\]

\[
\alpha=\left[\frac{d\lambda}{1-\lambda^2}\right],
\qquad
\beta=\left[\frac{\lambda\,d\lambda}{1-\lambda^2}\right].
\tag{6}
\]

Here \(g\alpha=-\alpha\), \(g\beta=\beta\), and \(\widehat H^0(C_4,P)=R/4R\,[\beta]\). Let \(C_4\) act trivially on \(C\). Then the class

\[
\mathfrak c_n
=[\,\overline{\kappa_n}\otimes\beta\,]
\in\widehat H^0(C_4,C\otimes_RP)
\tag{7}
\]

is canonical and integral. The equivariant functional
\(\ell_\omega\otimes(-\operatorname{Res}_D)\) sends it to

\[
n d_n\pmod{4R},
\tag{8}
\]

because \(\operatorname{Res}_D(\beta)=-1\). No identification \(N_h\simeq M_h\), inverse integral Gram matrix, or pair of independently closed trace loops is used.

This is a coefficient class obtained from an actual corrected OPE residue. Its geometric status must be stated precisely. Formula (7) is an external product of the local residue output with the boundary generator. It has not been identified with the image of the four-point OPE map, a global sewing cycle, or a class to which a holomorphic Ward cancellation applies. The unrestricted local residue complex already has \(\partial\Xi_n=\kappa_n\), and even has \(\partial[\mathbf1\otimes v\otimes z^{-1}]=v\) for every \(v\). Its local exactness cannot supply the missing global statement. In particular, (5) does not annihilate all local residue boundaries.

Thus (7) fixes a finite target and the exact desired coefficient. Proving that the relevant global sewing class is (7), and proving that it vanishes, remain separate tasks.

## Single trace and integral crossing

The possible \(d_h^2\) error can be eliminated algebraically. Let \(G=(B(e_i,e_j))\) be the Gram matrix on \(M_h\), and let \(e^i\) be its \(B\)-dual basis in \(N_h\). Contract the opposite legs of

\[
\sum_{i,j}e_i\otimes e^i\otimes e_j\otimes e^j.
\tag{9}
\]

The scalar is

\[
\sum_{i,j} B(e_i,e_j)B(e^i,e^j)
=\sum_{i,j}G_{ij}(G^{-1})_{ij}
=d_h.
\tag{10}
\]

This is one closed trace loop. Inserting the grade operator contributes \(h d_h\). The contractions here are the invariant pairings with their coordinate transport. Uncorrected finite-coordinate top OPE coefficients have descendant corrections; their opposite contraction is not automatically (10). The dual trace analysis records that distinction explicitly.

The integral crossing issue survives (10). In the parallelogram with points \(0,x,x+y,y\), color the states \(M,N,M,N\). The boundary \(\lambda=-1\) collides the two \(M\)-states, whereas \(\lambda=1\) collides the two \(N\)-states. Canonical evaluation makes the mixed \(M/N\) contraction integral; it does not make the normalized \(N/N\) two-point matrix \(G^{-1}\) integral. A generic-field equality of the two channels therefore does not by itself define an integral section across the merged boundary.

The [dual trace analysis](nondegenerate-trace-dual.md) gives two exact refinements. If \(J:M\hookrightarrow N\) is the invariant-form inclusion and \(\varepsilon=J(\mathbf1)\), the \(M\)-submodule of \(N\) generated by \(\varepsilon\) is exactly \(J(M)\). Module OPEs starting from this dual vacuum cannot generate missing classes in \(N/J(M)\). Also,

\[
h\,\operatorname{coev}(M_h)\in M_h\otimes_RJ(M_h)
\quad\Longleftrightarrow\quad
h\,(N_h/J(M_h))=0.
\tag{11}
\]

At a prime not dividing \(h\), this condition is precisely perfectness of the grade-\(h\) form. The coordinate hull does not provide (11).

Nor can the problem be removed by declaring \(N\) to be another integral VOA. Under the available divided Möbius stability, \(N\) is mode-closed if and only if \(N=M\). To see the nontrivial implication, for homogeneous \(a,b\in N_h\), invariance and the creation identity give

\[
B(a,b)
=(-1)^h\sum_{k\geq0}
 [\mathbf1]\bigl(E^{(k)}a\bigr)_{2h-k-1}b.
\tag{12}
\]

If \(N\) were mode-closed, its right side would lie in \(R\), since \(N_0=R\mathbf1\). Therefore \(B(N,N)\subseteq R\), whence \(N\subseteq N^\vee=M\). The opposite inclusion is already known.

These statements delimit the ordinary mixed-lattice crossing construction. They do not rule out a global construction using a discriminant complex, a relative duality object, or additional holomorphic sewing data.

## Global logarithmic extension

There is an exact finite extension that distinguishes parity from the second dyadic condition. Let

\[
E=\{0,\infty\},\qquad
L=H^0(\mathbb P^1_R,\omega(E+D)),
\qquad e=\frac{d\lambda}{\lambda}.
\tag{13}
\]

The module \(L\) is free with basis \(e,\alpha,\beta\), now regarded as actual rational differentials. Restricting their principal parts to \(D\) gives an equivariant exact sequence

\[
0\longrightarrow R_{\mathrm{sgn}}e
\longrightarrow L\longrightarrow P\longrightarrow0.
\tag{14}
\]

These assertions can be checked without separating the two branches of \(D\): use the common denominator \(\lambda(1-\lambda^2)\), whose numerators for the three basis elements span the polynomials of degree at most two.

Pullback gives the exact formulas

\[
ge=-e,\qquad g\alpha=-\alpha,\qquad g\beta=\beta+e.
\tag{15}
\]

Consequently

\[
L^{C_4}=R\eta,\qquad
\eta=e+2\beta
=d\log\!\left(\frac{\lambda}{1-\lambda^2}\right),
\qquad
N_4L=2R\eta.
\tag{16}
\]

For example, \(N_4\beta=2\eta\). The invariant rational function inside the logarithm explains the invariant differential, but does not imply that this differential is a cyclic norm.

Restriction sends \(\eta\) to \(2\beta\). The Tate exact sequence of (14) therefore contains the nonsplit scalar extension

\[
0\longrightarrow
R/2R\,[\eta]
\ \xrightarrow{\ \eta\mapsto2\beta\ }\quad
R/4R\,[\beta]
\ \xrightarrow{\ \beta\mapsto[e]\ }\quad
R/2R
\longrightarrow0.
\tag{17}
\]

The sign of the last generator is immaterial. Equivalently, for \(m\in R\):

*    The invariant boundary principal part \(m\beta\) has an invariant integral global logarithmic lift if and only if \(m\in2R\).
*    Its unique invariant lift is \((m/2)\eta\).
*    That lift belongs to \(N_4L\) if and only if \(m\in4R\).

Applying this to the scalar evaluation \(m=n d_n\) of (7) identifies two distinct obligations for a proposed global construction. Integral invariant extension supplies parity; a norm statement about that extension supplies divisibility by four. An unqualified assertion that the boundary form extends globally would not establish the full dyadic target.

This is consistent with the [branch logarithm calculation](nondegenerate-trace-dual.md): the integral branch-log lattice generated by \(d\log(1-\lambda)\) and \(d\log(1+\lambda)\) has invariant part \(2R\beta\). A symmetric determinant Ward form can retain one trace factor while still introducing an unwanted factor two. The primitive merged-boundary generator \(\beta\) requires control beyond separated-branch integral logarithmic residues.

## Threefold comparison

The corresponding finite extension at three has one obstruction instead of two. Use

\[
g(\lambda)=\frac1{1-\lambda},\quad
E_3=\{0,1,\infty\},\quad
D_3=(f),\quad f=\lambda^2-\lambda+1,
\]

\[
e_0=\frac{d\lambda}{\lambda},\quad
e_1=\frac{d\lambda}{\lambda-1},\quad
\alpha_3=\frac{d\lambda}{f},\quad
\beta_3=\frac{\lambda\,d\lambda}{f}.
\tag{18}
\]

The principal-part module \(P_3=\Gamma(D_3,\omega(D_3)|_{D_3})\) has basis \(\alpha_3,\beta_3\), on which \(C_3\) acts trivially, with residue traces \(0,1\). In \(L_3=H^0(\mathbb P^1_R,\omega(E_3+D_3))\), direct pullback gives

\[
ge_0=-e_1,\qquad ge_1=e_0-e_1,\qquad
g\alpha_3=\alpha_3,\qquad g\beta_3=\beta_3-e_1.
\tag{19}
\]

Thus

\[
L_3^{C_3}
=R\alpha_3\oplus R\eta_3,\qquad
\eta_3=e_0+e_1-3\beta_3,\qquad
N_3\beta_3=-\eta_3.
\tag{20}
\]

A pure scalar boundary \(m\beta_3\) has an invariant integral lift if and only if \(m\in3R\); its lift \(-(m/3)\eta_3\) is then already a norm. An analogous scalar image \(n d_n\beta_3\) would therefore require only this extension criterion for the three-primary target.

There is an essential geometric limitation: \(D_3\) is the fixed-point divisor of the threefold action inside the open three-point shape space. It is not a collision divisor. No pole of an actual OPE has been asserted on \(D_3\); inserting \(1/f\) by hand is not a sewing construction. A use of (18)–(20) would need a justified fixed-point or duality kernel.

## Remaining comparison

The finite class (7) has the desired moment and uses the true corrected nondegenerate OPE trace. The one-loop contraction (10) avoids a rank square, while (11)–(12) explain why canonical duality alone does not make crossing integral. The global extension (14) identifies exactly the parity and norm statements needed at two; (18)–(20) give the distinct threefold behavior.

The unresolved step is an actual integral sewing or duality construction that identifies its scalar boundary with \(n d_n\beta\), controls the mixed-lattice discriminant contribution, and proves the relevant norm or extension statement from holomorphicity. No such construction or cancellation is inferred from the local external product, from generic crossing, or from the logarithmic exact sequence alone. The universal divisibility remains open in this approach, and no target counterexample is supplied.

The subsequent [global collision descent](global-collision-descent.md) supplies an actual global balanced Ward trace and genuine Lefschetz kernels for both boundary generators. Their composite preserves the single scalar moment, but its cyclic structure is established only on the scalar output, not on the original mixed-dual sewing input. A single integral Ward relation proves that \(L_0P_n\) cannot descend unchanged to the vacuum line. The geometric kernel is therefore available; the corrected insertion, invariant extension and norm cancellation remain missing.
