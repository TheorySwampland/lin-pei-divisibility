# Charged fractional circle return

Author derivation, 2026-10-27, batch 44. The [entry](../ENTRY.md) and current next step were reread. A literal magnetic higher circle has an explicit return on every low grade of a twisted module. The complete family of circle indices uses only \(2n\) fixed fractional-mode paths and a finite family of actual neutral singular states. Its scalar coefficients are tame binomial series, with no nonunit factorial division.

This gives concrete lower-deck terms for the new magnetic associator and commutator witnesses. It does not turn their charged input labels into neutral tensor-circle labels. The singular-state return is retained as an actual state input, and the fractional mode paths require their own lattice bounds. Only the untwisted mode grid makes the entire return zero automatically.

## Actual circle and mode grid

Let \(A\) be the actual magnetic vertex algebra, \(g\) a finite-order automorphism, and \(M\) an actual \(g\)-twisted module with nonnegative conformal weights. Take homogeneous inputs \(u,v\) of weights \(d,e\), with opposite magnetic charges. Fix the mode convention by specifying the actual grids

\[
u_s:\ s\in\alpha+\mathbb Z,\qquad
v_s:\ s\in-\alpha+\mathbb Z,\qquad
0\leq\alpha<1.
\tag{1}
\]

Their products \(u_jv\) are neutral and have integer-indexed zero modes. No sign convention for an automorphism label is inferred independently of (1).

Fix an integer \(n\geq0\), and let

\[
E_n=\bigoplus_{0\leq\lambda\leq n}M_\lambda.
\tag{2}
\]

No integral or self-dual lattice on \(M\) is assumed. The same proof works for a nonnegative admissible grading with the usual mode-degree rule.

The actual full higher circle is

\[
C_{n,q}(u,v)
=\operatorname{Res}_z
\frac{(1+z)^{d+n}}{z^{2n+q+2}}Y(u,z)v,
\qquad q\geq0.
\tag{3}
\]

