# Integral torsor descent and the marked ternary evaluation

The good equianharmonic node cover admits an explicit integral normal basis and a contracting homotopy for constant-\(C_3\) semilinear descent, even at the residue prime three. This supplies the correct positive descent mechanism in place of a diagonalizable character-lattice argument. The actual marked stress functional is nevertheless \((8nP_V(0)/3)\operatorname{Tr}\); its extension to the original sheet lattice remains a separate arithmetic condition.

This note retains the accepted normalization \(C_n=3^{-6n}\), the complete residue pairing, and the nonperfect physical state pairing. It constructs a bounded global Virasoro current that converts the node stress into two actual ramification-vacuum descendants. Its original coordinate comparison retains the same factor of three. No new normalization or family test is made; these are author derivations without independent review.

## Good node algebra and actual cyclic action

Use the fixed good-reduction field and constants

\[
\beta^2=-3,\qquad
\alpha^3=-\frac14,\qquad
u^2=-\beta\alpha,\qquad
\zeta=\frac{-1+\beta}{2}.
\]

Let \(R\) be its valuation ring, \(A=R[[Y]]\), and

\[
B=A[X]/\bigl(X^3+\beta X^2-X-Y^2\bigr),
\qquad Q(X)=X^3+\beta X^2-X.
\tag{1}
\]

The actual deck transformation is

\[
\sigma(X)=\zeta X+\frac{1-\zeta}{\beta},\qquad
\sigma(Y)=Y.
\tag{2}
\]

Its special fiber is \(X\mapsto X+1\) on \(Y^2=X^3-X\). The discriminant of the polynomial in (1) is
\((1+3\beta Y^2)^2\), a unit in \(A\). Thus (1) is a genuine finite étale constant-\(C_3\) torsor on this formal node neighborhood. This assertion is different from the false claim that the original dilatation \(q=2u^3Y\) is finite flat.

## Integral normal basis and contraction

The explicit construction is developed in [the torsor calculation](wild-torsor-contraction.md). Put

