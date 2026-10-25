# Adjoint chain reduction and the marked linking obstruction

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full for this continuation. The [marked Arf plane](selected-arf-plane.md) has a strict chain realization for the actual degree-zero physical order acting by commutators. Its distinguished vector survives that chain reduction as a split trivial coefficient. This construction therefore does not annihilate the selected phase.

There is also a precise obstruction to extending the same reduction across actual creation and annihilation between the conformal line and the critical grade. Two successive adjoint actions give the scalar \(rXc\). On trace-zero circle operators this is exactly \(\operatorname{Tr}(CD)\), the crossed term in the [circle quadratic defect](selected-circle-characteristic-ambiguity.md). Thus the failure of strict marked reduction under the missing channel is detected by a specified actual evaluation product, rather than only by an abstract distinction between adjoint modules and bimodules.

## The actual adjoint action

Let \(R\) be the supplied DVR above two, let \(n\) be odd, and retain

\[
P=A_n,\qquad d=\operatorname{rank}_R P\in2\mathbb Z_{>0},
\qquad E=\operatorname{End}_R(P),\qquad k=R/2R,
\qquad \nu=n/12.
\tag{1}
\]

Evenness of \(d\) remains a branch assumption. The finite physical state order \(C_n\subseteq E\) is associative and finite free over \(R\). Its commutator Lie algebra acts on \(E\) by

\[
a\cdot X=[a,X].
\tag{2}
\]

After reduction, use \(\mathfrak g=C_n\otimes_R k\) as an abstract Lie algebra with its indicated action on \(\overline E=E/2E\). No injectivity of \(C_n/2C_n\to E/2E\) is required. This distinction matters when the physical order is not saturated.

Put

\[
\mathcal K=\{(X,X):\operatorname{Tr}X=0\},
\qquad
\mathcal M=\{(X,X+sI):X\in\overline E, s\in k\}.
\tag{3}
\]

These are the isotropic submodule and its orthogonal complement in the doubled trace quadratic carrier. Both are \(\mathfrak g\)-stable, because trace kills commutators and \([a,I]=0\). The coefficient quotient is the exact sequence

\[
\boxed{
0\longrightarrow\mathcal K\longrightarrow\mathcal M
\xrightarrow{\ p\ } k^2\longrightarrow0,
\qquad
p(X,X+sI)=(\operatorname{Tr}X,s).
}
\tag{4}
\]

The action on \(k^2\) is trivial. All three terms are finite free over \(k\), and (4) is split as a sequence of \(k\)-modules. It need not split equivariantly.

The descended quadratic function and mark are

\[
q(t,s)=2\nu\bigl(t^2+st+(d/2)s^2\bigr)\pmod R,
\qquad
v=(0,1),\qquad q(v)=\nu d\pmod R.
\tag{5}
\]

These formulas retain general \(k\), including a nonreduced ring; no coefficient is identified with its square. The actual integral projector provides the identity used in the strict coefficient lift

\[
\boxed{\jmath:k\longrightarrow\mathcal M,
\qquad\jmath(s)=(0,sI).}
\tag{6}
\]

It is \(\mathfrak g\)-linear. The map \(\sigma:\mathcal M\to k\) extracting \(s\) is also \(\mathfrak g\)-linear and satisfies \(\sigma\jmath=\operatorname{id}\). Thus the marked direction already has a canonical split trivial coefficient before taking any homology.

## A strict Chevalley chain comparison

Use the explicit Chevalley chain complex

\[
C_q(\mathfrak g;M)=\bigwedge^q_k\mathfrak g\otimes_k M
\tag{7}
\]

with its ordinary action and bracket differential. The usual signs may be kept integrally before reduction. Since \(\mathfrak g\) is finite free over \(k\), all exterior powers are free. Applying (7) to (4) gives a degreewise split exact sequence of actual complexes

\[
\boxed{
0\longrightarrow C_\bullet(\mathfrak g;\mathcal K)
\longrightarrow C_\bullet(\mathfrak g;\mathcal M)
\xrightarrow{\ p_\bullet\ }
C_\bullet(\mathfrak g;k)\otimes_k k^2
\longrightarrow0.
}
\tag{8}
\]

This statement concerns the displayed complexes, so it does not require a separate assertion that a particular integral Chevalley complex resolves an enveloping-algebra module. The state order supplies every action and bracket in (7).

The map \(p_\bullet\) preserves the degree-zero quadratic value (5). Indeed, the action part of any boundary into \(\mathcal M\) belongs to \(\mathcal K\); the quotient action is zero. Consequently the function (5) is well defined on the degree-zero image of (8), including its polarization

\[
2\nu(st'+s't).
\tag{9}
\]

This is a quadratic function on the specified degree-zero quotient, not a claimed quadratic Poincaré structure on the entire Chevalley complex.

