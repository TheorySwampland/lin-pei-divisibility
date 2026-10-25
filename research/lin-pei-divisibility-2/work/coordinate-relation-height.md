# Coordinate relation height

Research date: 2026-10-25. The [entry](../ENTRY.md) and latest research checkpoint were read. The actual coordinate quotient is a finite module over a divided-power algebra, but a finite presentation over that algebra would obstruct the desired cofiniteness. If the actual Frobenius tower vanishes eventually, its relation module must contain a new independent vacuum relation at every sufficiently large Frobenius height. This identifies an unavoidable requirement on a recursive nonconformal witness construction; it does not assert those witnesses exist.

## The actual finite module presentation

Use the selected model and notation of the [coordinate Frobenius theorem](coordinate-frobenius-tower.md). Over the residue field \(k\) of characteristic \(p\), put

\[
A=(H/C_2(H))\otimes_Rk,
\qquad
D=\Gamma_k(x)
=k[z_0,z_1,\ldots]/(z_r^p:r\ge0),
\quad \deg z_r=2p^r.
\tag{1}
\]

The action sends \(z_r\) to the actual class \(\overline\gamma_{p^r}\). The bounded nonconformal monomials \(u_\alpha\), including \(u_0=1\), give the actual finite graded free presentation

\[
0\longrightarrow K_V\longrightarrow
F=\bigoplus_\alpha D e_\alpha
\longrightarrow A\longrightarrow0,
\qquad e_\alpha\longmapsto u_\alpha.
\tag{2}
\]

The vacuum basis vector \(e_0\) is the unique vector of generating weight zero; every other generating weight is positive. The kernel \(K_V\) retains the full actual nonconformal relation space. Neither finite generation of \(K_V\) nor finite presentation of \(A\) has been proved by the earlier surjection.

## Finite presentation forces a surviving tail

**Proposition.** A nonzero finitely presented graded \(D\)-module cannot be finite-dimensional over \(k\). More precisely, for some \(s\), it has the form

\[
M\cong M_{<s}\otimes_k D_{\ge s},
\qquad
D_{\ge s}=k[z_s,z_{s+1},\ldots]/(z_r^p),
\tag{3}
\]

where \(M_{<s}\) is a nonzero finite-dimensional graded \(k\)-space carrying the action of \(D_{<s}=k[z_0,\ldots,z_{s-1}]/(z_r^p)\).

**Proof.** Choose a finite homogeneous presentation matrix. Its finitely many entries use only finitely many of the variables \(z_r\); choose \(s\) beyond all of them. Since \(D=D_{<s}\otimes_kD_{\ge s}\), the presentation is obtained from its matrix over \(D_{<s}\) by the faithfully flat extension tensoring with \(D_{\ge s}\). Taking its cokernel gives (3). The first factor is finite-dimensional because \(D_{<s}\) is; it is nonzero because the extension is faithful. The second factor has one basis vector in each degree \(2p^s m\), \(m\ge0\). \(\square\)

In particular,

\[
H_M(t)=\frac{H_{M_{<s}}(t)}{1-t^{2p^s}}.
\tag{4}
\]

Its graded dimensions are eventually periodic and nonzero along at least one arithmetic progression. This is an elementary instance of the divided-power module behavior studied by [Nagpal–Snowden, *The module theory of divided power algebras*, §8](https://arxiv.org/abs/1606.03431); the tail splitting above supplies the full argument needed here.

Applied to the actual nonzero module \(A\), whose vacuum survives, this gives

\[
\boxed{
A\text{ finite-dimensional}
\ \Longrightarrow\
K_V\text{ is not finitely generated over }D.}
\tag{5}
\]

Thus replacing the missing tower theorem by a finite-relation or Noetherian closure assertion would have the opposite effect. Finite algebra generation over \(D\), finite module generation over \(D\), and finite module presentation over \(D\) are distinct claims; only the middle one is supplied by (2).

## A new vacuum relation at every vanished height

Let \(\mathfrak m=(z_0,z_1,\ldots)\subseteq D\). Project a relation in \(K_V\subseteq F\) to its coefficient of \(e_0\). This coefficient belongs to \(\mathfrak m\): a nonzero constant coefficient would give a nonzero relation in the vacuum grade, where \(A_0=k\). Consequently there is a well-defined map

\[
\rho:K_V/\mathfrak mK_V\longrightarrow
\mathfrak m/\mathfrak m^2
=\bigoplus_{r\ge0}k\,z_r.
\tag{6}
\]

Whenever an actual tower class vanishes, its literal relation has

\[
\overline\gamma_{p^r}=0
\quad\Longrightarrow\quad
z_r e_0\in K_V,
\qquad \rho(z_r e_0)=z_r.
\tag{7}
\]

Relations (7) at distinct heights are therefore independent in \(K_V/\mathfrak mK_V\). Multiplying lower-height relations by arbitrary divided-power coefficients cannot generate them: projection of \(\mathfrak mK_V\) lands in \(\mathfrak m^2\), while every \(z_r\) survives among the indecomposables.

There is also a precise homological form. Tensoring (2) with \(k=D/\mathfrak m\) identifies \(\operatorname{Tor}_1^D(k,A)\) with the kernel of \(K_V/\mathfrak mK_V\to F/\mathfrak mF\). The relations \(z_r e_0\) lie in that kernel. Hence

\[
\boxed{
\overline\gamma_{p^r}=0
\ \Longrightarrow\
\dim_k\operatorname{Tor}_1^D(k,A)_{2p^r}\ge1.}
\tag{8}
\]

In particular, eventual tower vanishing requires infinitely many independent first relations, with at least one in each degree \(2p^r\) beyond the vanishing threshold. These relations may arise from a single uniform vertex-algebra construction using varying modes or divided operations. The conclusion only excludes producing the entire family from a fixed finite list by the existing divided-coordinate multiplication alone.

This theorem concerns the actual presentation (2), rather than an auxiliary algebra proposed as a VOA model. It does not contradict strong rationality of the generic VOA: after inverting \(p\), the divided-power algebra becomes the ordinary polynomial algebra and all the separate digit generators become scalar multiples of powers of \(x\). The missing characteristic-\(p\) relations are precisely what that generic specialization forgets. A successful recursive nonconformal witness must create the independent relations in (7), while preserving their actual \(C_2(H)+\pi H\) membership.
