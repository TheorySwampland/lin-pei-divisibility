# A boundary of two-primary coverage

Status: complete author readback and the research lead's sole independent whole-proof review both passed; the note is frozen. This note derives a scope boundary and a complementary stabilization criterion from reviewed theorems and actual seeds. It does not construct a new universal presentation.

The [entry](../ENTRY.md) and [fixed problem](../input/problem.md) retain the universal objective. Write

\[
Z_X=P_X(j),\qquad a_X=P_X(0),\qquad d_X=\dim X_n
\quad\text{when }c(X)=24n.
\tag{1}
\]

The frozen [constant-coefficient theorem](tmf-character-normalization.md#exact-image-criterion) gives \(a_X\equiv d_X\pmod{24}\). Thus Lin–Pei is equivalent to \(12\mid n a_X\), and tensor products satisfy the exact identity \(a_{X\otimes Y}=a_Xa_Y\).

## The covered class

Let \(\mathcal C_2\) consist of the actual VOAs covered by the [two-primary inner-character theorem](two-primary-inner-character.md): coherent finite-two-group compact inner orbifolds of \(V_{D_{24n}^+}\), every actual strongly rational holomorphic conformal extension of such a two-group fixed algebra, and the stated extensions of \(F^K\) with \(F\) strongly rational holomorphic framed and \(K\) a finite frame-preserving two-group. All these VOAs satisfy

\[
X\in\mathcal C_2
\quad\Longrightarrow\quad
3\mid a_X,
\qquad
2^{\max(0,2-v_2(n))}\mid a_X.
\tag{2}
\]

The first assertion holds for every \(n\), including \(3\mid n\), when the fixed problem does not require a factor three. This extra divisor imposes an actual restriction on coverage.

For clarity, a finite-group orbifold step below means an actual coherent magnetic orbifold satisfying the hypotheses of the frozen [finite-group elliptic congruence](finite-group-elliptic-congruence.md). In particular, the fixed algebra is strongly rational, the full anomaly is trivialized coherently, and the stated magnetic extension exists. A zigzag permits either direction of such a step and preserves the central charge. No closure under arbitrary conformal extensions is assumed.

For a two-group step \(X\leftrightarrow Y\), that theorem gives

\[
|H|a_Y\equiv a_X\pmod3,
\qquad
3\mid a_X\ \Longleftrightarrow\ 3\mid a_Y.
\tag{3}
\]

Here the first formula is written in the direction in which \(Y\) is the magnetic orbifold of \(X\); the second is independent of direction because \(|H|\) is a unit modulo three. Consequently every VOA connected to \(\mathcal C_2\) by any finite two-group orbifold zigzag still has \(3\mid a_X\). The same conclusion holds for a zigzag using any groups of order prime to three. It is the zero or nonzero status modulo three that is preserved; the residue itself can change by a unit.

## An actual missing object

The reviewed [Gemünden–Keller seed](metacyclic-character-transfer.md#known-charge-72-example) is an actual strongly rational holomorphic VOA \(S\) with

\[
c(S)=72,\qquad
Z_S=q^{-3}+12q^{-1}+200+O(q),
\qquad
b:=a_S\equiv200\equiv8\pmod{24}.
\tag{4}
\]

In particular \(3\nmid b\) and \(8\mid b\). Thus \(S\notin\mathcal C_2\), and (3) excludes every two-group orbifold zigzag from \(\mathcal C_2\) to \(S\). More generally,

\[
a_{S^{\otimes r}}=b^r\not\equiv0\pmod3
\qquad(r\ge1).
\tag{5}
\]

These are actual examples in the fixed VOA category, not formal character polynomials. They satisfy Lin–Pei; their obstruction is to a presentation in the covered class.

This also rules out a coverage statement asserting \(V\otimes S\in\mathcal C_2\), or connection to that class by such a zigzag, for every target VOA \(V\). Take \(V=S\). Then

\[
c(S\otimes S)=144,\qquad n=6,
\qquad
a_{S\otimes S}=b^2\equiv200^2\equiv16\pmod{24}.
\tag{6}
\]

Its critical dimension is therefore nonzero modulo three. At \(n=6\), Lin–Pei requires only divisibility by two, which (6) satisfies. The contradiction concerns the unnecessary factor three imposed by \(\mathcal C_2\), not the conjecture. This example does not rule out a narrower coverage statement restricted to original parameters \(3\nmid n\).

## The complementary fixed stabilization

The reviewed [iterated super-permutation seed](iterated-super-permutation-odd-seed.md) supplies an actual strongly rational holomorphic VOA \(Q\) with

\[
c(Q)=96,\qquad e:=a_Q\text{ odd},\qquad3\mid e.
\tag{7}
\]

Let \(V\) be any target VOA at charge \(24n\), and put \(a=a_V\). Its product with this one fixed seed has parameter \(n+4\) and polynomial constant \(ae\). Since \(3\mid e\), its three-primary target is automatic. Since \(e\) is odd and \(n+4\equiv n\pmod4\),

\[
\begin{aligned}
\text{Lin–Pei for }V\otimes Q
&\Longleftrightarrow 12\mid(n+4)ae\\
&\Longleftrightarrow 4\mid na.
\end{aligned}
\tag{8}
\]

Thus \(Q\) retains the full two-primary target for every \(n\), including the required factor four when \(n\) is odd. It also gives \(3\mid a_{V\otimes Q}\) for every \(V\), removing the particular modulo-three obstruction in (2)–(6). This is an arithmetic compatibility statement only. It does not put \(V\otimes Q\) in \(\mathcal C_2\), construct a common base, or provide a frame.

A precise structural mechanism that would now suffice for the universal two-primary target is:

> For every target \(V\), exhibit \(V\otimes Q\) as an actual holomorphic extension of \(F^K\), with \(F\) strongly rational holomorphic framed and \(K\) a finite frame-preserving two-group, or exhibit another presentation covered by the two-primary inner-character theorem.

This is a remaining coverage problem, not a consequence of (8). The existing [stabilization gate](../msg/literature-universal-stabilization-gate-2026-10-07.md) supplies the seed and cancellation; the new theorem identifies a larger class in which such a presentation would be sufficient.

## The three-primary comparison

There is a complementary restriction. Let \(\mathcal C_3\) be the actual compact inner three-group orbifolds and fixed-base extensions covered by the [three-primary inner-character theorem](three-primary-inner-character.md). That theorem gives

\[
X\in\mathcal C_3\quad\Longrightarrow\quad8\mid a_X
\qquad\text{for every }n.
\tag{9}
\]

In particular, the odd-constant seed \(Q\) lies outside \(\mathcal C_3\). Along an actual odd-order orbifold step, the finite-group elliptic congruence gives \(|H|a_Y\equiv a_X\pmod4\). Hence divisibility by four, and also parity, is preserved along every such zigzag. This excludes \(Q\) even from that enlarged class. It does not assert preservation of the stronger divisor eight along arbitrary odd-order steps.

Likewise a proposed universal statement \(V\otimes Q\in\mathcal C_3\) fails at \(V=Q\): its polynomial constant \(e^2\) is odd, whereas its parameter is eight and Lin–Pei requires only the already present factor three.

The seed \(S\) is arithmetically compatible with \(\mathcal C_3\)'s extra divisor eight, because \(8\mid b\). Moreover \(3\nmid b\), so

\[
\begin{aligned}
\text{Lin–Pei for }V\otimes S
&\Longleftrightarrow12\mid(n+3)ab\\
&\Longleftrightarrow3\mid na.
\end{aligned}
\tag{10}
\]

Equations (8) and (10) recover the exact two-seed equivalence from the stabilization gate. They indicate the compatible assignment: use \(Q\) for the two-primary covering problem and \(S\) for the three-primary covering problem. Neither of these two actual presentations is supplied here, and neither follows from general orbifold connectivity alone.

## Review

The argument uses only the stated scopes of the two inner-character theorems, the finite-group elliptic congruence, the character constant normalization, and the two frozen actual seed constructions. No new seed computation, subgroup classification, anomaly calculation, or universal coverage theorem is assumed. Complete author readback passed the entire saved argument and all ten numbered displays, including the scope of the orbifold zigzags, both actual counterexamples to universal coverage, the complementary cancellation identities, and the distinction between modulo-four and modulo-eight transfer. The research lead's sole independent whole-proof review checked all ten displays against the frozen theorem scopes, congruence hypotheses, character normalization, and actual seed statements, and passed without correction. The note is frozen.
