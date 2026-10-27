# Ramified source Bockstein certificate

Research date: 2026-10-27, continuing from clean commit 6566892. The [entry](../ENTRY.md) and current next step were reread in full. A bounded-conductor cofinite repair supplies nonunit relations in the old full \(C_2\)-quotient. This note identifies finite additional residue data that permit an actual cancellation of that factor. The cancellation takes place in a supplied relation presentation, with all original dual and source records retained, rather than by dividing a state and adjoining it to an order.

There are two complementary results. In each fixed weight, the complete old \(C_2\)-relation map is finite, and a failed primitive lift has an explicit detector made from an original dual state. For a whole formal source, a finite residue-syzygy lifting certificate gives a constructive unit witness, provided the source and its initial relation already have a finite uniform presentation. The scalar tail bound supplies neither that uniform presentation nor the required syzygy lifts. No general existence claim for them is made.

## The fixed old relation

Let \(A\) be an actual normalized graded fully coordinate-stable vertex order over a characteristic-zero DVR \(R\), with uniformizer \(\pi\), fraction field \(F\), and finite free grades. Retain its original invariant form and its actual graded dual \(A^\#\).

Suppose \(R\subseteq R'\) is a finite extension, with \(\pi=u\varpi^e\), and an actual cofinite order \(C\) satisfies

\[
A'=R'\otimes_R A\subseteq C,
\qquad
\varpi^s C\subseteq A'.
\tag{1}
\]

The [ramified model-source bound](ramified-model-source-bound.md#a-finite-repair-bounds-old-relation-torsion) supplies a cutoff \(b\) and

\[
\pi^t Q_h=0\quad(h>b),
\qquad
Q=A/\mathcal C_2(A),
\qquad
t=\left\lceil\frac{2s}{e}\right\rceil.
\tag{2}
\]

Its proof scales both inputs of each actual negative product. Formula (2) concerns the same old order and full relation quotient. It is not a primitive relation, and it does not assert that \(A^\#\) is contained in \(C^\#\).

## A complete finite test in one weight

For \(m\ge0\), form the actual finite free source

\[
P_m=
\bigoplus_{\substack{r,s\ge0,\ j\ge2\\r+s+j-1=m}}
A_r\otimes_R A_s,
\qquad
d_m:P_m\longrightarrow A_m,
\qquad
a\otimes b\longmapsto a_{-j}b.
\tag{3}
\]

The summand remembers its mode index \(j\). Every input weight in (3) is strictly below \(m\), and \(2\le j\le m+1\). Thus choosing bases in the finitely many lower grades produces a finite matrix containing **all** old full negative-product columns at weight \(m\). Homogeneous decomposition gives

\[
\operatorname{im}d_m=\mathcal C_2(A)_m,
\qquad
Q_m=\operatorname{coker}d_m.
\tag{4}
\]

This completeness is particular to the homogeneous \(C_2\)-relation. It is not asserted for a bounded list of the inhomogeneous generalized circles.

Define a finite old-dual test lattice

\[
Z_m=
\{z\in A_m^\#:
\langle z,d_mP_m\rangle\subseteq\pi R\}.
\tag{5}
\]

The perfect pairing between \(A_m^\#\) and \(A_m\) identifies
\(Z_m/\pi A_m^\#\) with the left kernel of the reduced matrix \(\overline d_m\). Consequently, for \(v\in A_m\),

\[
\boxed{
v\in\mathcal C_2(A)_m+\pi A_m
\iff
\langle z,v\rangle\in\pi R
\quad\text{for every }z\in Z_m.
}
\tag{6}
\]

This is an exact finite residue criterion, retaining every cancellation among actual negative products. If it fails, a left-nullspace calculation supplies one \(z\in Z_m\) with
\(\langle z,v\rangle\in R^\times\). The row is an actual old-dual return: the full divided-coordinate adjoint identity gives

\[
q_z=(-1)^m\sum_{a\ge0}
(L_1^{[a]}z)_{2m-a-1},
\qquad
q_zv=\langle z,v\rangle\mathbf1.
\tag{7}
\]

The sum is finite and uses the original dual state and its complete divided \(L_1\)-orbit. Its values on every column of (3) lie in \(\pi R\), while its value on \(v\) is a unit. No projection or replacement by a repaired dual basis occurs.

After any finite ramification, the same row kills \(\mathcal C_2(A')_m\) modulo \(\varpi\) and still has a unit value on \(v\). Thus it remains an obstruction to a primitive old-order lift. A new \(C\)-witness uses a different relation map; it does not invalidate this old row.

## The precise Bockstein obstruction

The cancellation mechanism is elementary but requires an actual source cycle. Let \(\mathscr B\) be a commutative \(R\)-algebra on which \(\pi\) is a nonzero divisor, let \(P,E\) be finite free \(\mathscr B\)-modules, and let

\[
d:P\longrightarrow E,
\qquad
K=\ker d,
\qquad
Q_d=\operatorname{coker}d.
\tag{8}
\]

Write bars for reduction modulo \(\pi\). There is a canonical isomorphism

\[
\boxed{
\frac{\ker\overline d}
{\operatorname{im}(K\longrightarrow\overline P)}
\ \xrightarrow{\ \beta\ }\ Q_d[\pi],
\qquad
\beta(\overline w)=\left[\frac{dw}{\pi}\right].
}
\tag{9}
\]

Indeed, \(\overline d\,\overline w=0\) means that \(dw\in\pi E\), where division is unique. Changing \(w\) by \(\pi a\) changes \(dw/\pi\) by \(da\). If its quotient class is zero, write \(dw/\pi=da\); then \(w-\pi a\in K\), proving the asserted kernel. Every \(\pi\)-torsion class has a representative \(v\) with \(\pi v=dw\), proving surjectivity.

In particular, suppose a nonunit actual witness is supplied in this finite presentation:

\[
\pi^N h=dw,\qquad N\ge1.
\tag{10}
\]

One factor can be removed exactly when \(\overline w\) is the reduction of an integral **exact** syzygy \(k\in K\). When such a lift is given, put

\[
\boxed{
w_1=\frac{w-k}{\pi}\in P,
\qquad
dw_1=\pi^{N-1}h.
}
\tag{11}
\]

The division in (11) is division of source coefficients already proved divisible by \(\pi\). Every state or input label stays in its supplied old lattice. No saturation of the state order is performed.

For one given source, a finite list of lifts at the successive stages of (11) gives a unit witness after \(N\) steps. A reusable stronger certificate is also finite when \(\mathscr B\) is noetherian: give generators of \(\ker\overline d\), and exact integral syzygies lifting each generator. Then (9) vanishes, \(\operatorname{im}d\) is \(\pi\)-saturated in \(E\), and the algorithm divides every supplied nonunit witness in this carrier. For each step, express \(\overline w\) in the stated generators, lift its coefficients, subtract the corresponding exact syzygies, and use (11).

This is a lifting condition on the actual relation source. The fact that \(dw\) is divisible by \(\pi\) only proves that \(\overline w\) is a reduced cycle. It does not prove that this cycle lifts to \(K\).

## A literal multiplicative cancellation

There is a simple source-level realization of (11). Let \(U,V\) be the fixed old input lattices, and suppose actual inputs satisfy

\[
a-a'=\pi a_1\quad\text{in }U,
\qquad
b-b'=\pi b_1\quad\text{in }V.
\tag{12}
\]

Then the following equality holds before any state contraction:

\[
\boxed{
\frac{a\otimes b-a'\otimes b'}{\pi}
=a_1\otimes b+a'\otimes b_1
\quad\text{in }U\otimes_RV.
}
\tag{13}
\]

Apply any supplied integral bilinear mode operation. For a generalized circle, take \(a,a'\) in the same conformal grade so that its numerator is the same. This gives

\[
\boxed{
\frac{\mathsf C_q(a,b)-\mathsf C_q(a',b')}{\pi}
=\mathsf C_q(a_1,b)+\mathsf C_q(a',b_1).
}
\tag{14}
\]

The analogous identity holds for a fixed \((-j)\)-product. Thus an identity
\(\pi H=\mathsf C_q(a,b)-\mathsf C_q(a',b')\), together with the actual input congruences (12), gives a primitive circle witness for \(H\).

All fixed old source functionals are preserved by (13), because the equality holds in their original label tensor. In particular one may keep an old dual input \(b=b'\) unchanged and divide only a proved congruence in the first input. If that second input belongs to \(A^\#\), the result is a relation in the specified relative \(A\)-module presentation on \(A^\#\); a separate actual return is still needed before calling it an ordinary circle of \(A\).

Equations (13)–(14) extend to finite sums and coefficient-finite formal families. They require congruence in the actual input lattices, not merely congruence of two final traces or state outputs. More general exact source syzygies in (11) permit additional cancellations, but their retained source records must also vanish.

## Whole-series unit lift

For the coordinate application, take

\[
\mathscr B=R[t,D(t)^{-1}],
\qquad D(0)\in R^\times,
\tag{15}
\]

or a supplied finite free commutative algebra over this ring with a specified integral formal-series realization. The coefficient algebra is noetherian and \(\pi\)-torsionfree; the supplied realization is required to act integrally on the actual formal state families at \(t=0\).

Supply finitely many actual formal state families \(W_i(t)\), given by finite formulas, together with a finite free coefficient carrier \(E=\mathscr B^d\). A vector in \(E\) is evaluated by the corresponding linear combination of the \(W_i\). For each basis element of \(P=\mathscr B^a\), supply an actual uniform generalized-circle or Hasse family and an exact expression of that family in the carrier. These expressions form the matrix \(d\). The uniform witness convention is the one in the [contractive circle compiler](contractive-circle-certificate.md#uniform-relation-datum): every coefficient is a finite sum of actual old-order relations, with one finite rule valid for all coefficients.

The input identities must hold as stated coefficient vectors in this carrier. If an evaluation map has additional relations, any ones used in the argument must be included by explicit exact columns; an unspecified rational dependence is not a substitute.

Let \(H(t),P_0(t)\in A[[t]]\) be actual supplied families, represented by a vector \(h\) for \(H-\pi P_0\). Suppose the finite data include the literal vector identity

\[
\pi^N h=dw.
\tag{16}
\]

If the successive residue cycles of this witness have the exact lifts in (11), the resulting vector \(w_N\) gives

\[
\boxed{
H(t)=d(w_N)(t)+\pi P_0(t)
\in O^{\mathrm{pres}}_0(A)[[t]]+\pi A[[t]].
}
\tag{17}
\]

The witness remains uniform: it uses finitely many coefficient-ring operations and finitely many given source syzygies. Inverting \(D(t)\) only uses an integral formal unit. There is no \(\pi\)-adic limit of states.

For example, if

\[
H(t)=F(t,\mathsf U(t))\mathbf1,
\qquad
\mathsf U(t)=U\!\left(z+t(z^{-1}+z^{-2})\right),
\qquad
F(t,Y)\in R[t,Y],
\quad \overline F\ne0,
\tag{18}
\]

then (17) is an actual primitive whole-series coordinate certificate. The polynomial \(F\) is unchanged; only the explicitly recorded repair factor \(\pi^N\) has been removed. The [coordinate compiler](contractive-circle-certificate.md#polynomial-certificate) converts between the operator expression (18) and its bracketed state-product expression with its full circle witnesses.

The tail statement (2) gives separate nonunit \(C_2\)-relations at each high weight. It supplies neither the finite uniform circle carrier of (15)–(16), nor the exact residue-syzygy lifts. These are distinct additional finite inputs. In particular, no inference is made from a homogeneous \(C_2\)-detector in (6) to vanishing on arbitrary inhomogeneous circles.

## Retaining the original source record

An exact state syzygy can be insufficient when the selected source carries additional old-dual, marked, or secondary data. Those data must be included in the source map before applying (11).

Suppose the finitely retained original source records lie in

\[
J/\Pi J,
\qquad
J=\mathscr B^c,
\qquad
\Pi=\operatorname{diag}(\pi^{d_1},\ldots,\pi^{d_c}).
\tag{19}
\]

The integers \(d_\mu\) are the fixed **original** denominator clearings. Let \(S:P\to J\) record the corresponding actual values of each witness column, and let \(\sigma\in J\) be the prescribed target record. These columns are computed from the original label tensors and their actual returns; they cannot be assigned new values to make a relation hold.

A witness with state output \(h\) and unchanged source class exists exactly when

\[
\boxed{
\widehat h=
\begin{pmatrix}h\\ \sigma\end{pmatrix}
\in\operatorname{im}\widehat d,
\qquad
\widehat d=
\begin{pmatrix}
d&0\\
S&\Pi
\end{pmatrix}:P\oplus J\longrightarrow E\oplus J.
}
\tag{20}
\]

Indeed, (20) says \(dw=h\) and \(Sw+\Pi z=\sigma\). For an exact free source record, omit the \(\Pi\)-columns and require \(Sw=\sigma\) literally. If the target is \(H-\pi P_0\) as in (16), its source record includes the actual record of that error family as well.

Apply (9)–(11) to \(\widehat d\), including its auxiliary free columns. This is essential: a syzygy with zero state output but nonzero old source record is not an allowed correction. A record known only modulo \(\Pi J\) also cannot be divided after discarding its free lift; the auxiliary component in (20) records precisely the information needed by the next Bockstein step.

Thus a complete nonunit source identity is

\[
\pi^N\widehat h=\widehat d\,\widehat w.
\tag{21}
\]

The unmarked model-tail theorem proves only its state component. Its source component must be supplied or checked. Once (21) and the finite exact syzygy lifts are available, the output is a unit witness for the same \(\widehat h\), with all original denominator clearings and source values unchanged.

This requirement is substantive. The [actual Zhu Bockstein calculation](zhu-secondary-trace.md#the-bockstein-ambiguity) shows that a circle can have a nonzero selected divided trace. Treating every state circle as having zero source record can therefore erase the entire residue-prime detector. Matrix (20) keeps that possible contribution instead of quotienting it away.

## A finite obstruction and its exact order

For a fixed finite state calculation, take \(\mathscr B=R\) and use the complete matrix (3), or the supplied augmented actual matrix (20). Write a Smith form

\[
U d V=
\operatorname{diag}(\pi^{\nu_1},\ldots,\pi^{\nu_r},0),
\qquad U,V\text{ invertible over }R.
\tag{22}
\]

Suppose \(h\) belongs to the rational column span; this holds for every target in a tail grade covered by (2). Write \(\widetilde h=Uh\), with zero coordinates beyond rank \(r\). Then the exact least nonunit exponent needed by this actual relation presentation is

\[
\boxed{
\min\{a\ge0:\pi^a h\in\operatorname{im}d\}
=\max_{1\le i\le r}
\bigl(\nu_i-v_\pi(\widetilde h_i)\bigr)_+.
}
\tag{23}
\]

Use \(v_\pi(0)=+\infty\). All cancellations have already been retained in the actual matrix before Smith reduction. Formula (23) is not a termwise coefficient estimate.

For the unmarked full \(C_2\) matrix, the weaker primitive congruence is

\[
\boxed{
h\in\operatorname{im}d+\pi E
\iff
\widetilde h_i\in\pi R
\quad\text{for every }i\text{ with }\nu_i>0,
}
\tag{24}
\]

provided the rational-span condition holds. Without that condition, one must additionally require every free quotient coordinate of \(Uh\) to be divisible by \(\pi\). Formula (6) is the basis-independent actual-dual version of (24).

For an augmented source calculation, the same finite membership test is applied to (20); its obstruction may remain even when the state component alone has a primitive witness. A nonzero value in (23), or a unit row as in (6), is a precise obstruction for the supplied source presentation. For the complete homogeneous map (3), it concerns the full old \(C_2\)-relation. For a selected finite circle family, it does not exclude a different family of actual circle witnesses.

## An actual reflected-circle carrier

The [fractional circle-tail construction](fractional-circle-tail.md) supplies a concrete finite uniform carrier to which the preceding test applies. Use its actual reflected labels \(a',b'\), with \(\operatorname{wt}(a')=A\), a phase \(\beta=A-r/m\) with \(m\) a unit of \(R\), and a reduced nonintegral \(\delta=a_0/m_0\), where \(m_0\ge2\) and \(p\nmid m_0\). Choose \(N\ge0\) with \(a'_j b'=0\) for \(j>N\), and put

\[
\begin{aligned}
h_s(t)&=\frac{(1+t)^\delta-\sum_{j=0}^s
\binom{\delta}{j}t^j}{t^{s+1}},\\
V_s&=\sum_{j=s}^N\binom{\beta}{j-s}a'_j b',
\qquad 0\le s\le N.
\end{aligned}
\tag{25}
\]

These are integral scalar tails and a unit upper-triangular transform of **all** singular OPE outputs. The complete correction is the actual state series

\[
\begin{aligned}
\mathcal J_\delta(t)
&=\operatorname{Res}_z
(1+z)^\beta
\frac{(1+z)^\delta-(1+t)^\delta}{z-t}
Y(a',z)b'\\
&=\sum_{s=0}^N V_s h_s(t).
\end{aligned}
\tag{26}
\]

The cited construction proves that the first
\(B=(m_0-1)N+|a_0|\) coefficient rows of the scalar matrix
\(([t^n]h_s(t))\) contain a unit \((N+1)\)-minor. Thus an explicit integral left inverse extracts every \(V_s\) from these finitely many coefficients of \(\mathcal J_\delta\). The division by \(t^{s+1}\) in (25) is only a coefficient shift of a series already vanishing to that order.

For any fixed \(R\)-submodule \(\mathcal N\) of the actual output carrier, this proves

\[
\boxed{
\mathcal J_\delta(t)\in\mathcal N[[t]]
\iff V_s\in\mathcal N\ (0\le s\le N)
\iff a'_j b'\in\mathcal N\ (0\le j\le N).
}
\tag{27}
\]

The forward direction uses the integral coefficient extractor; the reverse direction uses the finite sum (26). The last equivalence uses the unit triangular matrix in (25). The same two operations apply to augmented tuples consisting of a state and all its retained source rows, provided every component uses the **same** scalar tails and coefficient extractor.

In particular, when \(A\) is the actual order containing these reflected outputs, take \(\mathcal N=O^{\mathrm{pres}}_0(A)+\pi A\). Simultaneous primitive witnesses for the finite actual outputs then give a primitive uniform witness for the complete correction. If such finite witnesses are supplied with the source augmentation (20), their finite sum with the scalar tails \(h_s(t)\) preserves those original source records uniformly. Conversely, extracting the \(V_s\) from a uniform witness gives finite actual witnesses for the same retained output tuples. A tensor-order output is not thereby identified with a seed-order output; that return must be supplied separately. No finite presentation of the whole circle module is used or inferred.

For the exact relation submodule, the conductor is preserved as well:

\[
\boxed{
\min\{d\ge0:\pi^d\mathcal J_\delta\in\mathcal N[[t]]\}
=\max_{0\le j\le N}
\min\{d\ge0:\pi^d a'_j b'\in\mathcal N\}.
}
\tag{28}
\]

Use infinity if no power suffices. Thus a nonunit whole-source relation cannot be promoted by discarding its tails: it has exactly the obstruction of its finite actual output family. Equations (9)–(11), applied to actual finite witnesses for these output tuples, give a constructive sufficient criterion for promotion to a unit relation.

There is also a finite physical obstruction. If one retained \(V_s\) has unit vacuum augmentation, then (27) excludes membership of the whole correction in \(O^{\mathrm{pres}}_0(A)[[t]]+\pi A[[t]]\), since every defining circle and Hasse relation has zero vacuum augmentation. For example, a highest singular output \(a'_{A+\operatorname{wt}(b')-1}b'=\epsilon\mathbf1\) with \(\epsilon\) a unit cannot be suppressed in this way. A larger combined source may cancel that output, but its full actual tuple must then be used in the test.

The finite matrix of candidate witnesses for an inhomogeneous output need not generate every possible circle witness. Passing the test constructs the stated witness; failure excludes that candidate family unless an independent complete-presentation theorem is supplied. In contrast, (3) is already complete for homogeneous full \(C_2\). This is the exact finite-versus-uniform scope of the two constructions.

## Ramification and return to the old order

For fixed old finite matrices and targets, every Smith exponent and target-coordinate valuation is multiplied by the ramification index. The positive value in (23) is consequently multiplied by that index; it never becomes zero. This is the finite actual-data form of faithful preservation of an old torsion source. The old-dual residue detector (7) gives the corresponding primitive obstruction without choosing Smith coordinates.

A successful syzygy lift after model repair must therefore use additional actual identities, not merely scalar extension of the same failed source matrix. All columns used after cancellation must again be old-order relations in \(A'=R'\otimes_R A\); a column whose label still lies only in \(C\) is not eligible for old-order descent.

Once an actual primitive uniform certificate in \(A'\) has been obtained, the [finite-extension descent](contractive-circle-certificate.md#ramified-descent) applies. Choose an \(R\)-linear coefficient map \(\ell:R'\to R\) lifting a residue-field functional, with \(\ell(1)=1\) for a fixed source defined over \(R\). Expanding both input labels in a finite \(R\)-basis of \(R'\) gives the literal circle formula

\[
(\operatorname{id}\otimes\ell)\mathsf C_q(a,b)
=\sum_{\alpha,\beta}
\ell(s_\alpha s_\beta)\,
\mathsf C_q(a_\alpha,b_\beta).
\tag{29}
\]

It preserves uniform coefficient-finiteness and uses no trace division. Fixed old source records modulo \(\pi^{d_\mu}\) descend as well, since \(\ell(\pi^{d_\mu}R')\subseteq\pi^{d_\mu}R\). For a polynomial certificate, choosing the residue functional nonzero on a primitive coefficient preserves primitivity, as in the cited descent theorem.

The new sufficient mechanism is therefore a finite actual residue-syzygy certificate, with the source augmentation (20) whenever required. The reflected correction (26) supplies one actual uniform carrier and reduces its unit-lift problem to the finite retained outputs. The generic cofinite repair and its scalar tail annihilator do not supply those lifts. Nor does the construction declare \(\pi\)-saturation of \(\mathcal C_2(A)\) to be stable under all modes, or turn it into a new vertex order. An application to the complete magnetic source still needs its identification with the actual carrier, its literal old-source rows, and the displayed exact syzygy lifts.
