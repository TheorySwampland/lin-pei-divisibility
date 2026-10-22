# Three-primary radical and conformal descent

Research date: 2026-10-23. The [entry](../ENTRY.md) and the committed [three-primary sewing relation](primary-sewing-relation.md) were reread in full. Their results are accepted. The scope remains every strongly rational holomorphic VOA in the stated class, without unitarity or a perfect integral pairing. No individual family or earlier result is rechecked.

There is a new positive structure under the hypothetical failure \(3\nmid n\dim V_n\). The actual radical quotient, after dividing its grading by three, has a conformal vector supplied by an integral negative-coordinate distribution. Its central charge is \(8n\) in the residue field, and its induced form is normalized, invariant, and nondegenerate in every grade. Separately, the actual bilinear trace Casimir gives canonical identities between the pairing layers. These identities show exactly how higher-layer ranks survive in the original conformal line. Neither result yet contradicts the hypothetical failure.

## The hypothetical degeneration

Let \(R\) be the supplied DVR at three, \(K\) its fraction field, \(\pi\) a uniformizer, and \(k=R/\pi R\) its residue field. Write

\[
12=\epsilon\pi^e,\qquad \epsilon\in R^\times,
\qquad e=v_\pi(3).
\tag{1}
\]

Let \(M\) be the accepted coordinate hull, \(B\) its normalized invariant form, and \(N=M^\vee\) its pairing-dual lattice. Put \(D=\dim V_n\), and assume throughout this note that

\[
3\nmid nD.
\tag{2}
\]

In particular, \(n,D\in R^\times\). The accepted holomorphic trace Casimir is

\[
\kappa_n=\frac D{12}\omega\in N_2,
\qquad
B(\kappa_n,w)=\operatorname{Tr}_{M_n}o_n(w)
\quad(w\in M_2).
\tag{3}
\]

Its opposite-field action gives \(L_mM\subseteq M\cap3N\) for every integer \(m\). Consequently every ordinary Virasoro mode acts by zero on

\[
\mathcal Q=(M\otimes_R k)/\operatorname{rad}B.
\tag{4}
\]

This quotient is nonzero because \(B(\mathbf1,\mathbf1)=1\). It is supported in old grades divisible by three. The accepted deflation is the graded vertex algebra

\[
\mathcal W_h=\mathcal Q_{3h},\qquad
a'_r=a_{3r+2},\qquad
T'^{(j)}=T^{(3j)}.
\tag{5}
\]

Equivalently, \(Y_{\mathcal Q}(a,z)=Y_{\mathcal W}(a,z^3)\). The starting result did not supply a conformal vector for (5). The next calculation does.

## An actual conformal vector

Use the actual state

\[
u=\frac{L_{-2}^3\mathbf1}{3}\in M_6.
\tag{6}
\]

