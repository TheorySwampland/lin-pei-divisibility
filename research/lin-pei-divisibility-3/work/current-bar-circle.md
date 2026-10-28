# Circle structure on the full current bar

The full current source admits a genuine integral Hopf-cyclic construction because its enveloping algebra is cocommutative. A nontrivial Ward action is compatible with this construction. Its degree-zero Connes operator is zero, and every invariant scalar evaluator extends functorially to the cyclic construction without changing its coefficient lattice. Consequently the construction retains the full state relation but does not, by itself, extend the normalized Tate evaluator across a fractional dual insertion.

This note records author derivations awaiting independent review. It is a construction of the available circle structure, not a claim of a cyclotomic or topological-cyclic refinement. The [entry](../ENTRY.md) and [input boundary](../input/README.md) were read in full. The [integral Tate source](integral-chiral-evaluation.md) is used with its literal current action and node normalization.

## Coefficient and bar

Let \(A=R[q]/(q^{N+1})\), let \(\mathfrak l=\mathfrak l_N\) be the actual integral current Lie algebra, and put \(H=U_A(\mathfrak l)\). Its cocommutative Hopf structure is

\[
\Delta(X)=X\otimes1+1\otimes X,
\qquad \epsilon(X)=0,
\qquad \mathcal S(X)=-X
\quad(X\in\mathfrak l).
\tag{1}
\]

Write \(M=S\otimes_R A\), with its given left current action. Convert it to a right module by \(m\cdot h=\mathcal S(h)m\). Then \(M\otimes_H^{\mathbf L}A\) identifies with the original source \(A\otimes_H^{\mathbf L}M\). The displayed bar formulas below are strict formulas on the ordinary relative bar; identifying that bar with the absolute derived source requires the flatness or resolution condition recorded below.

Give every right \(H\)-module \(M\) the trivial left coaction

\[
\rho(m)=1\otimes m.
\tag{2}
\]

This is a stable anti-Yetter–Drinfeld coefficient. Indeed, cocommutativity and the antipode identity give

\[
\sum \mathcal S(h_{(3)})h_{(1)}\otimes m\cdot h_{(2)}
=1\otimes m\cdot h,
\qquad m\cdot1=m.
\tag{3}
\]

