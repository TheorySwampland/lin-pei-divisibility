# Ramified model source bound

Research date: 2026-10-27, continuing from clean commit `de5b177`. The [entry](../ENTRY.md) and current next step were reread. Finite ramification and actual model replacement have different effects on the original integral source. Scalar extension preserves full \(C_2\)-cofiniteness, multiplies every pairing depth by the ramification index, and faithfully preserves every old torsion class. Reoptimization can improve the model by changing its dual-state domain, as in the companion rational-charge construction, but that improvement is not an annihilation of a fixed old source.

There is also an actual obstruction that survives both finite ramification and permission to replace all nonconformal seeds. In the accepted holomorphic target with one-dimensional weight two, every normalized model retains the same conformal lattice and the same nonintegral dual vacuum return. Thus potential self-duality is false in general even under these enlarged choices. This does not obstruct potential full \(C_2\)-cofiniteness, or decide the universal Lin–Pei proposition.

## Finite scalar extension

Let \(R\) be a characteristic-zero DVR with uniformizer \(\pi\), fraction field \(F\), and let \(R'\) be a finite extension DVR with fraction field \(F'\) and uniformizer \(\varpi\). Write

\[
\pi=u\varpi^e,
\qquad u\in(R')^\times,
\qquad e\ge1.
\tag{1}
\]

The inclusion is faithfully flat. Let \(A\subseteq V_F\) be an actual graded coordinate vertex order with finite free grades, normalized vacuum, and the original conformal vector. Its scalar extension is

\[
A'=R'\otimes_R A\subseteq V_{F'}.
\tag{2}
\]

All modes and coordinate distributions in (2) are the original operations after scalar extension. No state is completed across conformal grades.

The full negative-product relation space commutes with this extension:

\[
\mathcal C_2(A')=R'\otimes_R\mathcal C_2(A),
\qquad
A'/\mathcal C_2(A')
\cong R'\otimes_R\bigl(A/\mathcal C_2(A)\bigr).
\tag{3}
\]

Indeed, every defining relation is an actual bilinear mode product, and tensoring preserves its image because \(R'\) is flat. Conversely, expanding two scalar-extended inputs gives an \(R'\)-linear combination of the old relations. This applies to the entire span of modes \((-j)\), \(j\ge2\), not just a finite selection of relations.

Finite generation descends under faithfully flat extension, so

\[
\boxed{
A'/\mathcal C_2(A')\text{ is finite over }R'
\iff A/\mathcal C_2(A)\text{ is finite over }R.
}
\tag{4}
\]

In particular, scalar extension alone cannot repair the infinite quotient in the wild rational example. Reduction modulo \(\varpi\) still contains the base change of its divided-power quotient.

## Index and conductor normalization

Duality commutes with scalar extension in every finite free grade:

\[
(A')^\#=R'\otimes_R A^\#.
\tag{5}
\]

If the grade-\(h\) Gram Smith exponents of \(A\) are \(s_{h,1},\ldots,s_{h,r_h}\), then those of \(A'\) are

\[
e s_{h,1},\ldots,e s_{h,r_h}.
\tag{6}
\]

Therefore, for the largest exponent \(\delta_h\) and its extended all-grade supremum \(\delta\),

\[
\boxed{
\delta_h(A')=e\delta_h(A),
\qquad
\delta(A')=e\delta(A),
}
\tag{7}
\]

including the value infinity. For a fixed common full hull \(H\subseteq A\), length similarly gives

\[
\operatorname{length}_{R'}(A'_h/H'_h)
=e\operatorname{length}_R(A_h/H_h).
\tag{8}
\]

The ramification-normalized quantities \(\delta/e\) and \(i_h/e\) therefore distinguish actual improvement from a change of valuation units. These identities are for scalar extension of the **same** order; a newly chosen overorder can have different values.

The original full unprojected dual-pairing ideal also commutes with extension:

\[
\mathfrak i(A)
=\operatorname{span}_R\{\langle v,w\rangle:v,w\in A^\#\},
\qquad
\boxed{\mathfrak i(A')=R'\mathfrak i(A).}
\tag{9}
\]

If \(\mathfrak i(A)=\pi^{-d}R\), then \(\mathfrak i(A')=\varpi^{-ed}R'\); if the original ideal is \(F\), its scalar extension is \(F'\). Thus extension does not improve the original return in normalized valuation. The [dual-product collapse](dual-product-return-collapse.md) identifies this with the original full-state return channel in its stated setting.

## A fixed old source remains nonzero

Let \(M\) be any \(R\)-module and let \(\xi\in M\) have exact annihilator \(\pi^dR\), with \(d\ge1\). The injection of its cyclic submodule remains injective after flat extension:

\[
R/\pi^dR\cong R\xi\hookrightarrow M
\quad\Longrightarrow\quad
R'/\pi^dR'\cong R'\xi'\hookrightarrow R'\otimes_R M.
\tag{10}
\]

Consequently

\[
\boxed{\operatorname{Ann}_{R'}(\xi')=\varpi^{ed}R'.}
\tag{11}
\]

In particular, no finite ramified extension kills a nonzero old torsion source. The same statement applies to a class in a specified presentation quotient or homology module when that entire presentation or complex is scalar-extended. Flatness preserves its kernels, images, and homology. For a fixed original rational scalar \(s\in F\), the elementary version is

\[
v_\varpi(s)=e\,v_\pi(s),
\qquad R'\cap F=R.
\tag{12}
\]

A negative old valuation remains negative.

Suppose instead that reoptimization chooses an actual overorder \(C\supseteq A'\). Its dual domain shrinks:

\[
C^\#\subseteq(A')^\#,
\qquad
\mathfrak i(C)\subseteq\mathfrak i(A').
\tag{13}
\]

This can be a strict improvement. It does not imply that every old dual state belongs to \(C^\#\), or that an old source class has become zero. A claimed repair of a fixed source must give the actual comparison map and retain the original states and normalization; (13) by itself supplies no such map. If the proof instead chooses a new model at the outset, its source construction must be made for that model with the same required rational normalization.

## A conformal obstruction under every finite extension

Use an accepted actual strongly rational holomorphic target with

\[
c=24n,
\qquad V_2=F\omega.
\tag{14}
\]

The inherited [one-dimensional weight-two construction](../../lin-pei-divisibility/work/one-dimensional-weight-two-voa.md#result) supplies such a target with \(n=2^{10414}\). Only its established existence is used. No new divisibility calculation or family verification is involved.

Let \(R'\) be any finite extension DVR above the chosen base prime, and let \(C\) be **any** normalized graded mode-closed model of \(V_{F'}\), with finite free grades and the original vacuum and \(\omega\). Its other seeds may be shrunk, removed, replaced, or chosen independently. The [conformal-line saturation](integral-zhu-defect.md#the-conformal-line-is-saturated) gives

\[
\boxed{C_2=R'\omega.}
\tag{15}
\]

Here the subscript denotes conformal grade two, not the relation space \(\mathcal C_2\). The saturation is independent of the starting hull: if \(t\omega\in C\), its zero mode is \(tL_0\). Nonzero grades two and three force \(2t,3t\in R'\), hence \(t\in R'\). Grade three is nonzero because the original characteristic-zero state \(L_{-3}\mathbf1\) has nonzero vacuum return under \(L_3\).

The fixed Gram value is

\[
\langle\omega,\omega\rangle=12n.
\tag{16}
\]

Writing \(d=v_\pi(12n)>0\), equations (15)–(16) imply, for every such model and extension,

\[
\boxed{\delta_2(C)=ed,
\qquad \frac{\delta(C)}e\ge d.}
\tag{17}
\]

Thus there is no potentially self-dual model of this target at the primes dividing \(12n\), even when all finite ramification and all nonconformal seed replacements are permitted. For the displayed accepted target, \(d=v_\pi(3)\) above three and \(d=10416\,v_\pi(2)\) above two. With the absolute normalization \(v_p(p)=1\), the corresponding fixed lower bounds are \(1\) and \(10416\). These are valuations of its fixed conformal norm, not a bound derived from a varying model; no unramified field of definition is assumed.

The same obstruction is an original actual state return. In every such dual model, the same rational vector

\[
\eta=\frac{\omega}{12n}
\quad\text{belongs to }(C^\#)_2,
\tag{18}
\]

and its literal mode product is

\[
\boxed{\eta_3\eta=\frac1{12n}\mathbf1.}
\tag{19}
\]

There is no rational projection or change of source state in (19). Consequently

\[
\frac1{12n}R'\subseteq\mathfrak i(C)
\tag{20}
\]

for every model under consideration. Neither ramification nor replacing nonconformal seeds removes this full dual-state vacuum pole.

## A finite repair bounds old relation torsion

There is a weaker positive conclusion for the old full relation quotient when the new cofinite order has bounded relative conductor. Suppose an actual overorder \(C\supseteq A'\) has finite \(C/\mathcal C_2(C)\), and suppose

\[
\varpi^s C\subseteq A'
\quad\text{for some fixed }s\ge0.
\tag{21}
\]

Finite generation of the graded quotient gives a weight bound \(b\) such that \(C_h=\mathcal C_2(C)_h\) for \(h>b\). Every such full negative-product witness is a finite sum of actual terms \(u_{-j}v\), \(j\ge2\). Scaling both inputs by \(\varpi^s\) gives

\[
\varpi^{2s}(u_{-j}v)
=(\varpi^su)_{-j}(\varpi^sv)
\in\mathcal C_2(A').
\tag{22}
\]

It follows that \(\varpi^{2s}\) kills \((A'/\mathcal C_2(A'))_h\) for \(h>b\). Set \(t=\lceil2s/e\rceil\). Since \(\pi^t\in\varpi^{2s}R'\), (3) and faithful flatness imply

\[
\boxed{
\pi^t\bigl(A/\mathcal C_2(A)\bigr)_h=0\quad(h>b),
\qquad
\pi^t\bigl(A/\mathcal C_2(A)\bigr)
\text{ is finite over }R.
}
\tag{23}
\]

This retains actual negative-product witnesses and their two-input scaling cost. It is a bounded torsion conclusion for the old quotient, not a unit relation or a finite-generation assertion for that quotient itself.

For the rational pinned order of denominator \(q>1\), the companion [ramified rational selector](ramified-rational-charge-selector.md) constructs a self-dual cofinite repair after \(e=q\), with exact relative conductor \(s=q-1\). Thus (23) gives a uniform tail annihilator \(p^2\), or \(p\) when \(q=2\), for the old full \(C_2\)-quotient. The weight bound \(b\) still depends on the chosen repair; no bound independent of \(q\) is asserted. The wild old quotient is nevertheless infinite. This explicit example separates a uniform nonunit relation bound from the unit-normalized relation needed by a stronger source certificate.

## Consequence for a stabilized model rule

The rational pinned examples can improve after a **finite** ramification and an actual change of order; this is compatible with (3)–(12), because their old order and old source have not merely been scalar-extended. A selector comparing different extensions should use the normalized quantities in (7)–(8), and a source comparison must distinguish (11) from the domain change in (13).

The conformal example proves a different boundary: even the infimum over all finite extensions and all permissible starting hulls need not have conductor zero. The persistent lower bound (17) is already present in one actual grade, with the fixed source (19). It does not show that a finite positive optimum or a cofinite model fails to exist. A positive replacement mechanism aimed at full \(C_2\)-cofiniteness must therefore tolerate a nonzero conformal pairing depth and control the selected source beyond potential self-duality alone.
