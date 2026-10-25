# A canonical Arf plane for the selected second bit

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full. This note continues the [selected exterior comparison](selected-exterior-comparison.md), in the even-rank branch of the odd-\(n\) dyadic problem. It constructs a canonical isotropic reduction of the doubled endomorphism quadratic carrier to a plane. The plane retains the original selected quarter-phase and its Arf coefficient is exactly the second characteristic bit.

The reduction also exposes a concrete descent obstruction. An evaluation-and-coevaluation graph makes this plane metabolic after adjoining a third root of unity, even when the selected integer rank is \(2\pmod4\). Thus metabolicity over an unrestricted supplied DVR does not preserve the selected characteristic value. The two resulting graph choices are exchanged by quadratic Frobenius; over binary coefficients their descent is precisely the missing second bit. These are finite carrier calculations, not a quadratic null-homotopy of the native OPE complex.

## The actual finite carrier

Retain the supplied DVR \(R\) above two, its fraction field \(K\), odd \(n\), and the actual critical free state module

\[
P=A_n,\qquad d=\operatorname{rank}_R P,\qquad
E=\operatorname{End}_R(P),\qquad
k=R/2R,\qquad \nu=\frac n{12}.
\tag{1}
\]

Assume in this note that \(d\) is even. This is a branch assumption, not a parity theorem. Put \(m=d/2\); only \(m\bmod2\) will enter the residual quadratic form.

The canonical dual \(P^*\) is realized by the accepted graded dual-state lattice. Thus

\[
E=P\otimes_R P^*,\qquad
\operatorname{tr}(p\otimes\phi)=\phi(p),\qquad
I_P=\operatorname{coev}_P
\tag{2}
\]

are the actual mixed evaluation and coevaluation operations. Neither perfectness of the original invariant form on \(P\) nor integral matrix saturation of the physical zero-mode order is assumed. As in [the mixed-dual construction](quadratic-ope-descent.md), its grade-zero identification between the dual vacuum line and the original vacuum line need not extend to a module-intertwining sewing map. The formulas here use the finite mixed carrier and do not silently add that extension. The critical scalar \(I_P\) itself is an actual state operator by the [integral projector theorem](selected-scalar-channel.md).

On \(\overline E=E/2E\), use the quadratic function

\[
Q(X)=\nu\operatorname{Tr}(\widetilde X^2)\pmod R,
\tag{3}
\]

where a tilde denotes any integral lift. Changing a lift by \(2Z\) changes the trace by \(4\operatorname{Tr}(\widetilde XZ+Z^2)\), so (3) is well defined because \(4\nu=n/3\in R^\times\). Its polarization is

\[
\beta(X,Y)=2\nu\operatorname{Tr}(XY)\pmod R.
\tag{4}
\]

The trace pairing on \(E\) is unimodular, independently of the Gram form on \(P\). Identifying \((\tfrac12R)/R\) with \(k\), (4) is its reduction multiplied by the unit \(n/3\). The construction is the normalization-preserving version of the actual endomorphism pullback in [quadratic OPE descent](quadratic-ope-descent.md).

The [selected determinant identity](selected-relative-characteristic.md) for \(T=\mathcal K_n^\circ\) gives

\[
Q(\overline T)=Q(I_P)=\nu d\pmod R,
\qquad
q_2(T)=\binom d2\bmod2=m\bmod2.
\tag{5}
\]

Equation (5) compares their selected values. It does not assert a native homotopy from the state representing \(T\) to the critical identity.

## A canonical isotropic reduction

Consider the doubled carrier \((\overline E\oplus\overline E,Q\oplus Q)\). The trace-zero diagonal

\[
\boxed{
\mathcal K=
\{(X,X):\operatorname{Tr}X=0\}\subseteq
\overline E\oplus\overline E
}
\tag{6}
\]

is a direct summand of rank \(d^2-1\). Trace is surjective on matrix endomorphisms, and hence its kernel is a direct summand over \(k\), including when \(R\) is ramified and \(k\) is not a field.

For an integral matrix \(X\), Newton's identity gives

\[
\operatorname{Tr}(X^2)=(\operatorname{Tr}X)^2-2c_2(X).
\tag{7}
\]

If \(\operatorname{Tr}X\in2R\), then \(2\nu\operatorname{Tr}(X^2)\in R\). Thus \((Q\oplus Q)|_{\mathcal K}=0\). Its polarization vanishes on \(\mathcal K\) as well. Both statements are integral consequences of (7), not finite-field specializations.