\[
h=\frac{X^2}{Q'(X)}\in B,\qquad h_j=\sigma^j(h).
\tag{3}
\]

The residue trace identities give
\[
\operatorname{Tr}_{B/A}(h)=1,\qquad
\sum_{j=0}^2h_j=1.
\]

Moreover, the determinant of the three \(h_j\) in the basis \(1,X,X^2\) is

\[
\boxed{-\frac2{(1+3\beta Y^2)^2}\in A^\times.}
\tag{4}
\]

Thus their orbit is an integral normal basis. No inverse of three occurs.

For a semilinear \(B[C_3]\)-module \(M\), its homogeneous equivariant group cochains have the explicit positive-degree contraction

\[
(Hf)(g_0,\ldots,g_{r-1})
=\sum_{g\in C_3}g(h)\,
f(g,g_0,\ldots,g_{r-1}).
\tag{5}
\]

Equivariance follows by reindexing the sum, and the alternating homogeneous differential gives \(dH+Hd=1\), using \(\sum_g g(h)=1\). In degree zero the corresponding projection is
\[
m\longmapsto\sum_g g(hm).
\tag{6}
\]

This is an actual arithmetic contraction of the constant cyclic action on the good cover. It proves exact semilinear descent for the completed node object once that object and its evaluation map have been constructed integrally over \(B\). It does not assert that an arbitrary generic-fiber evaluation extends to such a map.

## The original stress row in the good basis

Let \(a=P_V(0)\), and retain the normalized weight-two collision state \(b=3^{6n}v_2\) from [the ternary return](ternary-integral-return.md#the-actual-stress-comparison). On the three original tensor stress states,

\[
B(b,\omega_j)=s,\qquad
s=\frac{8na}{3}.
\tag{7}
\]

Identify the three sheet labels over the node with the three idempotent factors of the split étale algebra \(B\). Their sum is \(1\), and the trace of each is one. Consequently the generic stress evaluation is exactly

\[
\boxed{\ell_b=s\,\operatorname{Tr}_{B/A}.}
\tag{8}
\]

The character lattice sees only \(\ell_b(1)=8na\) and zero on the two nontrivial eigenspaces. The good node algebra sees the stronger test

\[
\boxed{\ell_b(h_j)=\frac{8na}{3}\quad(j=0,1,2).}
\tag{9}
\]

Since the \(h_j\) form an integral basis, (8) extends to an \(A\)-valued map on \(B\) if and only if \(s\in A\). In the original rational-integer branch this is exactly \(3\mid na\). Changing the trace-one element cannot repair the problem: every \(h'\in B\) with \(\operatorname{Tr}h'=1\) has \(\ell_b(h')=s\).

Thus the new torsor contraction removes an obstruction to descent of **integral semilinear modules** but does not, on its own, prove integrality of the distinguished dual evaluation. The full VOA source must show that (8) is an integral map before the contraction can transport it.

## Residue and pairing retained

The original node scale is \(q=2u^3Y\). The complete residue-jet coevaluation and Cauchy kernel are preserved exactly, as proved in [local duality](elliptic-local-duality.md#exact-cancellation-in-the-residue-complex):

\[
\sum_{r=0}^Nq^r\otimes q^{-r-1}dq
=\sum_{r=0}^NY^r\otimes Y^{-r-1}dY,
\qquad
\frac{dq_2}{q_2-q_1}=\frac{dY_2}{Y_2-Y_1}.
\tag{10}
\]

This cancellation applies to a complete coefficient and its residue dual. The physical state coevaluation still lies in \(S_m\otimes S_m^\#\), and replacing \(S_m^\#\) by \(S_m\) would discard the original discriminant. Equations (5) and (10) do not permit that replacement.

## The exact wild boundary module

At good infinity use \(z=-X/Y\), \(s=1/Y\). The genuine finite flat quotient has

\[
A_\infty=R[[s]],\qquad
B_\infty=A_\infty[z]/
\bigl(z^3-\beta sz^2-s^2z+s\bigr).
\tag{11}
\]

The [torsor calculation](wild-torsor-contraction.md) computes the trace row

\[
\bigl(\operatorname{Tr}1,\operatorname{Tr}z,\operatorname{Tr}z^2\bigr)
=(3,\beta s,-s^2).
\]

It follows that

\[
\operatorname{Tr}(B_\infty)
=(3,\beta s,s^2)=(\beta,s)^2,
\qquad
\boxed{
H^{2r}(C_3,B_\infty)=A_\infty/(\beta,s)^2\quad(r>0),
\quad H^{2r+1}(C_3,B_\infty)=0.
}
\tag{12}
\]

Thus no integral trace-one element exists at this boundary. The constant part is the injective submodule

\[
R/3R\hookrightarrow A_\infty/(\beta,s)^2.
\tag{13}
\]

For the actual stress evaluation, its obstruction is the constant class

\[
\boxed{[8na]\in R/3R\subset H^2(C_3,B_\infty).}
\tag{14}
\]

On the constant summand, the scalar comparison is the Bockstein
\([r]\mapsto r/3\bmod R\); (14) gives exactly \(8na/3\bmod R\). This is the same contact as (9), now located in the integral cohomology of the actual wild cover. It is not a substitute character model.

The affine trace-one element has the exact infinity expression

\[
h=-\frac{z^2}{(\beta z+s)^2}
=-\frac{(1-sz)^2}{(z^2-\beta)^2}.
\tag{15}
\]

Its poles are double poles at the two generic ramification sections
\(P_\pm:z=\pm\gamma\), \(\gamma^2=\beta\). At the third generic fixed point \(O\), it is regular with \(h(O)=1/3\). In the special fiber its pole has order four at the merged point. The polar divisor \(2P_++2P_-\) pulls back along \(O\) with valuation one, exactly the missing denominator in \(h(O)\).

The cochain contraction (5) is not automatically a map of current complexes. For an equivariant connection \(\nabla\), its commutator is

\[
(\nabla H-H\nabla)f
=\sum_g d(g(h))\,f(g,\ldots),
\qquad
dh=\frac{2X(\beta X-1)}{Q'(X)^2}\,dX.
\tag{16}
\]

The additional differential has at most triple poles at \(P_\pm\). These are finite descendant source terms; they cannot be omitted when passing from semilinear descent to VOA currents.

## A bounded global stress current

There is a useful explicit reduction of those polar terms for the selected stress insertion. Let

\[
U=\alpha+u^2X,\qquad \eta=\omega_{\mathrm{good}},
\qquad
\boxed{\mathscr V=-\frac U\alpha\frac hY\,\eta^{-1}.}
\tag{17}
\]

This is a genuine meromorphic vector field on the good elliptic curve. At the three attachment nodes \(P_j\), with local coordinate \(Y\),
\[
U(P_j)/\alpha=\zeta^j,\qquad
Q'(X(P_j))=-\zeta^{2j}.
\]
Consequently its simple-pole coefficient is exactly \(h(P_j)\). Those three coefficients are

\[
0,\quad \frac{1-\beta}{2},\quad\frac{1+\beta}{2},
\qquad\sum_jh(P_j)=1.
\tag{18}
\]

At the ramification cluster, put
\[
H(z)=1-\beta z^2-2sz,\qquad \eta=\frac{dz}{H(z)}.
\]
Since \(U/\alpha=(s+\beta z)/s\), equations (15) and (17) give

\[
\boxed{
\mathscr V=
-\frac{z(1-sz)H(z)}{z^2-\beta}\,\partial_z.
}
\tag{19}
\]

At \(z_0=\pm\gamma\), one has \(s_0=-\beta z_0\),
\(1-s_0z_0=-2\), and \(H(z_0)=-2\). Thus, for the integral translated coordinate \(t=z-z_0\),

\[
\mathscr V=
\left(-\frac2t+O(1)\right)\partial_t.
\tag{20}
\]

Only the actual vacuum descendant \(L_{-2}\mathbf1=\omega\) appears. The double-pole \(L_{-3}\mathbf1\) terms of \(h\) cancel after multiplication by \(U\) in (17). At \(O\), the field is regular:
\[
\mathscr V=\left(\frac z\beta+O(z^2)\right)\partial_z.
\tag{21}
\]
Its ordinary action on a vacuum vector vanishes, but its coefficient \(1/\beta\) is nonintegral. It cannot be discarded if that vacuum has first been replaced by a shifted-energy insertion.

The central projective-connection contacts also remain explicit. In the formal Abel coordinate \(\ell=\int\eta\),
\[
\{\ell,Y\}|_{P_j}=-4\beta,\qquad
\{\ell,t\}|_{P_\pm}=-\beta.
\tag{22}
\]
The first follows from
\(\eta/dY=-\zeta^{-2j}(1+3\beta Y^2)^{-2/3}\).
For the second, \(H(z_0)=-2\), \(H'(z_0)=0\), and \(H''(z_0)=-2\beta\).
Because every pole in (17) is simple, the total Schwarzian residue is
\[
(-4\beta)\sum_jh(P_j)+(-\beta)(-2-2)=0.
\tag{23}
\]

Hence the vector field gives the actual generic-fiber Ward source

\[
\boxed{
\sum_j h(P_j)\,\omega_{\mathrm{node},j}
-2\omega_{P_+}-2\omega_{P_-}.
}
\tag{24}
\]

Its evaluation in the covering vacuum block is zero. Every displayed negative-mode input is a primal integral state, and its coefficients are integral. This does not replace the coalescing ramification cluster by three disjoint integral discs: the global pole divisor and its original marked sections are still those of (19).

## Evaluation and the original sheet scale

For the full Jacobi candidate multiplied by \(3^{6n}\), the cover vacuum value is \(a=P_V(0)\). The flat torus stress one-point function vanishes at \(j=0\), since \(DZ_V\) is a weight-two modular function and the order-three elliptic stabilizer acts nontrivially on that weight. Thus the local coordinate stress values are exactly the central Schwarzian contributions:

\[
\Psi(\omega_{\mathrm{node},j})=-8n\beta a,\qquad
\Psi(\omega_{P_\pm})=-2n\beta a.
\tag{25}
\]

Equation (24) evaluates to
\(-8n\beta a+4n\beta a+4n\beta a=0\), retaining both ramification insertions. The accepted global primal evaluator applies to these ordinary integral state insertions, with the fixed Hodge comparison from the cover normalization.

However, the original node coordinate is \(q=a_{\mathrm{node}}Y\), where

\[
a_{\mathrm{node}}=2u^3,\qquad
a_{\mathrm{node}}^2=-3\beta.
\]

A weight-two state in that original coordinate is \(a_{\mathrm{node}}^{-2}\omega\) in the \(Y\)-coordinate. Therefore

\[
\boxed{
a_{\mathrm{node}}^{-2}(-8n\beta a)=\frac{8na}{3}.
}
\tag{26}
\]

The global primal Ward relation computes the full contact and cancels its artificial pole-order losses, but it does not supply the extra divisibility needed in (26). In particular, retaining all primal ramification descendants does not permit division by \(a_{\mathrm{node}}^2\) inside the integral state sheaf.

## Remaining global comparison

The constructive descent now consists of the normal basis (3)–(4), the exact contraction (5), the coordinate-residue cancellation (10), and the actual global stress current (17). Its failure to extend over the wild boundary is measured by the finite module (12), with the marked constant class (14). This is a concrete place where a holomorphic-only source relation could act.

One still needs either a derived VOA relation killing the actual class \([8na]\), or a source-compatible pairing that cancels the remaining one-sided scale in (26) without replacing the physical dual. Ordinary affine torsor descent and the integral primal CM evaluator do not establish that final step. The universal ternary condition remains unresolved.