Equation (6) and its retraction induce chain maps

\[
C_\bullet(\mathfrak g;k)
\underset{\sigma_\bullet}{\overset{\jmath_\bullet}{\rightleftarrows}}
C_\bullet(\mathfrak g;\mathcal M),
\qquad \sigma_\bullet\jmath_\bullet=\operatorname{id}.
\tag{10}
\]

In degree zero, \(H_0(\mathfrak g;k)=k\), since the coefficient action is trivial. The marked class \((0,I)\) therefore cannot be a boundary in this adjoint complex. Its image \(v\) in (8) likewise survives. The nonzero value in the branch \(d\equiv2\pmod4\) has not been removed by passing from finite carriers to actual adjoint-current chains.

In particular, a homotopy nulling the mark while preserving (10) is impossible. A more comprehensive native comparison must leave this split adjoint model or introduce additional relations whose effect on the quadratic value is retained explicitly.

## The other coordinate has a definite extension cocycle

There is a useful distinction between the marked \(s\)-coordinate and the trace \(t\)-coordinate. Choose a matrix \(e\in\overline E\) with \(\operatorname{Tr}e=1\), possible by a mixed rank-one evaluation. The linear section

\[
(t,s)\longmapsto(te,te+sI)
\tag{11}
\]

of (4) has equivariance defect

\[
\boxed{\quad
\chi_e(a)=[a,e]\in\ker\operatorname{Tr}.
\quad}
\tag{12}
\]

Jacobi gives

\[
\chi_e([a,b])=a\cdot\chi_e(b)-b\cdot\chi_e(a),
\tag{13}
\]

so (12) is the explicit Lie one-cocycle of the trace extension. Changing \(e\) by a trace-zero matrix changes it by a coboundary. The resulting connecting chain sends a degree-one trivial-coefficient cycle \(a\) in the \(t\)-direction to \([a,e]\); its \(s\)-direction is zero.

An equivariant section in the \(t\)-direction exists exactly when the centralizer of the physical image in \(\overline E\) contains a trace-one matrix. For example, if that image is the full matrix algebra, its centralizer consists of scalar matrices, all of trace \(d\lambda=0\) in \(k\). The trace direction then does not split, even though the marked direction always does. This is an actual extension class of coefficient modules, not an inferred disappearance of the mark from higher derived terms.

## The actual conformal linking channel

Now impose the conformal-line branch \(V_2=K\omega\), with \(n\ge3\). The existing full channel and its projector localization give actual integral mode blocks

\[
B_u\omega=nu,
\qquad
B_v^\dagger z=\frac{B(v,z)}{12}\omega,
\qquad u,v,z\in P.
\tag{14}
\]

Since \(n\) is a unit at two, their rescalings give every creator \(c:R\omega\to P\) and the row lattice

\[
Q_S=\{S(v,-):v\in P\}\subseteq P^*,
\qquad S=\frac n{12}B.
\tag{15}
\]

All these maps are actual compressed state-mode operations. Within the two-grade carrier \(W=R\omega\oplus P\), write them as

\[
\ell(c)=\begin{pmatrix}0&0\\c&0\end{pmatrix},
\qquad
u(r)=\begin{pmatrix}0&r\\0&0\end{pmatrix},
\qquad c\in P, r\in Q_S.
\tag{16}
\]

Their two products are the actual evaluations

\[
u(r)\ell(c)=\begin{pmatrix}r(c)&0\\0&0\end{pmatrix},
\qquad
\ell(c)u(r)=\begin{pmatrix}0&0\\0&c\otimes r\end{pmatrix}.
\tag{17}
\]

These identities take place in the finite associative operator algebra generated by these blocks and the two diagonal physical orders. They do not assert that compression of every global current is a Lie representation; excursions through other grades have not been removed from an arbitrary current commutator.

## The two-action obstruction to a marked reduction

Reduce the two-grade carrier modulo two and put \(\mathscr E=\operatorname{End}_k(\overline W)\). Extend the quadratic function to \(\mathscr E\) by \(Q_W(Z)=\nu\operatorname{Tr}(\widetilde Z^2)\bmod R\), and use its double. Embed the previous trace-zero diagonal as

\[
\mathcal K_P=
\left\{\left(\begin{pmatrix}0&0\\0&X\end{pmatrix},
\begin{pmatrix}0&0\\0&X\end{pmatrix}\right):
\operatorname{Tr}X=0\right\}.
\tag{18}
\]

The critical projector gives the original mark

\[
\mathfrak m=(0,e_P),\qquad
e_P=\begin{pmatrix}0&0\\0&I_P\end{pmatrix}.
\tag{19}
\]