Its state-lattice membership is important. It follows from the accepted [negative-coordinate calculation](higher-zhu-relative-trace.md#the-first-divided-energy-operators-in-the-mode-order): the integral distribution

\[
Q_3=-\frac{L_{-2}^3}{6}+\frac{L_{-4}L_{-2}}2
\]

satisfies \(u=-2Q_3\mathbf1+L_{-4}L_{-2}\mathbf1\). Thus every mode of \(u\) preserves \(M\) and descends to (4). An integral zero-mode statement alone would not have sufficed.

Set

\[
\boxed{\quad \nu=-[u]\in\mathcal W_2,
\qquad L'_m=\nu'_{m+1}=-u_{3m+5}.\quad}
\tag{7}
\]

We prove the translation, grading, and self-OPE identities as actual operator statements on the whole quotient.

### Translation and grading

Put

\[
A(z)=\sum_{i\le-2}L_i z^{-i-2},\qquad
B_+(z)=\sum_{i\ge-1}L_i z^{-i-2}.
\]

Iterated normal ordering gives the exact identity

\[
Y(L_{-2}^3\mathbf1,z)
=A^3+3A^2B_++3AB_+^2+B_+^3.
\tag{8}
\]

In its coefficient of \(z^{-3}\), the first term contributes nothing and the last contributes only \(L_{-1}^3\). Therefore

\[
u_2=\frac{L_{-1}^3}{3}
 +[z^{-3}](A^2B_++AB_+^2).
\tag{9}
\]

The second term is an integral sum of nonempty words in ordinary Virasoro modes and vanishes on \(\mathcal Q\). Since \(L_{-1}^3/3=2T^{(3)}\), equations (5), (7), and (9) give

\[
\boxed{L'_{-1}=T'.}
\tag{10}
\]

This proves translation on every state, rather than only on \(\nu\).

For the grading operator, the accepted [divided Virasoro formula](../../lin-pei-divisibility/work/divided-virasoro-trace.md#integral-cubic-operator) is

\[
u_5=
\frac{H(H+2)(H+4)}3
 +\sum_{m\ge1}(2H-m+4)L_{-m}L_m+\mathcal T,
\qquad H=L_0,
\tag{11}
\]

where \(\mathcal T\) is an integral sum of nonempty ordinary Virasoro words. Every sum is finite on a fixed grade. On old grade \(3h\), its scalar term is

\[
h(3h+2)(3h+4)\equiv-h\pmod3.
\]

The remaining words vanish on \(\mathcal Q\). Hence

\[
\boxed{L'_0|_{\mathcal W_h}=hI.}
\tag{12}
\]

The corresponding positive Möbius identity is \(L'_1=L_1^{(3)}\), where \(L_1^{(3)}=L_1^3/3!\) is the supplied divided operator. It also follows directly from adjoints. Writing \(E^{(j)}=L_1^j/j!\), ordinary Virasoro commutation gives

\[
\begin{aligned}
E^{(1)}u&=(3L_{-2}L_{-3}-L_{-5})\mathbf1,&
E^{(2)}u&=6(L_{-4}+L_{-2}^2)\mathbf1,\\
E^{(3)}u&=16L_{-3}\mathbf1,&
E^{(4)}u&=16\omega,
\end{aligned}
\qquad E^{(j)}u=0\ (j\ge5).
\tag{12a}
\]

All these states vanish in \(\mathcal Q\). The original integral mode-adjoint formula therefore gives \(u_2^\dagger=u_8\) on that quotient. Taking adjoints in (9), using \((T^{(3)})^\dagger=E^{(3)}\), proves \(u_8=2E^{(3)}\), and hence the claimed identity for \(L'_1\).

### The central coefficient

The exact vacuum coefficient is

\[
\begin{aligned}
u_{11}u
&=\frac{c(c^2+348c+15992)}{12}\mathbf1\\
&=16n(72n^2+1044n+1999)\mathbf1
\equiv n\mathbf1\pmod3,
\qquad c=24n.
\end{aligned}
\tag{13}
\]

Here is a short finite calculation of that coefficient. Put \(v=L_{-2}^3\mathbf1\). In the vacuum output of \([z^{-12}]Y(v,z)v\), every term with a leftmost negative mode vanishes. Sorting the remaining \(B_+^3\) terms gives

\[
\bigl(L_2^3+54L_2L_4+27L_3^2+408L_6\bigr)v.
\tag{14}
\]

The four respective vacuum coefficients are

\[
\frac34c(c+8)(c+16),\qquad
\frac12c(9c+48),\qquad30c,\qquad24c.
\tag{15}
\]

Substitution in (14) and division by nine proves (13). This uses only the ordinary Virasoro commutator and the vacuum relations.

By (10) and (12), \(\nu'_0\nu=T'\nu\) and \(\nu'_1\nu=2\nu\). Nonnegative grading gives \(\nu'_j\nu=0\) for \(j\ge4\). Equation (13) gives \(\nu'_3\nu=n\mathbf1\); skew symmetry then gives \(2\nu'_2\nu=0\). Thus

\[
\nu'_0\nu=T'\nu,\quad
\nu'_1\nu=2\nu,\quad
\nu'_2\nu=0,\quad
\nu'_3\nu=n\mathbf1.
\tag{16}
\]

The Borcherds commutator consequently gives

\[
\boxed{
[L'_m,L'_r]
=(m-r)L'_{m+r}
 +n\binom{m+1}{3}\delta_{m+r,0}I.
}
\tag{17}
\]

The integer-valued binomial expression in (17) is the appropriate integral normalization; division by three inside \(k\) is not used. Its central-charge parameter satisfies \(c'/2=n\), so \(c'=2n=8n\) in \(k\). Equations (10), (12), and (16) prove that (7) is a conformal vector for the actual deflated vertex algebra.

## The invariant form survives deflation

Let \(E^{(r)}=L_1^r/r!\) denote the supplied positive Möbius distributions. Both \(E^{(r)}\) and \(T^{(r)}\) preserve the form radical: their integral adjoints are \(T^{(r)}\) and \(E^{(r)}\), respectively. Since \(L_1=T=0\) on \(\mathcal Q\), their divided composition laws imply

\[
E^{(r)}=T^{(r)}=0\text{ on }\mathcal Q
\quad(3\nmid r).
\tag{18}
\]

Define \(E'^{(j)}=E^{(3j)}\) and retain \(T'^{(j)}\) from (5). Lucas reduction of the binomial composition law gives the corresponding divided laws on \(\mathcal W\). In particular, \(E'^{(1)}=L'_1\), and \((E'^{(j)})^\dagger=T'^{(j)}\).

For \(a\in\mathcal W_h=\mathcal Q_{3h}\), substitute \(w=z^3\) into the original opposite-field identity. Equation (18) gives exactly

\[
\begin{aligned}
B(Y_{\mathcal W}(a,w)b,c)
=B\!\left(b,
Y_{\mathcal W}\!\left(
\left(\sum_{j\ge0}w^jE'^{(j)}\right)
(-w^{-2})^h a,w^{-1}\right)c\right).
\end{aligned}
\tag{19}
\]

Thus the induced form is normalized, symmetric, invariant with these actual Hasse-Möbius distributions, and nondegenerate in every grade. No assumption that \(k\) is perfect is needed. For divided orders at least three, the supplied distributions are retained; they are not replaced by an expression dividing by a vanishing factorial in \(k\).

The norm offers a useful separate normalization:

\[
B(u,u)
=\frac{c(c+8)(c+16)}{12}
=128n(3n+1)(3n+2)
\equiv n\pmod3.
\tag{20}
\]

It follows that \(\nu\) has nonzero norm under (2). The exact characteristic-zero expressions (13) and (20) differ; their reductions agree. In the explicit sense of (19), \(\mathcal W\) is therefore self-contragredient. Strong rationality, cofiniteness, and holomorphicity have not been transferred from the generic complex VOA to this residue-field quotient.

## The pairing filtration

There is a separate, canonical constraint on the full critical rank. Put

\[
F^s=M\cap\pi^sN,
\qquad
G_s=F^s/(F^{s+1}+\pi F^{s-1}),
\qquad s\ge0,\quad F^{-1}=M.
\tag{21}
\]

Each finite graded piece of \(G_s\) has the perfect symmetric form

\[
b_s=\pi^{-s}B\pmod\pi.
\tag{22}
\]

Equivalently, it records the Gram elementary divisors of exact valuation \(s\). Indeed, because two is invertible, each finite graded lattice has an orthogonal Jordan decomposition with Gram blocks \(\pi^s\) times a unit matrix. Formula (21) retains exactly its block of valuation \(s\).

Integral mode adjoints preserve every \(F^s\). Skew symmetry and divided translation show that each \(F^s\) is also an ideal in the state argument. Thus the available product bound is

\[
(F^a)_mF^b\subseteq F^{\max(a,b)},
\qquad
L_mF^a\subseteq F^{\max(a,e)}.
\tag{23}
\]

The second inclusion combines preservation of \(F^a\) with the previously proved \(L_mM\subseteq F^e\). These are maximum-depth bounds, not additive-depth bounds. The latter would already fail on the conformal state, as shown below. Each \(G_s\) is an \(M\otimes k\)-module with the invariant form (22); the supplied divided coordinate operators preserve it. The positive-depth layers have no inherited vacuum.

On the critical grade, \(L_0=nI\), and \(n\) is a unit. Therefore \(M_n\subseteq F^e\), giving

\[
(G_s)_n=0\quad(s<e),\qquad
D=\sum_{s\ge e}d_s,
\qquad d_s=\dim_k(G_s)_n.
\tag{24}
\]

All ordinary Virasoro modes vanish on the layers with \(s<e\), but (23) does not prove their vanishing on the layers that contribute to (24).

### The exact depth of the conformal line

Equation (3), together with the unit \(nD\), gives an integral orthogonal projection

\[
P_\omega(w)
=\frac{B(\omega,w)}{12n}\omega
=\frac{\operatorname{Tr}_{M_n}o_n(w)}{nD}\omega,
\qquad w\in M_2.
\tag{25}
\]

It fixes \(\omega\), so

\[
M_2=R\omega\perp(M_2\cap\omega^\perp).
\tag{26}
\]

The conformal line has Gram value \(12n\), of exact valuation \(e\). In particular, its nonzero class belongs to \((G_e)_2\). Since \(L_0\omega=2\omega\), the assertion \(L_0F^e\subseteq F^{2e}\) would be false. Similarly, \((\omega/2)_1(\omega/2)=\omega/2\) obstructs an additive-depth multiplication rule. These are actual identities in the supplied model.

## A canonical interlayer Casimir identity

Let \(K_n(x,y)\in M_2\) be the accepted integral corrected bilinear Casimir, characterized by

\[
B(K_n(x,y),w)=B(o_n(w)x,y),
\qquad x,y\in M_n,\ w\in M_2.
\tag{27}
\]

It is an actual finite bilinear OPE operation. In particular, (23) gives \(K_n(F^a,F^b)\subseteq F^{\max(a,b)}M_2\).

Filter the dual weight-two space increasingly by

\[
U_s=
\frac{(N_2\cap\pi^{-s}M_2)+\pi N_2}{\pi N_2},
\qquad U_{-1}=0.
\tag{28}
\]

The map \(x\mapsto\pi^{-s}x\) gives the canonical identification

\[
U_s/U_{s-1}\cong(G_s)_2.
\tag{29}
\]

The Casimir operation induces a well-defined map

\[
\widetilde K_s:(G_s)_n\otimes_k(G_s)_n\longrightarrow U_s,
\qquad
(\bar x,\bar y)\longmapsto
\pi^{-s}K_n(x,y)\pmod{\pi N_2}.
\tag{30}
\]

For example, changing \(x\) by \(F^{s+1}\) changes its image by \(\pi N_2\). Changing it by \(\pi F^{s-1}\) does the same, because the other input lies in \(F^s\). This proves the descent using precisely (23).

Contract (30) with the canonical \(b_s\)-coevaluation and call the resulting vector \(c_s\in U_s\). Its pairing with \(M_2/\pi M_2\) is

\[
\langle c_s,\bar w\rangle
=\operatorname{Tr}_{(G_s)_n}o_n(w).
\tag{31}
\]

Trace additivity along the pairing filtration and the perfect duality between \(N_2/\pi N_2\) and \(M_2/\pi M_2\) now prove

\[
\boxed{\quad
\sum_s c_s=\bar\kappa_n
=\overline{\frac D{12}\omega}\in U_e.
\quad}
\tag{32}
\]

This identity uses holomorphicity through (3). It relates actual OPE contractions on all the critical pairing layers, rather than only their scalar ranks.

In particular, for every \(t>e\),

\[
\boxed{\sum_{s\ge t}c_s\in U_{t-1}.}
\tag{33}
\]

Thus the entire higher tail cancels to lower dual depth. If \(A\) is the largest pairing exponent in \(M_n\), projecting (32) to (29) gives the intrinsic leading-layer Casimir

\[
\operatorname{Cas}_n(G_A)=
\begin{cases}
0,&A>e,\\[2mm]
(D/\epsilon)\bar\omega,&A=e,
\end{cases}
\quad\text{in }(G_A)_2.
\tag{34}
\]

For \(b>e\), elements of \(U_{b-1}\) pair to zero modulo \(\pi\) with \(F^bM_2\). Therefore another form of (33) is

\[
\sum_{s\ge b}\operatorname{Tr}_{(G_s)_n}o_n(w)=0
\quad\text{in }k,
\qquad w\in F^bM_2.
\tag{35}
\]

In particular, when \(A>e\), every \(w\in F^AM_2\) has zero trace on \((G_A)_n\).

## Where the critical rank remains

The conformal projection explains why (34) does not itself force \(3\mid D\). Choose an orthogonal Jordan decomposition

\[
M_n=\bigperp_s P_s,\qquad
B|_{P_s}=\pi^s b_s^R,
\tag{36}
\]

with \(b_s^R\) perfect, and choose \(b_s^R\)-dual bases \(x_{s,i},y_{s,i}\) of \(P_s\). Write

\[
C_s=\sum_iK_n(x_{s,i},y_{s,i})\in F^sM_2.
\tag{37}
\]

These chosen lifts satisfy the exact characteristic-zero identity

\[
\kappa_n=\sum_s\pi^{-s}C_s,
\tag{38}
\]

and reduce to the canonical \(c_s\). Pairing (37) with \(\omega\), then applying (25), gives

\[
P_\omega(C_s)=\frac{\pi^s d_s}{12}\omega,
\qquad
\boxed{P_\omega(\pi^{-s}C_s)=\frac{d_s}{12}\omega.}
\tag{39}
\]

The projection \(P_\omega\) preserves \(N_2\), by (26). Thus every layer retains its full rank contribution in the dual conformal line of depth \(e\), even if its leading-depth Casimir vanishes. Summing (39) gives exactly \(D=\sum_s d_s\).

There is an equivalent integral tail recursion. For \(s\ge e\), set

\[
T_s=\sum_{a\ge s}\pi^{s-a}C_a.
\tag{40}
\]

Although its individual displayed summands can have negative powers of \(\pi\), equation (38) gives

\[
T_s=\pi^s\kappa_n-\sum_{a<s}\pi^{s-a}C_a.
\]

Hence the total has the precise integrality properties

\[
\begin{gathered}
T_s\in F^sM_2,\qquad
T_s\in\pi F^{s-1}M_2\quad(s>e),\\
T_s=C_s+\pi^{-1}T_{s+1},\qquad
T_e=(D/\epsilon)\omega.
\end{gathered}
\tag{41}
\]

The second inclusion also makes the division in the recursion integral. These are actual interlayer OPE constraints, including their extension terms.

The trace-vanishing identities (35) cannot be evaluated on \(\omega\) at a depth \(b>e\): by (26), \(\omega\notin F^bM_2\). Nor does (23) make all Virasoro modes zero on the layers carrying the rank in (24). The new conformal structure (7) acts on the radical quotient, whose old critical grade is already zero when \(3\nmid n\); it is not a replacement conformal state inside every higher pairing layer.

The remaining problem is therefore more specific. One needs an additional holomorphic OPE relation controlling the lower-depth contributions in (39) or the extensions in (41), or a theorem transferring enough finiteness and holomorphic structure to the actual conformal residue algebra \(\mathcal W\) to exclude this degeneration. No such transfer or cancellation has been proved here. The full three-primary divisibility remains open.