Every regular state term in (3) is retained.
The source identity used below is the coefficient form of the twisted Jacobi identity; the mode-grid and commutator conventions are those specified in [Dong–Li–Mason, *Twisted representations of vertex operator algebras*, §3](https://arxiv.org/html/q-alg/9509005#S3). All subsequent finite coefficients are derived here.

## Finite all-index return

Put

\[
R=d+e+2n,\qquad
L_r^\alpha(u,v)
=u_{d-n-1+r+\alpha}\,
v_{e+n-1-r-\alpha}
\quad(0\leq r\leq R),
\tag{4}
\]

and define the finite scalar coefficient

\[
\boxed{
\Omega_{n,q,r}^{d+e}(\alpha)
=\sum_{i=0}^{R-r}
\binom{2n-r}{i}
\binom{-\alpha}{q+1+r+i}.}
\tag{5}
\]

Generalized binomial coefficients with negative integer upper arguments are kept. The exact whole-circle action is

\[
\boxed{
o_g(C_{n,q}(u,v))\big|_{E_n}
=\sum_{r=0}^{R}
\Omega_{n,q,r}^{d+e}(\alpha)
L_r^\alpha(u,v)\big|_{E_n}.}
\tag{6}
\]

In particular, the number of mode paths in (6) is independent of the generalized-circle index \(q\).

For the proof, set

\[
p=d+n+\alpha,\qquad
s_k=k-2n-q-2,\qquad
K=R+q+1.
\tag{7}
\]

The finite state identity

\[
C_{n,q}(u,v)
=\sum_{k=0}^{K}\binom{-\alpha}{k}
\operatorname{Res}_z z^{s_k}(1+z)^pY(u,z)v
\tag{8}
\]

follows by multiplying \((1+z)^p\) by \((1+z)^{-\alpha}\). Terms with \(k>K\) vanish as states: their smallest possible input mode is at least \(d+e\), hence has negative output weight.

Twisted Borcherds gives the zero mode of the \(k\)-th residue as

\[
\begin{aligned}
\sum_{i\geq0}(-1)^i\binom{s_k}{i}
\Bigl(
&u_{p+s_k-i}v_{e+n+q-k-\alpha+i}\\
&-(-1)^{s_k}
v_{e-n-\alpha-2-i}u_{p+i}
\Bigr).
\end{aligned}
\tag{9}
\]

The rightmost \(u_{p+i}\) in the second ordering lowers conformal weight by \(n+\alpha+i+1>n\), so that entire ordering is zero on \(E_n\). In the first ordering, the rightmost \(v\)-mode lowers weight by
\(n+q+1-k-\alpha+i\).
It is therefore zero on \(E_n\) unless

\[
k\geq q+1,\qquad 0\leq i\leq k-q-1.
\tag{10}
\]

Set \(r=k-q-1-i\). Then \(0\leq r\leq R\), the two surviving mode indices are exactly (4), and

\[
(-1)^i\binom{s_k}{i}
=(-1)^i\binom{i+r-2n-1}{i}
=\binom{2n-r}{i}.
\tag{11}
\]

Substitution in (8) proves (5)–(6). The proof neither cycles a trace nor changes the original order of the surviving two modes.

## Endpoint path and literal singular state

For \(0\leq r\leq2n\), the first binomial coefficient in (5) truncates at \(i=2n-r\). Vandermonde's identity gives the simpler exact coefficient

\[
\boxed{
\Omega_{n,q,r}^{d+e}(\alpha)
=\binom{2n-r-\alpha}{2n+q+1}
\qquad(0\leq r\leq2n).}
\tag{12}
\]

When \(0<\alpha<1\) and \(r\geq2n\), the rightmost \(u\)-mode in the reversed product \(v\,u\) lowers weight by \(r+\alpha-n>n\). Thus this reversed ordering is zero on \(E_n\), and the actual mode commutator gives

\[
L_r^\alpha(u,v)\big|_{E_n}
=\sum_{j=0}^{d+e-1}
\binom{d-n-1+r+\alpha}{j}
o_g(u_jv)\big|_{E_n}.
\tag{13}
\]

Define the actual finite neutral state

\[
\begin{aligned}
\mathscr S_{n,q,\alpha}(u,v)
&=\sum_{j=0}^{d+e-1}s_{n,q,j}^{d,e}(\alpha)\,u_jv,\\
s_{n,q,j}^{d,e}(\alpha)
&=\sum_{r=2n}^{R}
\Omega_{n,q,r}^{d+e}(\alpha)
\binom{d-n-1+r+\alpha}{j}.
\end{aligned}
\tag{14}
\]

All nonzero singular products, including a possible vacuum term, remain in this state. Equations (6), (12), and (13) prove the finite relative return

\[
\boxed{
\begin{aligned}
o_g(C_{n,q}(u,v))\big|_{E_n}
={}&\sum_{r=0}^{2n-1}
\binom{2n-r-\alpha}{2n+q+1}
L_r^\alpha(u,v)\big|_{E_n}\\
&+o_g(\mathscr S_{n,q,\alpha}(u,v))\big|_{E_n}.
\end{aligned}}
\tag{15}
\]

There are exactly \(2n\) displayed endpoint labels, with an empty endpoint sum for \(n=0\). The state \(\mathscr S\) is not replaced by an unspecified operator or declared zero.

Every surviving endpoint path on \(M_\lambda\), \(0\leq\lambda\leq n\), has the explicit intermediate grade
\(\lambda+r+\alpha-n\), which is nonnegative and strictly less than \(2n\). Thus all endpoint paths use only the twisted-module grades below \(2n\), independently of \(q,d,e\). This retains the actual intermediate grade without inserting a projector inside the path.

At \(\alpha=0\), every coefficient in (5) vanishes because \(q+1+r+i>0\). Define \(\mathscr S_{n,q,0}=0\). Equation (15) then remains valid and is identically zero. This recovers the ordinary magnetic higher-circle action on the whole cutoff. For a nonzero mode phase, (15) explicitly records the terms which that ordinary action argument misses.

## Uniform coefficient series

All circle indices can be handled together. For an integer \(k\geq1\), put

\[
\mathscr B_{\alpha,k}(t)
=\frac{(1+t)^{-\alpha}
-\displaystyle\sum_{\ell=0}^{k-1}
\binom{-\alpha}{\ell}t^\ell}{t^k}
=\sum_{q\geq0}\binom{-\alpha}{q+k}t^q.
\tag{16}
\]

The division by \(t^k\) removes a known zero of order \(k\); it does not invert a scalar coefficient. Then

\[
\boxed{
\sum_{q\geq0}\Omega_{n,q,r}^{d+e}(\alpha)t^q
=\sum_{i=0}^{R-r}
\binom{2n-r}{i}\,
\mathscr B_{\alpha,1+r+i}(t).}
\tag{17}
\]

For the endpoint labels, (12) equivalently gives

\[
\sum_{q\geq0}
\binom{2n-r-\alpha}{2n+q+1}t^q
=
\frac{(1+t)^{2n-r-\alpha}
-\displaystyle\sum_{\ell=0}^{2n}
\binom{2n-r-\alpha}{\ell}t^\ell}
{t^{2n+1}}.
\tag{18}
\]

The entire family \(\sum_{q\geq0}t^q o_g(C_{n,q}(u,v))|_{E_n}\) therefore lies in the actual finite span

\[
\boxed{
\operatorname{span}\left\{
L_r^\alpha(u,v)|_{E_n}\ (0\leq r<2n),\
o_g(u_jv)|_{E_n}\ (0\leq j<d+e)
\right\}.}
\tag{19}
\]

This is a literal family identity on all grades in (2), with the coefficient-finite source (17). It is not a deduction from finite static relations or from a scalar trace recurrence.

If \(\alpha=a/m\) with \(m\) a unit at the prime in question, every generalized binomial coefficient above belongs to \(\mathbb Z[1/m]\). The series in (16)–(18) are integral at that prime and algebraic, since \((1+t)^{-\alpha}\) satisfies an equation with unit constant branch. No factorial denominator survives in these scalar coefficients.

## New circle source and lower deck

The [integer associator witness](charged-higher-associator-source.md) and [wrapped commutator witness](charged-higher-commutator-source.md) express the entire primitive defect
\(F_h-X_h-Y_h\) as explicit magnetic circles \(C_{h,q}(u,v)\).
Apply (15) to each of their actual homogeneous input pairs, with \(n=h\), keeping the original sums and coevaluation.

Neutral input pairs have \(\alpha=0\), so their return in (15) is zero on the full twisted cutoff. Opposite charged input pairs generally have a nonzero mode phase on lower electric deck sectors. Their exact return is the endpoint family and the literal singular state in (14), rather than an asserted physical tensor-circle relation.

The physical seed grades \(V_s\), \(0\leq s\leq n_{\mathrm{seed}}\), have conformal weights

\[
h-\frac{n_{\mathrm{seed}}-s}{m}\leq h.
\tag{20}
\]

They lie in the corresponding electric deck constituents of actual magnetic grading-twisted modules. Use the actual mode phase (1) for each charged label on each such constituent. Thus (15) applies to every retained lower seed grade, not only the selected \(V_{n_{\mathrm{seed}}}\). The latter has the untwisted magnetic mode grid; its zero return does not eliminate the other deck terms.

This gives a concrete source for the lower-grade correction required by [the physical-source boundary](permutation-tensor-normal-form.md#magnetic-relation-and-selected-higher-level). It remains distinct from the actual neutral tensor-circle decomposition in [the relative state witness](circle-relative-state-witness.md): the fractional endpoint paths in (15) and the charged field construction of \(u_jv\) have not been changed into physical tensor-circle input labels.

The [whole opposite four-top reduction](charged-four-top-opposite-reduction.md#four-top-state) additionally gives the literal state equality
\(\mathfrak S_h=F_h-X_h-Y_h^{\mathrm{opp}}\)
using only opposite charged products, neutral actions, and final neutral divided translations. This permits a three-sector estimate of the whole input state before the present return is applied. It does not identify the individual charge-two circle labels of an alternative witness with separately integral three-sector paths.

## Exact bottom of each physical deck

Use \(n_0=n_{\mathrm{seed}}\), \(h=n_0m\), and \(m>\max(2n_0,3)\). For a nonzero seed block \(V_s\), \(0\leq s<n_0\), put

\[
t=n_0-s,\qquad b=-t\pmod m,\qquad
\lambda_s=h-\frac tm.
\tag{21}
\]

This is the bottom of the actual sector \(U_{1,b}\), not the bottom of the entire magnetic twisted module. The interval \([\lambda_0,h]\) has width \(n_0/m<1/2\).

The normalized [actual cyclic character](charged-dihedral-character.md#normalization) gives the bottom of every nonzero charge sector. For \(a\ne0\), define

\[
\begin{aligned}
r_a&=\langle n_0-at\rangle_m\in\{0,\ldots,m-1\},\\
\rho_a&=\min\{j\geq0:V_j\ne0,\ j\equiv n_0-at\pmod m\},\\
\mu_{a,b}&=h+\frac{\rho_a-n_0}{m}.
\end{aligned}
\tag{22}
\]

These are actual bottom weights. Here \(\rho_a=r_a\), except that \(\rho_a=m+1\) when \(r_a=1\) and \(V_1=0\). Indeed \(V_0\ne0\), and \(L_{-j}\mathbf1\ne0\) for every \(j\geq2\): its Virasoro pairing with itself is a nonzero multiple of \(c(V)=24n_0\). Only grade one can be absent.

The exceptional electric sector has the exact bottom

\[
\mu_{0,b}=\kappa,\qquad
\kappa=
\begin{cases}
1,&V_1\ne0,\\
2,&V_1=0.
\end{cases}
\qquad(b\ne0).
\tag{23}
\]

At that weight, a single occupied tensor slot of a nonzero vector in \(V_\kappa\) gives a regular \(m\)-cycle orbit, containing every electric character. There is no positive seed weight below \(\kappa\). Thus the electric sector in (23) cannot be assigned the near-\(h\) bottom of a nonzero charge sector.

Let the first circle input \(u\) have magnetic charge \(c\), so \(v\) has charge \(-c\). The mode phase on this deck is

\[
\alpha_c=\left\{\frac{ct}{m}\right\}.
\tag{24}
\]

This sign follows from the actual degree: \(u\) maps \(U_{a,b}\) to \(U_{a+c,b}\), whose conformal fractional part changes by \(cb/m\); hence its mode index is \(-cb/m=ct/m\) modulo \(\mathbb Z\).

For any nonzero phase, set

\[
A_{s,c}=
\left\lceil h+\mu_{1-c,b}-\lambda_s-\alpha_c\right\rceil,
\qquad
B_{s,c}=
\left\lfloor h+\lambda_s-\mu_{1+c,b}-\alpha_c\right\rfloor.
\tag{25}
\]

The rightmost \(v\)-mode in the original \(L_r^{\alpha_c}\) lands at weight
\(\lambda_s+r+\alpha_c-h\) in \(U_{1-c,b}\). It therefore vanishes for \(r<A_{s,c}\). The rightmost \(u\)-mode in the reversed product lands at weight
\(\lambda_s+h-r-\alpha_c\) in \(U_{1+c,b}\); it vanishes for \(r>B_{s,c}\). These are actual zero maps by the corresponding sector bottoms. No projection has been inserted into either mode path.

Consequently define the actual neutral state

\[
\mathscr S^{s,c}_{h,q}(u,v)
=
\sum_{j=0}^{d+e-1}
\left[
\sum_{r=\max(0,B_{s,c}+1)}^{d+e+2h}
\Omega_{h,q,r}^{d+e}(\alpha_c)
\binom{d-h-1+r+\alpha_c}{j}
\right]u_jv.
\tag{26}
\]

For the charges below, \(A_{s,c}\geq0\) and \(B_{s,c}<2h\). The full deck-specialized circle identity is

\[
\boxed{
\begin{aligned}
o(C_{h,q}(u,v))\big|_{V_s}
={}&
\sum_{r=A_{s,c}}^{B_{s,c}}
\binom{2h-r-\alpha_c}{2h+q+1}
L_r^{\alpha_c}(u,v)\big|_{V_s}\\
&+o(\mathscr S^{s,c}_{h,q}(u,v))\big|_{V_s}.
\end{aligned}}
\tag{27}
\]

An inverted range is empty. If \(A_{s,c}>B_{s,c}+1\), the additional singular commutators in the gap act by zero; their actual states are still retained in (26). Equation (27) is obtained from (6) using the actual bottom tests and the mode commutator, with every original coefficient unchanged.

Here is the complete support for the nonneutral charges in the new quartic circle witnesses. Put

\[
\varepsilon_2=\frac{\rho_2-n_0+2t}{m},
\qquad
\varepsilon_3=\frac{\rho_3-n_0+3t}{m}.
\tag{28}
\]

Then \(\varepsilon_2\in\{0,1\}\) and \(\varepsilon_3\in\{0,1,2\}\). The latter equals two precisely when \(m=2n_0+1\), \(t=n_0\), and \(V_1=0\). The table retains the original path label \(r\).

| First charge \(c\) | Actual phase \(\alpha_c\) | Surviving range \(A_{s,c}\leq r\leq B_{s,c}\) | Intermediate grade of the original path |
| --- | --- | --- | --- |
| \(+1\) | \(t/m\) | \(\kappa\leq r\leq h-\varepsilon_2\) | \(r\), in \(U_{0,b}\) |
| \(-1\) | \(1-t/m\) | \(h+\varepsilon_2-1\leq r\leq2h-\kappa-1\) | \(r+1-2t/m\), in \(U_{2,b}\) |
| \(+2\) | \(2t/m\) | \(h\leq r\leq h-\varepsilon_3\) | \(r+t/m\), in \(U_{-1,b}\) |
| \(-2\) | \(1-2t/m\) | \(h+\varepsilon_3-1\leq r\leq h-1\) | \(r+1-3t/m\), in \(U_{3,b}\) |

To check the table, \(\mu_{2,b}=h-2t/m+\varepsilon_2\), \(\mu_{3,b}=h-3t/m+\varepsilon_3\), and \(\mu_{-1,b}=h+t/m\); the last formula uses \(n_0+t<m\) and \(n_0+t\geq2\). Substitution in (25) gives the four integer ranges.

Thus a charge-two label retains at most one fractional path. It retains that one path exactly when \(\varepsilon_3=0\), equivalently when \(n_0-3t\geq0\) and \(V_{n_0-3t}\ne0\). Its two possible original coefficients and paths are

\[
\boxed{
\begin{array}{ll}
c=+2:&
\displaystyle
\binom{h-2t/m}{2h+q+1}\,
u_{d-1+2t/m}v_{e-1-2t/m},
\\[2mm]
c=-2:&
\displaystyle
\binom{h+2t/m}{2h+q+1}\,
u_{d-1-2t/m}v_{e-1+2t/m}.
\end{array}}
\tag{29}
\]

They pass respectively through the actual bottoms corresponding to \(V_{n_0+t}\) and \(V_{n_0-3t}\). If \(\varepsilon_3>0\), the entire charge-two circle action on \(V_s\) is the singular state (26); it is not thereby zero.

The charge-one ranges each contain \(h-\kappa-\varepsilon_2+1\) possible paths. Their neutral electric sector (23) prevents a general reduction to one or two paths. This distinction persists even though the original seed window has width less than one.

At \(s=n_0\), the deck is \(b=0\), every phase is zero, and the complete return is zero as already proved. Empty seed blocks are omitted, and no bottom for a missing block is invented.

For the full primitive source, use its actual integer labelled witness
\(\mathfrak S_h=F_h-X_h-Y_h=\sum_\beta a_\beta C_{h,q_\beta}(u_\beta,v_\beta)\)
from the two companion notes, retaining the complete original coevaluation. Summing (27), with neutral labels contributing zero, gives the exact lower-deck source

\[
\boxed{
o(\mathfrak S_h)|_{V_s}
=
\sum_{\beta:\,c_\beta\ne0}
a_\beta
\sum_{r=A_{s,c_\beta}}^{B_{s,c_\beta}}
\binom{2h-r-\alpha_{c_\beta}}{2h+q_\beta+1}
L_r^{\alpha_{c_\beta}}(u_\beta,v_\beta)|_{V_s}
+
o\left(\sum_{\beta:\,c_\beta\ne0}
a_\beta\mathscr S^{s,c_\beta}_{h,q_\beta}(u_\beta,v_\beta)\right)|_{V_s}.
}
\tag{30}
\]

All nonprimary homogeneous components, regular terms of the original circles, and both original dual insertions remain in this identity. Formula (30) is a complete source relation on every retained lower seed deck. It has not been replaced by the selected top equality. Its summed singular state is a literal input to [the canonical neutral reconstruction](charged-neutral-source-reconstruction.md); applying that state map retains the output and internal neutral pairing costs specified there.

## Conductor and marked placement

The scalar coefficients in (15) and (17) cost only units at two and three for the allowed \(m\). If an actual source pair has supplied integral state-product maps and an original clearing scalar \(c_{\mathrm{src}}\), the literal singular state
\(c_{\mathrm{src}}\mathscr S_{n,q,\alpha}(u,v)\)
has that same cost. No new coevaluation or Gram inverse is introduced.

The endpoint paths need actual bounds for their fractional modes on the corresponding twisted-module lattices. Such bounds do not follow from neutral composed trace matrices, from a three-sector magnetic state order alone, or merely from the existence of the twisted module. Equation (4) retains their intermediate grades; no critical seed projector is inserted inside a path.

For the contracted quartic source, every displayed construction is linear in its complete original coevaluation sum. Its two original dual insertions remain. The whole opposite-reordered three-sector state can be used before estimating the return. The existence of an alternative magnetic circle expansion with individual charge-two labels is not a reason to impose an extra charge-two lattice on the complete state; conversely, integrality of the complete state is not a proof of separate bounds for every circle-labelled path in (15). Those grouped and termwise statements must be distinguished.

A degree-preserving external mark can be left in its literal position when applying the operator identities (15), (27), and (30). No cyclic movement or adjoint replacement occurs in the proof. An intermediate mark between charged modes is not an external mark: transporting it still requires the adjoint and raised-source corrections in [marked Borcherds return](charged-marked-borcherds-return.md#marked-higher-same-charge-iterate).

The new source identity is (15), uniformly in the full circle parameter through (17), with the actual deck restriction and complete primitive source in (27)–(30). A complete cancellation of its lower-deck endpoint and singular-state sums, or their actual return to physical tensor circles at the original conductor, remains to be proved. The two endpoint extractions, regular coefficients, and the selected secondary scalar have not been removed.

Author check: 41 exact rational comparisons verify the new Borcherds reindexing and endpoint Vandermonde coefficient. An independent local expansion for the weight-one, \(n=q=0\), \(\alpha=1/5\) normalization gives \(2/125\) in both formulas.