Suppose a proposed strict isotropic reduction uses a submodule \(\mathcal K'\) which contains (18), is stable under the simultaneous adjoint actions of the actual blocks (16), and retains the mark. The last requirement entails

\[
\mathfrak m\in(\mathcal K')^\perp.
\tag{20}
\]

For a trace-zero critical matrix \(X\), the first adjoint action is the creator with column \(-Xc\). The second is

\[
\boxed{
\left[u(r),\left[\ell(c),
\begin{pmatrix}0&0\\0&X\end{pmatrix}\right]\right]
=\begin{pmatrix}-rXc&0\\0&Xc\otimes r\end{pmatrix}.
}
\tag{21}
\]

Thus simultaneous adjoint stability forces the diagonal pair of the matrix in (21) into \(\mathcal K'\). Pairing it with (19) gives

\[
\boxed{\quad
\beta_W\bigl(\mathfrak m,(Z,Z)\bigr)
=2\nu\,rXc\pmod R.
\quad}
\tag{22}
\]

Multiplication by \(2\nu\) embeds \(k\) into the half-valued linking group. Consequently (20) forces

\[
rXc=0\quad\text{in }k
\quad\text{for every }c\in\overline P, r\in\overline{Q_S},
\operatorname{Tr}X=0.
\tag{23}
\]

For \(d\ge2\), condition (23) is equivalent to \(\overline{Q_S}=0\). Indeed, if a row \(r\) has a nonzero entry \(r_i\), choose \(j\ne i\), \(c=e_j\), and the trace-zero mixed matrix \(X=E_{ij}\). Then \(rXc=r_i\ne0\). The converse is immediate.

We have proved the following obstruction over the general supplied DVR, without passing to its residue field:

\[
\boxed{
S(P,P)\not\subseteq2R
\quad\Longrightarrow\quad
\text{no strict adjoint-stable extension of (18) can retain (19)
through an orthogonal isotropic quotient.}
}
\tag{24}
\]

Here (18) is the entire mixed-endomorphism reduction used to construct the marked Arf plane. The matrix \(X\) in this proof is available in that mixed carrier; it is not automatically a physical state-zero-mode operator. This distinction is unnecessary in the residual-rank-at-least-two case below, where actual state operators already witness the same obstruction.

Vanishing of the particular obstruction in (24) does not construct a full native reduction. Other grades, root transport, the old source, and higher relations remain. Likewise a derived correction with new homotopies is not excluded: it must compensate the explicit scalar (22), rather than regard both adjoint actions as automatically preserving the old marked quotient.

## The same obstruction is the circle cross term

Take a rank-one actual circle operator \(C=c\otimes r\), and an actual circle operator \(D\) whose trace is zero modulo two. Set \(X=D\) in (21). Then

\[
\boxed{rDc=\operatorname{Tr}(CD).}
\tag{25}
\]

This identifies the failure of marked orthogonality under the two actual linking operations with the exact polarization

\[
\Theta_T(C+D)-\Theta_T(C)-\Theta_T(D)
=\operatorname{Tr}(CD)\pmod2
\tag{26}
\]

whenever the two circle operators have even trace. Thus the quadratic cross term is already forced by the attempt to extend the adjoint Arf reduction through the conformal channel.

For example, when the normalized pairing \(S\) has a unimodular rank-two summand, its pairing order contains actual matrix units \(C=E_{12}\) and \(D=E_{21}\) supported on that summand. Both have trace zero, and (25) is one. They are represented by finite integral circle states by the existing channel theorem. This is a fully physical witness to the nonzero crossed term, without replacing the physical order by all matrices. Such a summand exists whenever the residue-field rank of \(S\) is at least two, by the local Gram splitting used in [the circle criterion](selected-circle-characteristic-ambiguity.md).

The exact cocycle (12) and the crossed term (25) solve different problems. The first measures failure of a trace-one coefficient lift to commute with degree-zero physical operations. The second measures failure of the marked isotropic reduction under genuine creation and annihilation through another grade. Neither is eliminated by the strict chain map (8).

## The remaining comparison

The adjoint Chevalley construction is now explicit and normalization preserving. It retains the selected Arf plane and mark, including the quadratic cross pairing, but the mark is a split surviving class there. Adjoint-current homology by itself therefore supplies no new arithmetic vanishing.

The actual conformal linking channel identifies what must change when additional state products are admitted. Its two-step defect is (22), and on physical circle operators it is precisely the known quadratic polarization (26). A native derived comparison may compensate this defect by further coefficient or chain terms; it cannot obtain that compensation from a strict invariant extension of the old trace-zero diagonal under the hypothesis (24).

No Lin–Pei divisibility theorem, parity theorem, or quadratic null-homotopy is asserted. The new objects are the actual chain sequence (8), its marked retraction (10), the explicit extension cocycle (12), and the linking obstruction (21)–(26). They specify the chain-level interaction that the next coupled comparison must address.
