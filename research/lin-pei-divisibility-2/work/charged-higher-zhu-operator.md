# Charged higher Zhu operator

## Scope

The selected charged defect has a canonical image in the seed's higher Zhu algebra \(A_n(V)\). Actual permutation-base states of weight at most \(4n\) realize every matrix unit on its selected \(V_n\) block and vanish on the lower seed grades. Their state representatives have an explicit conductor bound in terms of the actual weight-\(n\) pairing and a finite coordinate action. Thus the relevant operator input is supplied by actual fields, rather than an abstract matrix model.

This does not determine the specific higher-Zhu image of the charged class \(\kappa_N\), its conductor, or its selected trace. Those remain the arithmetic target.

## Actual higher-Zhu quotient

Let \(V\) be an eligible holomorphic VOA of central charge \(24n\), let \(m>\max(2n,3)\) be prime, and set

\[
T=V^{\otimes m},\qquad
g=(1\,2\,\cdots\,m),\qquad
U=T^{\langle g\rangle},\qquad
N=2nm.
\tag{1}
\]

The [charged sewing reduction](charged-sewing-reduction.md) supplies the actual class

\[
\kappa_N=\mu_{r_0}(K_N-C_{2N})\in A(U),\qquad
E_0=m\operatorname{Tr}_{V_n}\rho_+(\kappa_N).
\tag{2}
\]

Here \(\rho_+\) is the action on the lowest space of \(U_{1,0}\), identified with the seed vector space \(V_n\).