The annihilator of trace-zero matrices under the perfect trace pairing is \(kI_P\). Therefore

\[
\mathcal K^\perp
=\{(X,Y):Y=X+sI_P\text{ for some }s\in k\}.
\tag{8}
\]

The coordinates

\[
t=\operatorname{Tr}X,\qquad Y=X+sI_P
\tag{9}
\]

identify \(\mathcal K^\perp/\mathcal K\) canonically with \(k^2\). Here \(d=0\) in \(k\), so the two matrix traces agree. The kernel of (9) is exactly (6), and surjectivity follows from surjectivity of trace. No choice of a trace-one matrix is part of the resulting isomorphism.

Using (7) and lifting \(Y\) as \(X+sI_P\) gives the exact descended quadratic function

\[
\begin{aligned}
Q(X)+Q(X+sI_P)
&=\nu\bigl(2\operatorname{Tr}(X^2)+2s\operatorname{Tr}X+ds^2\bigr)\\
&=2\nu\bigl(t^2+st+ms^2\bigr)\pmod R.
\end{aligned}
\tag{10}
\]

Consequently the canonical residual object is the plane

\[
\boxed{
\mathscr A_m=(k^2,q_m),\qquad
q_m(t,s)=2\nu(t^2+st+ms^2).
}
\tag{11}
\]

Its polarization is \(2\nu(st'+s't)\), a nonsingular alternating pairing. The construction is valid over every supplied \(R\). It does not identify a square \(t^2\) with \(t\) over a general coefficient ring.

The actual critical identity supplies the distinguished vector

\[
(0,I_P)\in\mathcal K^\perp,
\qquad
(0,I_P)\longmapsto (0,1),
\qquad
\boxed{q_m(0,1)=2\nu m=\nu d\pmod R.}
\tag{12}
\]

Thus the reduction retains the selected value on a specified vector, not only in a Gauss sum. Its representative \((0,I_P)\) uses no trace-one endomorphism. It removes all trace-zero matrix directions while preserving the entire residual half-value in the even-rank branch.

This is not the image of the doubled selected vector \((\overline T,\overline T)\). Equation (5) gives \(\operatorname{Tr}\overline T=d=0\) in \(k\), so that vector lies in \(\mathcal K\) and is killed by the reduction. The coefficient \(m=q_2(T)\) survives as the quadratic plane's Arf coefficient because of the known characteristic determinant; the surviving marked vector in (12) is the separate actual scalar identity in the second summand. No chain-level identification of those two marked constructions is claimed.

