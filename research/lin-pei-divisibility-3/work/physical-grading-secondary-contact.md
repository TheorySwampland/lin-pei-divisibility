# Physical grading and the secondary vacuum contact

Adjoining the physical-grading cell \(db=Q(\omega,1;\varphi_0)\) fills the stress cycle's square, quartic and alternating-vacuum periods by explicit integral chains. It does not remove the split degree-zero vacuum summand. The comparison of the actual labelled and scalar sphere homotopies retains the exact residual class

\[
-2n\binom D2[c_0^{\otimes4}]
\in R/4R\,[c_0^{\otimes4}].
\]

The square comparison already has an incoming vacuum norm term with coefficient \(\binom D2\). The quartic comparison records its parity. The derivation below gives finite chains for both statements and retains the original critical duals, labels, clearing scalar and Bockstein normalization.

These are author derivations awaiting independent review. The unit [ENTRY.md](../ENTRY.md) was reread in full. The geometric construction of a physical Harish–Chandra refinement is a separate input: the calculation applies to its specified grading cell, or to the minimal algebraic cell attachment defined here. It does not assert that killing the stress cycle kills the whole refined source or proves Lin–Pei divisibility.

## The specified grading cell

Let \(R\) be a dyadic DVR and \(C_\bullet\) the full integral sphere residue source of [holomorphic-cycle-period.md](holomorphic-cycle-period.md). The degree-two differential includes the diagonal collision and all four endpoint residues, and the degree-one source retains every state Hasse translation relation. Use the literal restricted dual of the conformal seed.

Put

\[
e=c_0=\varphi_0\otimes\mathbf1,\qquad
q=Q(\omega,1;\varphi_0),\qquad dq=0.
\]

Define the minimal algebraic attachment

\[
C^{\mathrm{gr}}_\bullet=C_\bullet\oplus Rb,\qquad
|b|=2,\qquad db=q.
\tag{1}
\]

The original differential on \(C_\bullet\) is unchanged. Thus \(H_1(C^{\mathrm{gr}})=H_1(C)/R[q]\). Identifying (1) with a physical equivariant source requires the extra compatibility that the differentiated grading-torus action equal \(L_0\); ordinary torus invariants alone do not produce (1).

The sphere evaluation and vacuum inclusion extend to (1):

\[
\epsilon:C^{\mathrm{gr}}_\bullet\longrightarrow R[0],
\quad
\epsilon(\varphi\otimes v)=\varphi(v),
\quad
\epsilon(C^{\mathrm{gr}}_{>0})=0,
\qquad
\iota(1)=e,\qquad\epsilon\iota=1.
\tag{2}
\]

In particular, the new cell has zero vacuum return. Its differential lies in degree one and does not change this chain-map identity.

For a cyclic group \(C_r\), use left Koszul rotation \(g\), \(N_r=\sum_{i=0}^{r-1}g^i\), and the complete periodic totalization

\[
\mathscr D=d+(-1)^j\delta,\qquad
\delta=
\begin{cases}
g-1,&p\text{ even},\\
N_r,&p\text{ odd},
\end{cases}
\qquad
\text{total degree}=j-p.
\tag{3}
\]

Here \((p,j)\) denotes group degree and internal homological degree. Every expression below has finite support in this totalization.

## The explicit square and quartic filling

For two factors define the signed square period

\[
\Gamma_2(q)=(qq)_{(1,2)}.
\]

Since \(q\) is odd, \(g(qq)=-qq\), so it is a total cycle. The new grading cell gives the exact integral primitive

\[
\boxed{
\mathscr D\left((bq)_{(1,3)}+(bb)_{(2,4)}\right)
=\Gamma_2(q).
}
\tag{4}
\]

Indeed, \(d(bq)=qq\), \(N_2(bq)=bq+qb=d(bb)\), and \((g-1)(bb)=0\). All signs are those of (3).

