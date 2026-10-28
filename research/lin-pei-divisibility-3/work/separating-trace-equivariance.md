# Trace equivariance on the separating mixed jet

The actual finite cyclic trace carrier gives a finite extension problem for every cyclic trace or pseudotrace package. If its semilinear transport is induced by inner mode conjugation, the relative group-cochain obstruction is the derivative of the original boundary trace. Corrections divisible by the normal parameter cannot change it. This is a source-level limitation on trace constructions, not an assumption that a genus-two evaluator already exists.

The original boundary comparison identifies its selected evaluation with the actual current columns \(\mathcal O_{\mathrm{vac}}\) and \(\mathcal O_{\mathrm{div}}\). Their difference is an explicit original evaluator-kernel column. Changing between them therefore preserves the mixed obstruction and the original physical cap.

This twelfth-batch note is an author derivation awaiting independent review. It continues [the cofinite relative cyclic source](cofinite-relative-cyclic-trace.md), uses the actual boundary from [global-selected-cap-comparison.md](global-selected-cap-comparison.md#the-mixed-third-jet-obstruction-at-three), and retains the source correction in [selected-supersingular-jet.md](selected-supersingular-jet.md#the-geometric-mixed-jet-and-an-actual-kernel-correction). It does not identify a Tate \(q\)-jet with a supersingular family, assert a global smoothing evaluator, or replace the original cap by a quotient or perfect-layer cap.

## The actual boundary input

Work in characteristic three and put

\[
B=k[\alpha]/(\alpha^3),\qquad
A_{\mathrm{geom}}=B[z]/(z^3),\qquad I=(z),
\]

\[
g(\alpha)=\alpha+z^2,\qquad g(z)=z.
\tag{1}
\]

This is the specified action of the order-three geometric isomorphism in the invariant Hodge frame. Set \(a=a_n\). The original global primal elliptic evaluator supplies the boundary

\[
F_0(\alpha)=a^2+na^2\alpha^2\in B.
\tag{2}
\]

The coefficient \(a\equiv D\pmod3\) and the one-copy normalization are fixed by the original VOA. The source statement behind its second derivative is

\[
\mathcal O_{\mathrm{vac}}=[\mathbf1\otimes A_{\mathrm{Vir}}],
\qquad A_{\mathrm{Vir}}=L_{-2}^2\mathbf1,
\qquad
\sigma(\mathcal O_{\mathrm{vac}})=2na^2.
\tag{3}
\]

Here \(\sigma\) is the supplied original tensor evaluator on the actual cofinite own-current boundary source. The physical form and both original trace operations remain those of the characteristic-zero VOA.

The trace source from the preceding note can be used at finitely many coefficient orders and therefore has a finite-dimensional degree-zero cyclic carrier over \(k\). Denote it by \(\mathcal T\). It retains the universal diagonal higher-Zhu channels and the complete image of every return boundary. A finite presentation is

\[
k^r\xrightarrow{\,b\,}C_0\longrightarrow\mathcal T\longrightarrow0,
\tag{4}
\]

where the columns of \(b\) are actual mode-composition boundaries.

No map from a Tate parameter to \(\alpha\) is used. To use (4) in a separating construction, one must supply a comparison with the actual global elliptic/current boundary and its original cap columns. The calculations below give necessary, finite source equations for such a trace package. They do not supply that geometric comparison. In particular, (2) is an independent actual boundary input, not a scalar obtained by substituting \(\alpha\) into a Tate series.

## The finite cyclic functional space retains all returns

Put

\[
\mathcal F
=\operatorname{Hom}_k(\mathcal T,k)
=\{\ell\in\operatorname{Hom}_k(C_0,k):\ell b=0\}.
\tag{5}
\]

An element of \(\mathcal F\) is a cyclic functional on the actual universal mode diagram. The finite equations \(\ell b=0\) encode its entire return-boundary image. Thus allowing every functional in (5) already includes arbitrary cyclic pseudotraces; it is not a restriction to the original matrix trace or to a semisimple quotient.

An \(A_{\mathrm{geom}}\)-linear cyclic functional on the scalar extension has a unique expansion

\[
\ell=\ell_0(\alpha)+z\ell_1(\alpha)+z^2\ell_2(\alpha),
\qquad
\ell_i\in\mathcal F\otimes_k B.
\tag{6}
\]

Every coefficient still satisfies all of the actual return equations (5). A deformation preserving the given boundary changes only the last two terms.

If a proposed trace/current comparison identifies a distinguished invariant source cycle \(v\) with the original vacuum/cap mark, its boundary must satisfy

\[
\ell_0(\alpha)(v)=F_0(\alpha).
\tag{7}
\]

This is a compatibility requirement on that proposed comparison. One cannot impose (7) by replacing the physical cap with an unrelated trace normalization.

## Inner semilinear transport is invisible on the cyclic source

Suppose an actual mode algebra or additive mode category has a semilinear transport of the form

\[
G(a)=U\,g(a)\,U^{-1},
\tag{8}
\]

where \(U\) is an invertible source morphism and \(g\) acts on coefficients as in (1). In the universal trace space,

\[
[U aU^{-1}]=[a],
\]

because their difference is an actual commutator. Therefore (8) induces only the coefficient action \(g\) on \(\mathcal T\otimes A_{\mathrm{geom}}\). This conclusion preserves every module channel of \(\mathcal T\); it does not pass to the vacuum matrix image.

For an ordinary trace on an original finite free module, the same fact follows directly from

\[
\operatorname{Tr}(U\,g(X)\,U^{-1})
=g(\operatorname{Tr}X).
\tag{9}
\]

For a pseudotrace, innerness must hold in the source category on which that cyclic functional is defined, or in an actual enlargement to which it extends. An automorphism that is inner only in one physical matrix image is not thereby inner on the full universal trace source.

Equation (8) consequently cannot alter the source extension problem for (6). Changing bases and transporting the original cap and both dual legs together preserves the original boundary and its selected evaluated class. Altering one leg or changing the trace normalization is a different operation.

## The relative group-cochain obstruction is finite and exact

For coefficient transport (1),

\[
(g-1)h=z^2\partial_\alpha h_0
\quad\text{if}\quad
h=h_0(\alpha)+z h_1(\alpha)+z^2h_2(\alpha).
\tag{10}
\]

In particular \(g\) is the identity on \(I\), \((g-1)^2=0\), and the norm
\(1+g+g^2\) is zero. The same identities hold on
\(\mathcal F\otimes A_{\mathrm{geom}}\).

The cyclic-group resolution with alternating difference and norm maps is recalled in [Brown, *Lectures on the Cohomology of Groups*, Example 1.3, equation (1.9)](https://pi.math.cornell.edu/~kbrown/papers/cohomology_hangzhou.pdf). In the present finite coefficient module the calculation is explicit. Thus the exact sequence

\[
0\longrightarrow\mathcal F\otimes I
\longrightarrow\mathcal F\otimes A_{\mathrm{geom}}
\longrightarrow\mathcal F\otimes B
\longrightarrow0
\tag{11}
\]

has the explicit cyclic-group cochain complex with alternating differentials \(g-1\) and \(1+g+g^2\). Every term is finite-dimensional over \(k\). The group acts trivially on the first and last modules in (11), so its connecting map is

\[
\boxed{
\partial_{\mathrm{eq}}(\ell_0)
=
z^2\partial_\alpha\ell_0
\in H^1(C_3,\mathcal F\otimes I)
=\mathcal F\otimes I.
}
\tag{12}
\]

This formula is an obstruction on the full cyclic functional space, before evaluating the selected mark. It follows by applying \(g-1\) to any lift of \(\ell_0\). Any two lifts differ by an element of \(\mathcal F\otimes I\), on which \(g-1=0\); hence the class cannot change.

Combining (7) and (12), the actual marked evaluation is

\[
\boxed{
\partial_{\mathrm{eq}}(\ell_0)(v)
=2na^2\alpha z^2.
}
\tag{13}
\]

Consequently none of the normal pseudotrace corrections \(z\ell_1+z^2\ell_2\), even with arbitrary cyclic coefficients satisfying every return equation, can remove the selected class in an inner-transport trace package.

This is a necessary condition only. Vanishing of (12), or of its one marked evaluation, does not by itself construct a global genus-two current evaluator or the required physical sewing comparison.

## The exact equation for a non-inner source correction

A genuinely different transport must be supplied on the actual source, rather than chosen only to cancel a scalar. Suppose a proposed comparison gives a semilinear operator on the fixed finite cyclic carrier of the form

\[
G=(T_0+zT_1+z^2T_2)\circ g,
\tag{14}
\]

where the \(T_i\) are \(B\)-linear maps on \(\mathcal T\otimes B\). They must arise from actual mode/current transport and preserve its complete relation space. The group law and any chain homotopies are additional compatibility requirements; they are not inferred from the notation (14).

For a functional (6), the equation

\[
\ell(Gs)=g(\ell(s))
\]

has the following exact finite coefficient system:

\[
\boxed{
\begin{aligned}
\ell_0(T_0-I)&=0,\\
\ell_1(T_0-I)&=-\ell_0T_1,\\
\ell_2(T_0-I)&=
\partial_\alpha\ell_0-\ell_0T_2-\ell_1T_1.
\end{aligned}
}
\tag{15}
\]

Thus, after solving the first-order equation, the remaining obstruction lies in

\[
\operatorname{coker}\bigl(
(T_0-I)^*:
\mathcal F\otimes B\longrightarrow\mathcal F\otimes B
\bigr),
\]

and is represented by

\[
\partial_\alpha\ell_0-\ell_0T_2-\ell_1T_1.
\tag{16}
\]

For inner transport, the induced \(T_0\) is the identity and \(T_1=T_2=0\) on the cyclic quotient, reducing (15) to (12). Non-inner terms may change the obstruction on other source classes, but their values cannot be invented independently of the OPE and the actual current comparison.

In particular, if the original vacuum/cap cycle is fixed by the geometric transport, then

\[
T_0v=v,\qquad T_1v=T_2v=0.
\]

Evaluating the last equation of (15) on \(v\) still requires
\(\partial_\alpha F_0=0\). A non-inner operation cannot evade the marked obstruction while fixing that cycle and preserving its original boundary. It would have to furnish an actual source relation proving the required evaluated vanishing.

There is a parallel finite test when the return rows themselves deform. If an actual finite presentation supplies

\[
b(z)=b_0+zb_1+z^2b_2,
\]

then preserving every cyclic return is exactly

\[
\boxed{
\ell_0b_0=0,\qquad
\ell_1b_0+\ell_0b_1=0,\qquad
\ell_2b_0+\ell_1b_1+\ell_0b_2=0.
}
\tag{17}
\]

The columns of \(b_1,b_2\) must be the actual deformed mode/current compositions, including both return directions and the cap coefficients. Equation (17) does not assert that these columns have been constructed, or that an arbitrary geometric family admits a flat identification with the constant carrier (4). It states the finite source data a non-inner trace deformation must provide.

## The original divided contact changes no evaluated class

The source comparison of the two boundary columns is explicit. Assume \(3\nmid n\). The original divided contact is

\[
\mathcal O_{\mathrm{div}}
=\frac1n[\Phi\otimes\delta_t\omega],
\qquad
\sigma(\mathcal O_{\mathrm{div}})=2na^2,
\tag{18}
\]

where \(\Phi\) is the integral divided-commutator column and all its descendant and endpoint terms are retained.

If \(a=0\), the selected ternary coefficient is already zero. On the branch \(a\ne0\), the actual global evaluator-kernel section \(K\) from the supplied supersingular calculation gives

\[
\boxed{
\mathcal O_{\mathrm{div}}-\mathcal O_{\mathrm{vac}}
=
\frac1{na}
[(\delta_tK|_0)\otimes A_{\mathrm{Vir}}],
\qquad
\sigma(\delta_tK|_0)=0.
}
\tag{19}
\]

The last equality comes from differentiating that specified global kernel section with the actual Ward operator, not from treating an arbitrary pointwise kernel as connection-stable.

Consequently the connecting class (13) has either original-current representative

\[
\alpha z^2\mathcal O_{\mathrm{vac}}
\quad\text{or}\quad
\alpha z^2\mathcal O_{\mathrm{div}}
\]

under the original evaluation. Their difference is the explicit kernel column (19). No step declares that column, or either contact itself, to be a Ward boundary.

The physical cap remains

\[
\mathcal T_2=B(\tau,\tau)=\frac{nD^2}{12}.
\]

With the fixed normalization of the supplied comparison, the evaluated coefficient in (13) is

\[
2\,\iota_3(\mathcal T_2\bmod R)\,\alpha z^2.
\tag{20}
\]

Thus cyclic repackaging, replacing the vacuum contact by its divided representative, and transporting the original mixed cap through the accepted cut identity all retain the same evaluated class.

## A homotopy cannot alter the selected vacuum evaluation

Let \(\mathscr C\) be an actual current/cap chain source, with its original vacuum cycle \(v\), and suppose two scalar chain maps differ by a genuine chain homotopy. Since the scalar target has zero differential,

\[
(\sigma'-\sigma)(v)=h(dv)=0.
\tag{21}
\]

Similarly an equivariance homotopy between \(\sigma G\) and \(g\sigma\) vanishes on a fixed vacuum cycle. It cannot supply a nonzero correction to (13). This assertion does not require projectivity or a perfect cap on \(\mathscr C\).

The same restriction applies to passing through an actual evaluator-kernel quotient. It may simplify the source, but any class it removes has zero original evaluation. Equation (19) is an example: it identifies two representatives without changing their common nonzero value unless a further source relation is supplied.

The finite cyclic source also does not authorize deletion of all lower-grade return objects. The preceding [relative trace theorem](cofinite-relative-cyclic-trace.md#the-relative-quotient-and-its-exact-trace-obstruction) identifies the exact return-trace ideals that would have to vanish, and an accepted actual Virasoro return excludes that stronger universal descent premise.

## The remaining trace construction

The concrete source operation established here is the finite relative equivariance complex (11)–(12), together with the complete cyclic equations (5) and the non-inner correction equations (15), (17). It distinguishes three operations:

* Inner conjugation and a simultaneous change of frames preserve every original cyclic trace and the physical cap.
* Normal cyclic pseudotrace corrections preserve the boundary and cannot change its connecting class.
* A new non-inner current/OPE comparison must supply actual transport and return columns satisfying (15), (17); it cannot be replaced by an arbitrary scalar correction.

The actual global elliptic boundary and the original cap comparison fix the selected evaluation of that complex to (13), with the two concrete current representatives related by (19). No source map forcing its vanishing, and no scalar smoothing evaluator for the genus-two family, has been constructed here.
