# The marked Euler defect of the complete coevaluation

The ordinary inner Euler homotopy of the actual vacuum–critical mode paths has total degree zero. Marking only the creation leg produces the desired factor \(n\), but it fails to commute with the Hochschild boundary. The image of that failure under the complete VOA state extraction is exactly \(nt_n\), where \(t_n\) is the bounded distinguished discriminant class.

There is a particularly precise normalization obstruction: ordinary energy and cylinder energy induce the same inner derivation of the finite path algebra, while their extracted states differ by \(nt_n\). Thus a proof using only this inner Cartan homotopy cannot recover the required marked value. The calculations below retain the vacuum contact, both physical dual legs, and every descendant correction. They give an explicit finite source identity and its obstruction; they do not prove \(nt_n=0\). The universal proposition remains unresolved.

## The supplied integral source

Use the number-field arithmetic representative and the conformal DVR seed supplied by [conformal-dvr-seed.md](conformal-dvr-seed.md). Write \(R\) for the DVR, \(K\) for its fraction field, \(S\) for the seed, \(P=S_n\), and \(D=\operatorname{rank}_R P\). The normalized invariant pairing is integral, but need not be perfect.

The finite discriminant module and the complete trace class are

\[
\mathfrak D_2=S_2^\#/S_2,\qquad
t_n=\tau_n+S_2,\qquad
\tau_n=\frac D{12}\omega.
\tag{1}
\]

The exact source construction and annihilator are proved in [discriminant-trace.md](discriminant-trace.md):

\[
\Phi_n(u,v)=(-1)^n\sum_{j,k\ge0}(-1)^j
\bigl(L_1^{[k]}u\bigr)_{2n-j-k-3}L_1^{[j]}v,
\]

\[
\Phi_n\!\left(\sum_i e_i\otimes e^i\right)=\tau_n,\qquad
\operatorname{Ann}_R(t_n)=\{a\in R:aD/12\in R\}.
\tag{2}
\]