Since \(n/m<1\), the fixed-part product defining the twisted higher Zhu algebra is the ordinary Zhu product on \(U\). The fixed-part ideal contains \(O(U)\), and all nonfixed parts vanish in the complex quotient. Thus [Dong–Li–Mason, Lemma 2.3(ii) and Theorem 2.4](https://arxiv.org/html/q-alg/9702027) give an algebra epimorphism

\[
A(U)\twoheadrightarrow A_{g,n/m}(T).
\tag{3}
\]

The permutation-twisted realization has underlying vector space \(V\), with seed grade \(s\) becoming relative twisted grade \(s/m\). Rationality and holomorphy give a single simple twisted module. The higher-Zhu module classification and semisimplicity therefore identify the faithful truncated actions as

\[
A_{g,n/m}(T)
\cong\bigoplus_{s=0}^n\operatorname{End}_{\mathbb C}(V_s)
\cong A_n(V).
\tag{4}
\]

Zero summands are omitted. The source statements are [twisted Dong–Li–Mason, Theorems 4.3–4.4](https://arxiv.org/html/q-alg/9702027), [untwisted Dong–Li–Mason, Proposition 3.4 and Theorems 4.9–4.10](https://arxiv.org/html/q-alg/9612010), and the [Barron–Dong–Mason permutation-module equivalence](https://arxiv.org/html/math/9803118). The identification in (4) uses the actual graded action, rather than an arbitrary isomorphism between semisimple algebras.

Write the composite map as

\[
\Phi_{m,n}:A(U)\twoheadrightarrow A_n(V).
\tag{5}
\]

Then the specific retained input is

\[
\Omega_{m,n}=\Phi_{m,n}(\kappa_N),\qquad
E_0=m\operatorname{Tr}_{V_n}\bigl(o(\Omega_{m,n})\bigr).
\tag{6}
\]

The notation \(o\) in (6) means the higher-Zhu action. Replacing \(A_n(V)\) by the ordinary algebra \(A(V)\cong\mathbb C\) would erase the selected matrix block and is invalid.

## Exact state lift

Let \(a_j\) be the rational coefficients specified by

\[
\exp\!\left(-\sum_{j\geq1}a_jz^{j+1}\partial_z\right)z
=h_m(z):=\frac{(1+z)^m-1}{m},
\tag{7}
\]

and put

\[
D_m=\Delta_m(1)
=\exp\!\left(\sum_{j\geq1}a_jL_j\right)m^{-L_0}.
\tag{8}
\]

All expressions are finite on each bounded-weight subspace. For a seed state \(u\), write \(\overline u=\sum_{t=1}^m u^{(t)}\in U\). Extracting the zero mode from the BDM twisted-field formula gives, on every seed grade,

\[
o_g(\overline u)=m\,o_V(D_mu).
\tag{9}
\]

For homogeneous \(u\in V_h\), this follows by expanding \(D_mu\) by weight: a component of weight \(h-j\) contributes precisely its ordinary zero mode, and summing the \(m\) tensor positions multiplies that coefficient by \(m\). The zero mode of an inhomogeneous state is understood componentwise.

In particular,

\[
\Phi_{m,n}([\overline u])=m[D_mu]_n.
\tag{10}
\]

The actual state-level lift

\[
\Psi_m(v)=\frac1m\overline{D_m^{-1}v}\in U
\tag{11}
\]

satisfies

\[
o_g(\Psi_m(v))=o_V(v),\qquad
\Phi_{m,n}([\Psi_m(v)])=[v]_n.
\tag{12}
\]

The map \(D_m^{-1}\) does not increase weight. Formula (11) is a lift of states and their operators; it is not asserted to descend to an algebra section \(A_n(V)\to A(U)\).

## Bounded-weight matrix unit

Normalize the invariant bilinear form on \(V\) by \((\mathbf1,\mathbf1)=1\). For \(a\in V_n\) and homogeneous \(v\), define

\[
R_n(a,v)=\operatorname{Res}_z
\frac{(1+z)^{2n}}{z^{2n+1}}Y(a,z)v.
\tag{13}
\]

The \(k=0\) specialization of [Dong–Li–Mason, equation (3.4)](https://arxiv.org/html/q-alg/9612010) is the exact operator identity

\[
o(R_n(a,v))
=a_{-1}v_{\operatorname{wt}(v)+n-1}
\quad\text{on }V_{\leq n}.
\tag{14}
\]

For arbitrary \(b\in V_n\), the full bilinear adjoint is

\[
(b_{-1})^\dagger
=(-1)^n\sum_{j=0}^{n}
\frac{(L_1^jb)_{2n-j-1}}{j!}.
\tag{15}
\]

No primary-state assumption is made. Set

\[
P_n(a,b)=(-1)^n\sum_{j=0}^{n}
\frac{R_n(a,L_1^jb)}{j!}.
\tag{16}
\]

Equations (14)–(15) show that its zero mode is
\(a_{-1}(b_{-1})^\dagger\) on \(V_{\leq n}\). Therefore

\[
o(P_n(a,b))w=
\begin{cases}
(b,w)a,&w\in V_n,\\
0,&w\in V_s,\ s<n.
\end{cases}
\tag{17}
\]

This is an actual rank-one operator: its annihilation step returns the vacuum, and its creation step sends the vacuum to \(a\).

The finite state itself is explicit:

\[
P_n(a,b)=(-1)^n
\sum_{j=0}^{n}\sum_{i=0}^{2n}
\frac{\binom{2n}{i}}{j!}
a_{i-2n-1}L_1^jb.
\tag{18}
\]

Each constituent has weight \(4n-j-i\leq4n\), and only negative modes of \(a\) occur. For a basis \(a_1,\ldots,a_{d_n}\) of \(V_n\), let \(b^1,\ldots,b^{d_n}\) be its actual invariant-form dual. Then

\[
Z_{ij}=\Psi_m(P_n(a_i,b^j))\in U_{\leq4n}
\tag{19}
\]

has zero mode \(E_{ij}\) on \(V_n\) and zero on every lower seed grade. These are generally finite inhomogeneous states. Their weight bound is independent of \(m\).

Thus every element of the selected matrix block has an actual bounded-weight representative after choosing its matrix coefficients. This construction does not assert that the particular matrix in (6) has already been computed.

## Pairing and coordinate conductor

The following arithmetic statement has explicit lattice hypotheses. Let \(R\) be a characteristic-zero discrete valuation ring with uniformizer \(\pi\) and residue characteristic \(p=2\) or \(3\), with the VOA and its form defined over its fraction field. Choose graded finite free lattices \(L_s\) through weight \(4n\), with \(L_0=R\mathbf1\). Assume the ordinary products occurring in (18) and the required \(L_1\)-actions preserve these lattices. Define the actual dual conductor by

\[
\delta_n=\min\{d\geq0:\pi^dL_n^\vee\subseteq L_n\},
\tag{20}
\]

and the finite coordinate cost by

\[
c_m(4n)=\min\{c\geq0:
\pi^cD_m^{-1}L_{\leq4n}\subseteq L_{\leq4n}\}.
\tag{21}
\]

For a basis \(a_i\) of \(L_n\) and its actual dual \(b^j\), equations (18)–(19) give

\[
\pi^{c_*}Z_{ij}\in
(L^{\otimes m})^{C_m}_{\leq4n},\qquad
c_*=\delta_n+v_\pi(n!)+c_m(4n).
\tag{22}
\]

Here the tensor lattice only uses the seed grades through \(4n\). The factor \(1/m\) in (11) is a unit and introduces no cost. The resulting operators are \(\pi^{c_*}E_{ij}\) on \(L_n\). The denominators in (22) concern state representatives: the unscaled matrix units themselves preserve the selected lattice.

If every positive \(L_j\) preserves the chosen finite lattice, a direct sufficient bound for (21), with \(H=4n\), is

\[
c_m(H)\leq
\max_{\substack{\ell\geq0,\ j_t\geq1\\
\sum_tj_t\leq H}}
\left(0,\ v_\pi(\ell!)-\sum_tv_\pi(a_{j_t})\right),
\tag{23}
\]

omitting words containing a zero coefficient. This follows by expanding
\(D_m^{-1}=m^{L_0}\exp(-\sum a_jL_j)\). It is a finite bound, not an optimality assertion.

There is a stronger conditional statement. Suppose the graded lattice through the needed range is stable under the actual positive-coordinate action. Both

\[
h_m(z)=\frac{(1+z)^m-1}{m},\qquad
h_m^{-1}(z)=(1+mz)^{1/m}-1
\tag{24}
\]

belong to \(zR[[z]]\) with linear coefficient one. The inverse is integral by recursive inversion of such a series. Coordinate stability and the unit dilation \(m^{-L_0}\) then make \(D_m\) and \(D_m^{-1}\) lattice automorphisms. Moreover, the distinct homogeneous components of the Möbius coordinate action \(e^{L_1}\) are \(L_1^j/j!\), so these divided powers preserve the graded lattice. Under this stronger hypothesis, (22) improves to

\[
\pi^{\delta_n}Z_{ij}\in
(L^{\otimes m})^{C_m}_{\leq4n}.
\tag{25}
\]

Ordinary stability under individual Virasoro modes does not imply the coordinate hypothesis. Enlarging a lattice to achieve that hypothesis can change its actual dual conductor. Neither (22) nor (25) provides a universal unimodular model.

## Selected projector and retained input

Selection of \(V_n\) itself has no factorial cost at the operator level. In the normalized twisted realization, the deck action is \(\zeta_m^{L_0-n}\). After the finite étale adjunction of \(\zeta_m\), the actual group average is

\[
\Pi_n=\frac1m\sum_{j=0}^{m-1}
\zeta_m^{-nj}\zeta_m^{jL_0}.
\tag{26}
\]

It preserves every graded lattice and selects precisely \(V_n\) on \(V_{\leq n}\), because \(n<m\). The projector is already defined over \(R\) as a grading projection. Its generic higher-Zhu expression

\[
e_n=\frac1{n!}\prod_{s=0}^{n-1}([\omega]_n-s)
\tag{27}
\]

is the same operator, but the denominator in this polynomial presentation must not be confused with the cost of the actual deck average.

The complex quotient (5) is not an integral higher-Zhu isomorphism. In particular, the usual elimination of nonfixed eigenspaces can divide by nonzero coefficients involving \(r/m\); such coefficients need not be units at two or three. No saturated integral kernel follows from generic semisimplicity or from the unit group average.

The concrete arithmetic input still required is the selected matrix block of \(\Omega_{m,n}\) in (6), including the base Gram and coordinate costs entering \(\kappa_N\). The matrix-unit states make every entry accessible through actual operator insertions with the costs (22) or (25). For instance, on the selected block,

\[
\operatorname{Tr}_{V_n}
\bigl(o_g(Z_{ji})\,o(\Omega_{m,n})\bigr)
=\bigl(o(\Omega_{m,n})\bigr)_{ij}.
\tag{28}
\]

This is an exact finite operator input, not a trace cancellation. If \(d_n>0\), \(\delta_n=0\), and the stronger coordinate hypothesis holds, the actual integral insertions already include \(Z_{ii}\), whose selected trace is one. Membership in the permutation-base operator image therefore does not itself impose trace divisibility. A constraint on the specific class \(\Omega_{m,n}\) is still needed.

## Record

The new output is the actual quotient (5), the exact state lift (11), and the matrix-unit states (19) with weight bound \(4n\) and conductors (22), (25). The selected defect is the specific higher-Zhu block trace (6). Its value and improved arithmetic bound remain unproved; the operator construction does not supply them automatically.