Over the binary coefficient ring, the polynomial underlying (11) is \(t^2+st+\overline m s^2\). Its symplectic basis vectors have values \(1\) and \(\overline m\), so its Arf invariant is \(\overline m=q_2(T)\). This can also be checked without classification: for \(\overline m=0\) it has a nonzero zero, while for \(\overline m=1\) each of its three nonzero vectors has value one. The general terminology and Gauss conventions agree with [Taylor, *Gauss Sums in Algebra and Topology*, §2](https://arxiv.org/pdf/2208.06319); the reduction and normalization above are direct calculations.

## The natural graph and its exact defect

For \(b\in k\), define

\[
F_b(X)=X+b\operatorname{Tr}(X)I_P.
\tag{13}
\]

On rank-one tensors this is the explicit evaluation-and-coevaluation operation

\[
p\otimes\phi\longmapsto
p\otimes\phi+b\phi(p)\operatorname{coev}_P.
\tag{14}
\]

It is natural under change of basis. Since \(d\) is even, \(F_b^2=I\) on \(\overline E\), and it preserves the trace polarization. Its graph

\[
\mathcal L_b=\{(X,F_bX):X\in\overline E\}
\tag{15}
\]

is therefore a bilinear Lagrangian direct summand. It contains \(\mathcal K\), and its image in (11) is the line \(s=bt\).

For any integral lift of \(b\), the exact quadratic defect is

\[
\boxed{
Q(X)+Q(F_bX)
=\nu(2+2b+db^2)(\operatorname{Tr}X)^2
=2\nu(1+b+mb^2)(\operatorname{Tr}X)^2\pmod R.
}
\tag{16}
\]

Changing the lift of \(b\) changes the coefficient by an element of \(R\). Taking a trace-one matrix shows that the necessary and sufficient condition for (15) to be a quadratic Lagrangian is

\[
\boxed{mb^2+b+1=0\quad\text{in }k.}
\tag{17}
\]

This is a complete criterion for the family (13); no classification of every possible Lagrangian or graph is asserted.

In particular, the binary-defined reflection \(F_1\) has

\[
Q(X)+Q(F_1X)=\nu d(\operatorname{Tr}X)^2\pmod R.
\tag{18}
\]

At a trace-one rank-one operator, its defect is exactly the selected value. Equation (18) exhibits the residual obstruction in an actual finite contraction operation. It does not cancel it.

For \(m=0\) in \(k\), equation (17) gives \(b=1\), and (15) is a quadratic Lagrangian. For \(m=1\), it becomes

\[
b^2+b+1=0.
\tag{19}
\]

Over \(\mathbb F_2\), neither possible scalar solves (19). Hence no binary-defined graph from the natural family (13) is quadratic isotropic when \(d\equiv2\pmod4\).

## The Artin–Schreier descent obstruction

The algebra

\[
k[b]/(b^2+b+1)
\tag{20}
\]

is finite étale of rank two: the formal derivative is one. Its involution is \(b\mapsto b+1\). It is the torsor of graph choices (15) in the residual second-bit branch.

For the binary coefficient ring, adjoining \(\zeta\) with

\[
\zeta^2+\zeta+1=0
\tag{21}
\]

gives the unramified quadratic extension \(\mathbb Z_2[\zeta]\), whose residue field is \(\mathbb F_4\). If \(d\equiv2\pmod4\), the two graphs \(\mathcal L_\zeta\) and \(\mathcal L_{\zeta^2}\) are actual quadratic Lagrangians after this extension. Their coefficients are integral; no division by two occurs in (14). Indeed, writing \(d=4a+2\), the coefficient in (16) is

\[
2+2\zeta+d\zeta^2
=2(1+\zeta+\zeta^2)+4a\zeta^2
\in4R.
\tag{22}
\]

Quadratic Frobenius exchanges the two graph choices. Their intersection is exactly \(\mathcal K\), since \(\zeta-\zeta^2\) is a unit and equality of the two graph outputs forces \(\operatorname{Tr}X=0\). In the quotient plane, they are its two conjugate isotropic lines. Neither line descends to a binary line. Over the binary coefficient field the residual plane is anisotropic, so there is no descended quadratic Lagrangian at all.

Nevertheless, for odd \(n\) and \(d\equiv2\pmod4\),

\[
\nu d\notin R
\tag{23}
\]

both before and after the unramified extension. Equivalently, the constant second characteristic bit remains one, and the integer class \(d\pmod4\) remains two. The extension has not made \(2\) vanish in \(R/4R\). The marked vector \((0,1)\) lies in neither isotropic line \(s=\zeta t\) nor \(s=\zeta^2t\), and its value is still nonzero. The extension has supplied an isotropic line that discards the distinguished-vector normalization when metabolic forms are identified with zero.

Thus a scalar-extension-compatible assertion that the doubled quadratic carrier is metabolic cannot by itself prove vanishing of the selected characteristic class. The countermechanism is the explicit natural graph (14), not merely an absence of a scalar trace or an ambiguity in Gauss-sum normalization. The earlier [general-DVR caution](quadratic-tate-refinement.md#general-dvr-scope) is realized here by an actual finite Lagrangian.

## The remaining native datum

The reduction (6)–(12) is canonical under conjugation and retains the actual critical identity. The trace-zero diagonal is preserved by the commutator action of the physical order. It need not be preserved by left and right multiplication separately: in full matrices, a trace-zero \(X\) can have \(\operatorname{Tr}(aX)\ne0\). Accordingly, this finite reduction has not been promoted to a subcomplex of the complete OPE sewing object.

A successful native comparison would need to supply that coherent reduction, or an equivalent quadratic relation, and preserve the distinguished value through the descent in (20). Choosing either graph after an allowed coefficient extension proves only metabolicity there. It supplies neither a descended binary graph nor vanishing of (12).

The result is a smaller and explicit residual carrier: after the first characteristic bit is known to vanish, all trace-zero endomorphism directions admit canonical isotropic removal, and the remaining bit is the Arf plane (11) with marked vector (12). Its Artin–Schreier line torsor records the exact scalar-extension failure. No parity theorem, native quadratic null-homotopy, or Lin–Pei divisibility theorem is claimed.