Here \(e_i\) is an \(R\)-basis of \(P\), and \(e^i\in P^\#\) is its actual invariant-form dual. All sums over descendants are finite. In particular the target is precisely

\[
nt_n=0.
\tag{3}
\]

The Hodge correction does not alter this discriminant class: with \(S_{\mathrm{low}}=\sum_{r=1}^n\sigma_1(r)\dim V_{n-r}\), one has \(\widehat\tau_n=\tau_n-2S_{\mathrm{low}}\omega\) and \(2S_{\mathrm{low}}\omega\in S_2\). This statement about discriminant classes does not discard the scalar contact in the separate cubic comparison.

If \(D=0\), the marked source is zero. Assume \(D>0\) below.

## Actual integral vacuum and critical paths

Let

\[
L=R\mathbf1\oplus P,\qquad A=\operatorname{End}_R(L),
\]

and let \(p_0,p_n\in A\) be the two grading projectors. Extend the following actual restricted mode maps by zero on the other summand:

\[
x_i(\mathbf1)=(e_i)_{-1}\mathbf1=e_i,\qquad
y^i(v)=B(e^i,v)\mathbf1.
\]

The annihilator includes its full descendant expression,

\[
y^i=(-1)^n\sum_{k\ge0}
\bigl(L_1^{[k]}e^i\bigr)_{2n-k-1}\big|_{V_n}.
\tag{4}
\]

Although \(e^i\) need not belong to \(P\), \(y^i:P\to R\mathbf1\) is integral because it is the functional dual basis. This only asserts integrality of the restricted map; it does not assert integrality of all modes of \(e^i\). These are the actual paths of [mode-morita-trace.md](mode-morita-trace.md).

Their products are

\[
y^i x_j=\delta_{ij}p_0,\qquad
\sum_i x_i y^i=p_n,\qquad
\sum_i y^i x_i=Dp_0.
\tag{5}
\]

Form the basis-independent finite source

\[
\mathsf C=\sum_i x_i\otimes y^i\in A\otimes_R A.
\tag{6}
\]

The Hochschild boundaries in the degrees used here are

\[
b_1(a\otimes b)=ab-ba,
\]

\[
b_2(a\otimes b\otimes c)
=ab\otimes c-a\otimes bc+ca\otimes b.
\tag{7}
\]

Thus the full vacuum contact is

\[
\boxed{b_1\mathsf C=p_n-Dp_0.}
\tag{8}
\]

The right side is not zero. The coevaluation path is not being treated as a degree-one Hochschild cycle.

## The complete state extraction detects that boundary

For \(X\in\operatorname{End}_K(V_n)\), define the actual weight-two transpose by

\[
B(\Xi_n(X),a)=\operatorname{Tr}_{V_n}(Xa_1)
\qquad(a\in V_2).
\tag{9}
\]

On a rank-one path \(x_i y^j\), its full formula is exactly \(\Phi_n(e_i,e^j)\) in (2). If \(X\) preserves \(P\), the right side of (9) belongs to \(R\) for \(a\in S_2\). Hence \(\Xi_n(X)\in S_2^\#\). There is consequently a genuine \(R\)-linear observation

\[
\mathcal Q:A\longrightarrow\mathfrak D_2,\qquad
\mathcal Q(T)=\Xi_n(p_nTp_n)+S_2.
\tag{10}
\]

It satisfies

\[
\mathcal Q(p_n)=t_n,\qquad
\mathcal Q(p_0)=0,\qquad
\boxed{\mathcal Q(b_1\mathsf C)=t_n.}
\tag{11}
\]

The vacuum contribution is zero because an ordinary positive-weight state has zero zero-mode action on \(V_0\). Equation (11) expresses the selected source as the failure of this actual state observation to be a Hochschild trace on the finite path algebra. It does not replace the state extraction by an abstract matrix trace: ordinary matrix trace of (8) is zero, whereas (11) is the full OPE class.

## The literal inner Cartan homotopy

Put \(H=np_n\), the ordinary conformal energy on \(L\). The restricted creation and annihilation maps obey

\[
[H,x_i]=nx_i,\qquad [H,y^i]=-ny^i.
\tag{12}
\]

For the inner derivation \(\delta=[H,-]\), its action on a one-chain is

\[
\mathcal L_\delta(a\otimes b)
=[H,a]\otimes b+a\otimes[H,b].
\]

Equation (12) gives

\[
\boxed{\mathcal L_\delta\mathsf C=0.}
\tag{13}
\]

This is the signed energy of the vacuum-to-critical-to-vacuum loop. The physical dual state has weight \(n\), but the annihilation map has degree \(-n\).

The elementary inner Cartan homotopy is integral:

\[
h_0(a)=-a\otimes H,\qquad
h_1(a\otimes b)=-a\otimes H\otimes b+a\otimes b\otimes H.
\tag{14}
\]

Expanding (7) directly proves

\[
b_2h_1+h_0b_1=\mathcal L_\delta
\quad\text{on }A\otimes_R A.
\tag{15}
\]

For the complete marked source, no term is omitted:

\[
\boxed{
b_2h_1(\mathsf C)=(p_n-Dp_0)\otimes H,\qquad
h_0b_1(\mathsf C)=-(p_n-Dp_0)\otimes H.
}
\tag{16}
\]

The two terms cancel, as required by (13). No division by a factorial, the rank, or a Gram determinant occurs in this calculation. Its conclusion is zero total Euler action, not multiplication by \(n\).

## One-leg marking has the required source defect

Mark only the first tensor leg by

\[
M_1(a\otimes b)=[H,a]\otimes b,\qquad
M_0(a)=[H,a].
\]

Then \(M_1\mathsf C=n\mathsf C\), while \(M_0b_1\mathsf C=0\). Therefore

\[
\boxed{
(b_1M_1-M_0b_1)(\mathsf C)
=n(p_n-Dp_0).
}
\tag{17}
\]

Applying the complete observation (10) gives the exact marked defect

\[
\boxed{
\mathcal Q\bigl((b_1M_1-M_0b_1)(\mathsf C)\bigr)=nt_n.
}
\tag{18}
\]

The factor \(n\) is available on a marked leg, but this marking is not a chain action. The second-leg marking contributes its negative, restoring the genuine inner Cartan identity (15). Thus omitting the opposite leg omits exactly the source term whose annihilation is required.

## The cyclic rotation contact cannot be discarded

There is another useful finite identity. Put

\[
\mathsf K=\sum_i H\otimes x_i\otimes y^i,\qquad
\mathsf C^{\mathrm{op}}=\sum_i y^i\otimes x_i.
\]

Equations (5), (7), and (12) give

\[
\boxed{
b_2\mathsf K
=n(\mathsf C+\mathsf C^{\mathrm{op}})
-np_n\otimes p_n.
}
\tag{19}
\]

In the degree-one cyclic quotient, the relation is \(a\otimes b+b\otimes a=0\). Thus (19) becomes a boundary relation for \(np_n\otimes p_n\). The diagonal tensor also satisfies \(2(p_n\otimes p_n)=0\) in that quotient.

The actual state observation does not descend to this cyclic quotient. Define the full-chain observation

\[
\mu(a\otimes b)=\mathcal Q(ab).
\]

Its values on every term of (19) are

\[
\mu(\mathsf C)=t_n,\qquad
\mu(\mathsf C^{\mathrm{op}})=0,\qquad
\mu(p_n\otimes p_n)=t_n.
\tag{20}
\]

Consequently,

\[
\boxed{\mu(b_2\mathsf K)=nt_n-nt_n=0.}
\tag{21}
\]

If one first discarded \(\mathsf C+\mathsf C^{\mathrm{op}}\) by a cyclic relation and then applied \(\mu\), the omitted contact would be \(nt_n\). Equation (21) therefore supplies no proof of (3). It locates the needed correction on one explicit rotation relation of the complete coevaluation, rather than on the entire Zhu algebra or the full discriminant.

## Ordinary and cylinder energy have the same derivation

On the same finite path algebra, cylinder energy is

\[
H_{\mathrm{cyl}}=H-nI_L=-np_0.
\]

Since the difference is central,

\[
[H_{\mathrm{cyl}},-]=[H,-].
\tag{22}
\]

Thus both normalizations induce the same Lie derivative and the same zero total degree in (13). Their Cartan homotopies differ only by the central insertion obtained by replacing \(H\) with \(-nI_L\) in (14).

Their actual state observations are different:

\[
\boxed{
\mathcal Q(H)=nt_n,\qquad
\mathcal Q(H_{\mathrm{cyl}})=0,\qquad
\mathcal Q(H-H_{\mathrm{cyl}})=\mathcal Q(nI_L)=nt_n.
}
\tag{23}
\]

The exact marked value sought by Lin–Pei is therefore invisible to the inner derivation. An argument depending only on \([H,-]\) cannot determine it while distinguishing the ordinary and cylinder normalizations.

This is consistent with the separate ordinary-Zhu statement: holomorphicity gives \([\omega]=0\) in \(A_0(V_K)\), whereas \([\omega-n\mathbf1]=-n\). The central vacuum term must remain when a Zhu primitive is compared with (18) or (19).

## Relation to the physical residue Euler degree

The physical local residue source is different from the finite matrix loop grading. Its Euler operator includes both positive-weight states and the coordinate:

\[
\mathcal E_1=L_0\otimes1+1\otimes L_0-z\partial_z-1.
\]

Every summand of the complete source (2) has degree

\[
(n-k)+(n-j)-(2n-j-k-3)-1=2.
\tag{24}
\]

This is the output weight of \(\tau_n\), as established in the inherited [full trace-state calculation](../../lin-pei-divisibility/work/full-grade-trace-casimir.md#euler-degree-and-global-scope). The three distinct operations are consequently explicit: the closed matrix path has total degree zero; the complete local physical residue has degree two; and marking one original creation leg gives \(n\) with the nonzero chain defect (17). None can be substituted for another.

## The remaining selected relation

Equations (17)–(23) isolate a finite source on which a global holomorphic argument could act. Such an argument would need to establish the vanishing of the actual marked rotation contact

\[
\mu\bigl(n(\mathsf C+\mathsf C^{\mathrm{op}})\bigr)=nt_n,
\]

or supply a compatible secondary boundary whose complete observed value is its negative, while retaining the original state extraction and vacuum normalization. This is a selected relation and does not require flatness of the entire integral Zhu algebra.

The generic-fiber condition \(\omega\in O(V_K)\) alone does not turn \(\mu\) into an integral cyclic observation. A primitive over \(K\) must still be transported to the finite source above with its actual denominator and central term. The computation does not establish that transport, but it proves exactly why the ordinary inner Euler homotopy and its cyclic quotient do not perform it automatically. No new VOA-family test or independent review was used.