For a primitive \(X\), the first identity is simply cancellation of \(-X\otimes m\) and \(X\otimes m\), leaving \(1\otimes m\cdot X\). Thus the construction does not assume that currents act trivially. The general coefficient statement is [Kowalzig–Krähmer, Lemma 5.1](https://arxiv.org/abs/1011.3471); their Section 4 supplies the cyclic dual whose underlying simplicial complex is the module bar.

## Explicit cyclic operator

Put \(C_r=M\otimes_A H^{\otimes_A r}\). Use the reversed face numbering

\[
\begin{aligned}
d_0(m;h_1,\ldots,h_r)&=(m;h_1,\ldots,h_{r-1})\epsilon(h_r),\\
d_i(m;h_1,\ldots,h_r)&=(m;h_1,\ldots,h_{r-i}h_{r-i+1},\ldots,h_r),\quad0<i<r,\\
d_r(m;h_1,\ldots,h_r)&=(m\cdot h_1;h_2,\ldots,h_r).
\end{aligned}
\tag{4}
\]

The degeneracy \(s_i\) inserts the unit in position \(r-i+1\), counting the \(H\)-factors from one. The cyclic operator is

\[
\boxed{
t_r(m;h_1,\ldots,h_r)
=\sum\bigl(m\cdot h_{1(1)};
h_{2(1)},\ldots,h_{r(1)},
\mathcal S(h_{r(2)})\cdots\mathcal S(h_{1(2)})\bigr).
}
\tag{5}
\]

Formula (5) is the specialization of [Kowalzig–Krähmer, Theorem 4.1 and equation (4.1)](https://preprints.ihes.fr/storage/CyclicStructuresSubmit.pdf) to (1)–(2). It uses only coproduct, antipode, and the original coefficient action; no averaging or factorial occurs. In degree one,

\[
\boxed{t_1(m;X)=(m\cdot X;1)-(m;X).}
\tag{6}
\]

The extra degenerate term is necessary: merely rotating or negating the current label would fail to retain the coefficient action. Directly, \(t_1^2=1\), \(d_0t_1=d_1\), and \(d_1t_1=d_0\). The full cyclic identities follow from the same Hopf identities and (3).

## Degree-zero circle and evaluator

Pass to the normalized mixed complex of the cyclic module. Since \(s_0(m)=(m;1)\) and \(t_1(m;1)=(m;1)\), every term in the degree-zero Connes operator is degenerate. Thus its normalized value is

\[
\boxed{B_0(m)=0.}
\tag{7}
\]

This holds before taking homology and for every state in the coefficient module. In particular, this circle operator does not turn a stress state into its logarithmic-coordinate vacuum contact. With homological convention \(|u|=-2\), every \(m\in C_0\) is already a cycle of \((C[[u]],b+uB)\), with no higher correction. Consequently

\[
\boxed{HC^-_0(C)\longrightarrow H_0(C,b)\text{ is surjective}.}
\tag{7a}
\]

This claim only concerns degree zero. It does not assert that \(B\) vanishes in higher degrees or that the entire circle action is trivial.

Let \(T\) be an \(A\)-module and let \(f:M\to T\) satisfy the actual Ward invariance

\[
f(m\cdot h)=\epsilon(h)f(m).
\tag{8}
\]

Then

\[
\boxed{
f_r(m;h_1,\ldots,h_r)
=f(m)\prod_{i=1}^r\epsilon(h_i)
}
\tag{9}
\]

defines a morphism from (4)–(5) to the constant cyclic module \(T\). For \(d_r\), condition (8) gives the needed \(\epsilon(h_1)\), while every other face uses multiplicativity of \(\epsilon\); each degeneracy contributes \(\epsilon(1)=1\). Explicitly, cyclicity is

\[
\begin{aligned}
f_rt_r(m;h_1,\ldots,h_r)
&=\sum f(m\cdot h_{1(1)})
\prod_{i=2}^r\epsilon(h_{i(1)})
\prod_{i=1}^r\epsilon(\mathcal S(h_{i(2)}))\\
&=f(m)\prod_{i=1}^r\epsilon(h_i)
=f_r(m;h_1,\ldots,h_r).
\end{aligned}
\tag{9a}
\]

Therefore the normalized Tate evaluator \(\pi_N\) extends through this circle construction on its original integral coefficient module. Its extension is still a map to \(A\), with the same state values. The proof uses the full nontrivial Ward action; it uses its annihilation by the evaluator, not its disappearance from the source.

Likewise, a generic-fiber evaluator into \(K[q]/(q^{N+1})\), or its residue into the quotient by \(A\), extends through exactly the same formulas. The cyclic identities do not distinguish integral from fractional invariant values. In particular, they do not remove the retained value

\[
\pi_N(\omega/12)=\frac1{12}\frac{qP'(q)}{P(q)}
\tag{10}
\]

or its specified unnormalized coefficient \([q^n]\mathsf Z_N(\omega/12)=n\dim V_n/12\).

## Actual stable coefficient extension

For any chosen \(b\in M\otimes_RK\), define its smallest stable enlargement by

\[
M\langle b\rangle=M+bH\subset M\otimes_RK,
\tag{11}
\]

where the right action remains the antipode-translated actual current action. This definition guarantees stability; no stability of an independently proposed physical dual sheaf is presumed. For \(b=\omega/12\),

\[
M\subset M\langle b\rangle\subset \tfrac1{12}M.
\tag{12}
\]

Generic-fiber Ward invariance extends (8) to \(M\langle b\rangle\), so the exact scalar image is

\[
\boxed{
\pi_N(M\langle b\rangle)=A+A\pi_N(b).
}
\tag{13}
\]

The forward inclusion follows from \(\pi_N(bh)=\epsilon(h)\pi_N(b)\); the reverse inclusion follows from the original vacuum and \(b\) themselves. Formula (9) is therefore an actual cyclic evaluator into this fractional \(A\)-module. Applying (7a) to \(b\) supplies a negative-cyclic lift without making (13) integral. The coefficient source retains every original state and current relation. It has not been identified with a geometric dual-state extension of the chiral sheaf or a collision map.

This is compatible with the literal holomorphic relation \(\alpha\omega=\sum_i u_i\circ v_i\): that equality remains an equality of coefficient states in (11). What cyclic functoriality adds is the same relation in the larger cyclic module; it does not divide it by \(\alpha\).

## A complete algebraic obstruction model

The preceding limitation can be witnessed without truncating a vacuum representation. Let \(R\) be a DVR over a prime \(p\), let \(A=R[q]/(q^{N+1})\) with \(N\ge1\), and put \(H=A[X]\) with primitive \(X\). Give the free module \(M=Av\oplus Aw\) the full right action

\[
vX=0,\qquad wX=pw.
\tag{14}
\]

Its coinvariant is

\[
M\otimes_HA=Av\oplus(A/pA)w,
\tag{15}
\]

so its generic fiber is the vacuum line. The normalized invariant evaluator is \(f(v)=1\), \(f(w)=0\). The actual coefficient equality \(pw=wX\) is a nonunit-cleared state relation on the entire source.

Inside \(M_K\), set

\[
e=\frac{qv+w}{p},\qquad M^+=Av\oplus Ae.
\tag{16}
\]

Since \(w=pe-qv\), this enlargement contains \(M\), and

\[
eX=w=pe-qv\in M^+.
\tag{17}
\]

It is therefore an actual stable coefficient extension with

\[
\boxed{f(e)=\frac qp\notin A.}
\tag{18}
\]

Both coefficient modules are \(A\)-free, and \(H\) is \(A\)-free, so their ordinary bar complexes compute the derived coinvariants. Both carry the complete cyclic operator (5); both retain the literal state relation; (7a) gives a negative-cyclic lift of \(e\); and the evaluator is a cyclic map to \(A+Aq/p\). Thus even the derived statement with generic vacuum exhaustion, a genuine full state relation, and an automatic negative-cyclic lift does not imply saturation of the scalar image. This model is a Hopf-module obstruction model, not a VOA or a counterexample to the Lin–Pei proposition. It does not model additional OPE, pairing, or conformal central data.

## Derived and cyclotomic boundary

The ordinary bar above computes the desired derived tensor when the usual coefficient-flatness conditions hold. No such flatness of the full integral \(\mathfrak l_N\), or of its enveloping algebra over the nilpotent Tate base, is added here. The construction in [integral-hasse-residue.md](integral-hasse-residue.md) proves alternation and actual module action for a quotient by all Hasse images; it does not prove that this image is saturated or that the quotient is flat. The state sheaf being flat does not make that quotient flat. The Tate construction explicitly uses semifree resolutions when necessary.

An augmented simplicial Hopf replacement \(\widetilde H_\bullet\to H\) with compatible coefficient replacement \(\widetilde M_\bullet\to M\) would suffice if its terms are flat enough over \(A\) to compute the bar and its realization is equivalent to the original algebra-module pair. Formulas (1)–(5) then apply in each simplicial degree, commute with the replacement maps, and totalize to a derived cyclic source. The weak equivalence condition is essential: a free Lie resolution followed by enveloping algebras is not automatically a resolution of the ordinary enveloping algebra when the original Lie module is nonflat. Replacing \(H\) by an arbitrary associative semifree resolution likewise retains a derived bar but does not automatically retain its cocommutative comultiplication and (5). No compatible Hopf replacement of the actual \(\mathfrak l_N\) is constructed here.

The construction supplies cyclic structure, hence a Connes mixed complex on the relative bar. It does not supply maps from a \(p\)-fold covering or from Tate-fixed points back to this same coefficient source. In particular, (4)–(5) are \(A\)-linear and keep the parameter \(q\) fixed. A comparison with the Tate node obtained from \(q\mapsto q^p\) additionally needs a semilinear map of the current and coefficient source for that base map.

There is an elementary reason that a coefficient power cannot simply be added to these formulas. A natural \(A\)-linear diagonal \(\delta_M:M\to M^{\otimes p}\), natural for scalar endomorphisms of arbitrary coefficient modules, would satisfy

\[
(a^p-a)\delta_M=0\qquad(a\in A).
\tag{19}
\]

For a torsionfree coefficient module over characteristic zero, taking \(a=2\) forces \(\delta_M=0\). Thus such an ordinary tensor diagonal cannot also send the vacuum to its nonzero \(p\)-fold tensor. A Tate-valued diagonal can evade this elementary obstruction; its target and its compatibility with the full current source must then be constructed. It is not an extra operator already contained in (5).

Similarly, a nontrivial coefficient coaction could change the degree-zero circle operator: the unreduced term of \(t_1s_0(m)\) would become \(\sum(m_{(0)};m_{(-1)})\), rather than \((m;1)\). Producing such a coaction requires a new coassociative, counital operation satisfying the anti-Yetter–Drinfeld and stability identities with the actual Ward action. The present vertex-state and Hasse-current data have not supplied that operation. This is a concrete possible input, rather than permission to replace the trivial coaction silently.

A scalar Frobenius on the character series is not the missing coefficient or covering map. The marked dual extension and a compatible covering map remain separate from the formal existence of (5).