For four factors put \(\Gamma_4(q)=(q^{\otimes4})_{(3,4)}\). Substituting the actual cell \(b\) into the boundary construction of [dyadic-generator-period.md](dyadic-generator-period.md#polarization-and-actual-boundary-homotopy) gives

\[
\begin{aligned}
\mathcal B_4(b,q)={}&
(bqqq)_{(3,5)}
+(bqqb+bqbq+bbqq)_{(4,6)}\\
&-(bqbb+bbqb)_{(5,7)}
-2(bbbb)_{(6,8)}.
\end{aligned}
\]

Its full differential is

\[
\boxed{\mathscr D\mathcal B_4(b,q)=\Gamma_4(q).}
\tag{5}
\]

This fills the whole quartic period at the original normalization; multiplying the cell by a clearing factor is unnecessary.

The lower alternating period also has a primitive. For any even degree-zero cycle \(v\),

\[
\boxed{
\mathscr D\left(
(vbvq)_{(1,3)}
+(vbvb+bvbv)_{(2,4)}
\right)
=(vqvq)_{(1,2)}.
}
\tag{6}
\]

Here \(d(vbvq)=vqvq\), while \(d(vbvb+bvbv)=N_4(vbvq)\), and the last two terms together are rotation invariant. Formula (6) holds without a parity assumption on the coefficient of \(v\).

Thus, when an old sphere primitive is varied by a multiple of \(q\), both contributions to its quartic ambiguity become boundaries: the pure quartic period and the alternating vacuum period. This is stronger than just setting the linear homology class \([q]\) to zero. The full finite boundary witnesses are (5) and (6).

## A coherent comparison of the varied ladder

The preceding statement can also be made directly for the entire four-step ladder, retaining its mixed terms. Work in the small free source with

\[
dh=c-v,\qquad dq=0,\qquad db=q.
\]

Let \(\mathcal K_4(h)\) be the four-step chain from [dyadic-sphere-transgression.md, equation (4)](dyadic-sphere-transgression.md#four-explicit-rotation-corrections). Both \(\mathcal K_4(h+q)\) and \(\mathcal K_4(h)\) have boundary \(c^{\otimes4}-v^{\otimes4}\).

On one factor let \(\pi\) kill \(q,b\) and fix \(c,v,h\). Set \(H(q)=b\) and let \(H\) vanish on the other letters. The ordinary tensor contraction is

\[
S=\sum_{i=0}^3\pi^{\otimes i}\otimes H\otimes1^{\otimes(3-i)},
\qquad
dS+Sd=1-\pi^{\otimes4}.
\]

Use graded tensor signs and put \(t=(-1)^j\delta\). A finite total contraction is

\[
\mathcal H=\sum_{k=0}^{3}(-1)^kS(tS)^k.
\]

Each occurrence of \(S\) replaces a \(q\) by \(b\); at most four such replacements are possible. Expansion gives

\[
\mathscr D\mathcal H+\mathcal H\mathscr D=1-\pi^{\otimes4}.
\]

Consequently the whole ladder variation has the finite primitive

\[
\boxed{
\mathcal K_4(h+q)-\mathcal K_4(h)
=\mathscr D\mathcal H
\bigl(\mathcal K_4(h+q)-\mathcal K_4(h)\bigr).
}
\tag{7}
\]

The same formula applies to \(rq=d(rb)\). It keeps every mixed creation and vacuum term. It does not change either endpoint of the ladder.

## The square comparison keeps its vacuum norm

Retain \(P=S_n\), \(D=\operatorname{rank}_R P\), the literal dual basis \(u_i,\varphi_i\), and the actual chains

\[
c=\sum_i\varphi_i\otimes u_i,\qquad
v=De,\qquad
h=\sum_i[u_i;-1;\varphi_i;\mathbf1],
\qquad dh=c-De.
\tag{8}
\]

The original invariant form identifies the \(\varphi_i\) with the original inverse-Gram dual states; this identification is not replaced.

The twofold ladder is

\[
\mathcal K_2(h)
=(hc+vh)_{(0,1)}+(hh)_{(1,2)},
\qquad
\mathscr D\mathcal K_2(h)=c^{\otimes2}-D^2e^{\otimes2}.
\tag{9}
\]

For the labelled construction take the same external multiplicity module \(P\), its matrix units \(E_{ij}\), and

\[
\widetilde c=\sum_{i,j}(\varphi_i\otimes u_j)\otimes E_{ij},
\qquad
\widetilde h=\sum_{i,j}[u_j;-1;\varphi_i;\mathbf1]\otimes E_{ij},
\qquad
d\widetilde h=\widetilde c-e\otimes I_P.
\tag{10}
\]

These tensors are basis independent as the trace-dual coevaluation of the same physical endomorphism module. Close two label factors by \(\operatorname{Tr}_P(A_1A_2)\). Applying that chain map to (9) for (10) gives a specified chain \(\mathcal K_{2,\mathrm{lab}}\) with

\[
\mathscr D\mathcal K_{2,\mathrm{lab}}
=\mathscr R_2(c^{\otimes2})-De^{\otimes2},
\qquad
\mathscr R_2(c^{\otimes2})
=\sum_{i,j}(\varphi_i\otimes u_j)(\varphi_j\otimes u_i).
\tag{11}
\]

Put \(\rho=\binom D2\). Since \(D^2-D=2\rho\), the exact square comparison is

\[
\boxed{
\mathscr D\left(
\mathcal K_{2,\mathrm{lab}}-\mathcal K_2(h)
-\rho(e^{\otimes2})_{(-1,0)}
\right)
=\mathscr R_2(c^{\otimes2})-c^{\otimes2}.
}
\tag{12}
\]

The incoming norm of the last term is \(2\rho e^{\otimes2}\). The square reshuffle therefore has an integral filling, but its vacuum projection is the specified nonzero incoming chain \(-\rho(e^{\otimes2})_{(-1,0)}\). Removing that chain would remove the contact rather than prove its vanishing.

The grading-cell primitives (4)–(7) have zero image under \(\epsilon^{\otimes2}\) or \(\epsilon^{\otimes4}\). They do not change the coefficient \(\rho\) in (12).

## The quartic comparison retains twice the square coefficient

The original fourfold ladder and its labelled cyclic closure satisfy

\[
\begin{aligned}
\mathscr D\mathcal K_4(h)
&=c^{\otimes4}-D^4e^{\otimes4},\\
\mathscr D\mathcal K_{4,\mathrm{lab}}
&=\mathscr R_4(c^{\otimes4})-De^{\otimes4}.
\end{aligned}
\tag{13}
\]

The full labelled chain and cyclic reshuffle are those of [dyadic-chiral-norm-correction.md](dyadic-chiral-norm-correction.md#a-canonical-correction-retaining-the-vacuum-label). In particular, each physical dual leg remains in place; only the original primal legs are cyclically reconnected.

The integer

\[
k_D=\frac{D^4-D^2}{4}
\tag{14}
\]

is integral for every integer \(D\): for even \(D\), \(4\mid D^2\); for odd \(D\), \(8\mid D^2-1\). The incoming \(C_4\)-norm of \((e^{\otimes4})_{(-1,0)}\) is \(4e^{\otimes4}\). Thus (13) gives the exact finite comparison

\[
\boxed{
\begin{aligned}
n\bigl(\mathscr R_4(c^{\otimes4})-c^{\otimes4}\bigr)
={}&
\mathscr D\left[
n(\mathcal K_{4,\mathrm{lab}}-\mathcal K_4(h))
-nk_D(e^{\otimes4})_{(-1,0)}
\right]\\
&-2n\rho\,e^{\otimes4}.
\end{aligned}
}
\tag{15}
\]

This is a chain identity before taking any scalar trace. The same \(\rho=\binom D2\) that filled the square norm slot remains as \(2\rho\) in the quartic vacuum slot. The change from norm two to norm four is essential.

Equivalently, the surviving vacuum class is the image of

\[
-n\rho\bmod2R
\]

under the injective map \(R/2R\longrightarrow R/4R\), \(x\mapsto2x\). This identifies the secondary norm contact in the two explicit comparisons; it is not an assertion that an arbitrary choice of scalar period supplies a sewing evaluator.

## The vacuum retract survives physical grading

Taking fourth tensor powers of (2) and then the complete cyclic totalization gives a split inclusion

\[
\boxed{
R/4R\,[e^{\otimes4}]
\ \subset\
H_0\!\left(
\widehat{\operatorname{Tot}}_{C_4}
((C^{\mathrm{gr}}_\bullet)^{\otimes4})
\right).
}
\tag{16}
\]

The argument uses actual chain maps, so it does not depend on flatness of sphere homology or on vanishing of any higher chiral group. It remains valid after the grading-cell attachment.

Applying the split return to (15) proves that its residual coefficient can be filled only if

\[
2n\rho\in4R.
\tag{17}
\]

Conversely, when (17) holds, subtract the incoming norm chain with coefficient \(n\rho/2\) from the bracketed primitive in (15). Its differential subtracts \(2n\rho e^{\otimes4}\), so it fills the prescribed marked difference. Thus (17) is the exact filling criterion for this fixed comparison in the attached source.

On the remaining branch \(n\) odd and \(D\) even, its quarter-return is

\[
-\frac n2\binom D2
=\frac{n(D-D^4)}4
=\frac{nD}{4}
=a_n
\pmod R.
\tag{18}
\]

The first equality is modulo \(R\), using (14). This is the original marked half-class. The transported conformal insertion has weight \(n\), including its creation commutator; it is not replaced by the unmarked \(L_0\) action on the vacuum.

Every tensor expression involving a grading-cell correction has zero split vacuum projection. Such corrections may remove genuine degree-one ambiguity, as in (4)–(7), but cannot change the class detected in (16). In particular, eliminating the universal Virasoro stress period does not establish (17).

## The attachment also needs higher coherence

There is a further concrete distinction between the minimal attachment and a complete geometric refinement. The old full sphere source has the explicit two-current chain

\[
B_\omega=z_2^2\,\omega\otimes\omega\otimes\varphi_0\otimes\mathbf1,
\qquad dB_\omega=2q,
\]

as proved in [hasse-generator-period.md](hasse-generator-period.md#an-explicit-stress-boundary). Hence the attached source contains the actual degree-two cycle

\[
r_\omega=2b-B_\omega.
\tag{19}
\]

Its new-cell coefficient is \(2\), so it is not a boundary in the minimal attachment: no old degree-three boundary has a \(b\)-component. More generally, the attachment exact sequence is

\[
H_2(C)\longrightarrow H_2(C^{\mathrm{gr}})
\longrightarrow R
\xrightarrow{\,1\mapsto[q]\,}
H_1(C)
\longrightarrow H_1(C^{\mathrm{gr}})
\longrightarrow0.
\tag{20}
\]

For the universal Virasoro source, \(\operatorname{Ann}_R[q]=2R\); thus the middle map has image exactly \(2R\), represented by (19). A full physical refinement may supply further cells and coherences. Their existence is not inferred from \(db=q\). The vacuum projection of (19) is zero, so this higher-coherence issue does not alter the split obstruction (16).

The positive conclusion is therefore precise: physical grading removes the stress-generated square and quartic primitive ambiguity by finite integral chains. The original labelled comparison still has the secondary vacuum norm coefficient \(\binom D2\), with residual class (15). No deeper clearing, change of the original \(\alpha\), or replacement of the original Bockstein or pairing occurs.
