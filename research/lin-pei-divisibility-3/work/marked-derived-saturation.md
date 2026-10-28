# Finite vacuum observation and marked derived saturation

Every rational VOA has, for each finite cutoff, an actual Zhu-circle sum whose zero mode agrees with \(L_0\) on all retained vacuum grades. Consequently the complete coevaluation recursion and its Ward correction, after passage to the finite physical mode carriers, do not by themselves retain the full holomorphic state relation. An existing actual nonholomorphic affine countermodel satisfies that finite package while its marked trace image is nonzero.

The distinction is an explicit state in the finite vacuum-action kernel. A derived saturation proof must retain that state-level information, or the other-module channels of the full derived node. A second calculation gives the actual Bockstein cycle of the cleared coevaluation. Its connecting image is the marked class \(nt_n\), and increasing the clearing scalar preserves this class rather than removing it.

These are author derivations, not independently reviewed results. No saturation theorem proving the original Lin–Pei assertion is obtained.

## A circle sum matching every fixed finite vacuum window

Let \(V_K\) be a number-field-defined rational VOA of CFT type, and suppose its complexification is strongly rational. Holomorphicity is not assumed in this section. For a finite integer \(N\ge0\), define

\[
\mathcal B_N=\bigoplus_{\substack{0\le m\le N\\V_m\ne0}}
\operatorname{End}_K(V_m),
\qquad
\rho_N(v)=\bigl(o(v)|_{V_m}\bigr)_{m\le N}.
\tag{1}
\]

The zero-mode map is extended linearly to inhomogeneous states. Put

\[
\mathcal K_N=\ker\rho_N\subset V_K.
\tag{2}
\]

This is a kernel of finite observations; it is not being asserted to be a vertex-algebra ideal.

**Finite-window theorem.** There is an actual state \(a_N\in O(V_K)\), expressible as a finite sum of ordinary Zhu circles, such that

\[
\boxed{o(a_N)|_{V_m}=mI_{V_m}\quad(0\le m\le N).}
\tag{3}
\]

More generally,

\[
\boxed{
\rho_N(O(V_K))
=\{(X_m)\in\mathcal B_N:X_0=0\}.
}
\tag{4}
\]

**Proof.** After extension to \(\mathbb C\), higher-Zhu semisimplicity and its simple-module correspondence give

\[
A_N(V_{\mathbb C})
\cong
\bigoplus_{\substack{M\in\operatorname{Irr}(V_{\mathbb C})\\0\le r\le N\\M(r)\ne0}}
\operatorname{End}_{\mathbb C}(M(r)).
\tag{5}
\]

The map \(A_N\to A_0\) retains the simple top blocks \(M(0)\). These facts are the higher-Zhu construction and rational module correspondence of [Dong–Li–Mason, Sections 2–4](https://arxiv.org/html/q-alg/9612010v1).

Choose the element of (5) that acts by \(mI\) on the vacuum-module block \(V_m\), \(1\le m\le N\), and by zero on every other block. It lies in \(\ker(A_N\to A_0)\). A lift to \(V_{\mathbb C}\) therefore belongs to \(O(V_{\mathbb C})\), and has the required vacuum actions. The same construction with arbitrary prescribed \(X_m\), \(m\ge1\), proves (4) over \(\mathbb C\). The reverse inclusion holds because an ordinary circle acts as zero on the vacuum top.

The construction descends to \(K\) without requiring all simple modules to split over \(K\). The conditions on an element of the finite-dimensional \(K\)-algebra \(A_N(V_K)\) are the linear equations
\[
\pi_{N,0}(x)=0,\qquad \rho_N(x)=(0,I,2I,\ldots,NI).
\]
They have a solution after the faithfully flat extension to \(\mathbb C\), hence have a solution over \(K\). Lifting that solution to \(V_K\) gives (3). The same linear argument proves (4). ∎

The state \(a_N\), and its circle fields, can depend on \(N\). No uniform bound on their weights as \(N\) grows is asserted.

## The exact state information erased by the window

Let \(\varepsilon:A_0(V_K)\to\operatorname{End}(V_0)=K\) be the vacuum-top action. Equation (4) gives the exact sequence

\[
\boxed{
0\longrightarrow
\frac{\mathcal K_N}{\mathcal K_N\cap O(V_K)}
\longrightarrow A_0(V_K)
\xrightarrow{\ \varepsilon\ }K
\longrightarrow0.
}
\tag{6}
\]

Indeed, the image of \(\mathcal K_N\) in \(A_0\) lies in \(\ker\varepsilon\). Conversely, represent a class in \(\ker\varepsilon\) by \(v\in V_K\). Its finite vacuum action has zero vacuum-top component. By (4), some \(b\in O(V_K)\) has the same finite vacuum action; then \(v-b\in\mathcal K_N\) represents the original class.

Thus for every rational VOA, the finite physical quotient satisfies

\[
\boxed{
\mathcal B_N/\rho_N(O(V_K))\cong K.
}
\tag{7}
\]

This quotient alone has the same one-dimensional vacuum form as the ordinary Zhu algebra of a holomorphic VOA. The nonvacuum ordinary-Zhu information is exactly the left side of (6).

For the particular state from (3), retain the residual state

\[
r_N=\omega-a_N\in\mathcal K_N.
\tag{8}
\]

Its ordinary Zhu class is \([\omega]\). On a simple module \(M\) of lowest conformal weight \(h_M\),

\[
\boxed{o(r_N)|_{M(0)}=h_M I_{M(0)}.}
\tag{9}
\]

The circle sum \(a_N\) acts trivially on every simple top. Consequently, if some \(h_M\ne0\), the residual state in (8) is nonzero despite being invisible on every retained vacuum grade. No implication that all nonholomorphic VOAs have such a nonzero \(h_M\) is needed here.

## The finite coevaluation and Ward package is reproduced

Choose a conformal integral seed \(S\) as in [conformal-dvr-seed.md](conformal-dvr-seed.md), and localize at a prime over two or three. Clearing the finitely many coefficients of the actual circle expression for \(a_N\) gives

\[
\alpha a_N=\sum_{i=1}^{L}u_i\circ v_i,
\qquad
0\ne\alpha\in R,\quad u_i,v_i\in S
\text{ homogeneous}.
\tag{10}
\]

The retained residual is the integral state

\[
\alpha r_N
=\alpha\omega-\sum_i u_i\circ v_i\in S.
\tag{11}
\]

Equation (11) is not silently replaced by zero. Nevertheless, its zero mode vanishes on \(V_0,\ldots,V_N\).

Use the original lattices \(P_m=S_m\), duals \(P_m^\#\), and canonical coevaluations \(\mathsf c_m\). For the homogeneous modes

\[
U_{i,s}=(u_i)_{\operatorname{wt}u_i-1-s},
\qquad
V_{i,s}=(v_i)_{\operatorname{wt}v_i-1-s},
\]

define exactly the source transfers of [holomorphic-trace-source.md](holomorphic-trace-source.md):

\[
\mathsf T_{i,s}^{(m)}(x\otimes y)
=U_{i,s}x\otimes V_{i,-s}^{\dagger}y
-V_{i,s}x\otimes U_{i,-s}^{\dagger}y.
\tag{12}
\]

The full invariant adjoints and all descendants are retained. The literal circle zero-mode identity and (3) give

\[
\boxed{
\alpha m\,\mathsf c_m
=\sum_i\sum_{s=1}^{m}
s\,\mathsf T_{i,s}^{(m)}(\mathsf c_{m-s})
\qquad(1\le m\le N).
}
\tag{13}
\]

Thus the same integral chain maps

\[
g_{i,s}:F_{m-s}\to F_m,\qquad
F_m=[P_m\otimes P_m\xrightarrow{\mu_m}\operatorname{End}_R(P_m)]
\]

satisfy

\[
\alpha m\,\iota_m
=\sum_{i,s}s(g_{i,s})_*\iota_{m-s}.
\tag{14}
\]

Their composition with the complete trace-state maps \(f_m:F_m\to G\), \(G=[S_2\to S_2^*]\), has the full lower-grade correction

\[
\Delta_{i,s}^0(X)(b)
=\operatorname{Tr}_{P_{m-s}}X
\left(
V_{i,-s}[b_1,U_{i,s}]
-U_{i,-s}[b_1,V_{i,s}]
\right).
\tag{15}
\]

This follows from actual rectangular trace cyclicity and the actual mode commutator. Nothing in its derivation requires that \(a_N=\omega\) as a state; the equality of their operators on the retained grades is sufficient. For \(b=\omega\), it restores the shift from \(m-s\) to \(m\), exactly as in the holomorphic source.

Equations (13)–(15) reproduce the structural finite identities with the actual fields of (10). They do not claim that the individual fields or numerical transfer matrices equal those of some separately chosen holomorphic primitive.

## An actual obstruction to saturation from the physical package alone

The already established [affine countermodel](cubic-ope-identity.md) is

\[
U=L_{63}(E_8),\qquad c=168=24\cdot7.
\]

It is strongly rational, has

\[
D=\dim U_7\equiv8\pmod{12},
\qquad
\tau_7=\frac D{12}\omega,
\]

and its complete corrected cubic has reduced denominator nine. Its additional adjoint module has lowest conformal weight \(10/31\).

Apply the finite-window theorem with \(N=7\). It supplies an actual finite circle sum \(a_7\in O(U_K)\) and, after clearing in a conformal seed, the full package (10)–(15). At a prime over three, the selected class \(7t_7\) is nonzero. The missed state in (11) is detected on the adjoint top by

\[
o(r_7)|_{L_{63}(E_8,\theta)(0)}
=\frac{10}{31}I.
\tag{16}
\]

No new family calculation is used here: the affine arithmetic and trace-state identity are adopted from the existing note. The new point is the existence of the actual circle witness producing every finite physical relation despite that failure.

Consequently, a saturation or Fitting argument using only the physical complexes \(F_m\), their generic acyclicity, the marked coevaluations, and relations (13)–(15) cannot establish \(nt_n=0\). This is an actual VOA countermodel to that package. It is not a counterexample to a method that retains the full state equality \(\alpha\omega=\sum_i u_i\circ v_i\).

The full derived mode-transition object is also outside this countermodel's scope: its other simple-module channels can distinguish \(U\) from a holomorphic VOA. The theorem explains why those channels, or the state residual (11), cannot be discarded when passing to a smaller physical carrier.

## The row a finite presentation must retain

This distinction is already a finite exact sequence. For a chosen finite list of integral circle states \(b_1,\ldots,b_L\), choose \(H\) so that they and \(\omega\) belong to the finite free lattice \(W=\bigoplus_{h=0}^H S_h\). Let
\[
d:R^L\longrightarrow W,\qquad d(c)=\sum_i c_i b_i,
\]
and define
\[
\begin{aligned}
\mathcal P_{\mathrm{state}}
&=\{(\alpha,c):d(c)-\alpha\omega=0\},\\
\mathcal P_{\mathrm{vac}}
&=\{(\alpha,c):\rho_N(d(c)-\alpha\omega)=0\}.
\end{aligned}
\]
All maps have finite matrices over \(R\). The actual residual map gives
\[
\boxed{
0\longrightarrow\mathcal P_{\mathrm{state}}
\longrightarrow\mathcal P_{\mathrm{vac}}
\xrightarrow{\ (\alpha,c)\mapsto d(c)-\alpha\omega\ }
\mathcal R_N
\longrightarrow0,
\qquad
\mathcal R_N\subset W\cap\mathcal K_N.
}
\tag{16a}
\]
Here \(\mathcal R_N\) is the image, not an assumed saturated lattice. Replacing the state-coordinate matrix by its vacuum-action matrix computes \(\mathcal P_{\mathrm{vac}}\), not \(\mathcal P_{\mathrm{state}}\). The extra row or relative module \(\mathcal R_N\) must therefore survive a derived or Fitting calculation.

For the witness (10), the residual in (16a) is \(-\alpha r_N\). It is zero on every retained physical grade and, in the affine countermodel, acts on the additional top as \(-10\alpha/31\). Thus the difference between the two finite presentations is supplied by an actual state, rather than by an abstract choice of torsion module.

## An actual Bockstein cycle for the cleared marked source

The finite recursion does yield an explicit derived obstruction. This calculation applies to the genuine holomorphic primitive as well as to the finite-window primitive above, at the retained grade.

Set \(W_0=\mathbf1\otimes\mathbf1\), and define the integral primal tensors recursively by

\[
W_m
=\sum_i\sum_{s=1}^{m}
s\,\alpha^{s-1}\frac{(m-1)!}{(m-s)!}\,
\mathsf T_{i,s}^{(m)}(W_{m-s}).
\tag{17}
\]

Every coefficient is integral. Induction using (13) gives the literal equality

\[
\boxed{
W_m=\alpha^m m!\,\mathsf c_m
\in P_m\otimes_RP_m.
}
\tag{18}
\]

At the critical grade let \(t_n=(f_n)_*\iota_n\), which is the distinguished trace class in the target case, and put

\[
a=\alpha^n n!,\qquad
w=nW_n,\qquad
y=f_n^1(w)\in M=S_2.
\]

The original path differential and OPE chain map satisfy

\[
\mu_n(w)=anI_{P_n},\qquad
\beta_M(y)=a\,f_n^0(nI_{P_n}).
\tag{19}
\]

These equations retain the original coevaluation and the complete degree-one map \(f_n^1=\Phi_n\). If (17) is transported to lower-grade trace data, the correction (15) remains part of that map.

Reduce the two-term complexes modulo \(a\). The tensors \(\bar w\) and \(\bar y\) are actual degree-one cycles in \(F_n/aF_n\) and \(G/aG\). The Bockstein connecting maps for multiplication by \(a\) give

\[
\boxed{
\delta_F[\bar w]=n\iota_n,\qquad
\delta_G[\bar y]=nt_n,\qquad
(f_n)_*\delta_F[\bar w]=\delta_G[\bar y].
}
\tag{20}
\]

For example, the second identity is obtained by lifting \(\bar y\) to \(y\), applying its differential in (19), and dividing that differential by \(a\). No division of a lattice vector by \(a\) has been presumed integral.

Since \(G=[M\xrightarrow{\beta_M}M^*]\) has injective differential and no term in degree two, its exact coefficient sequence gives

\[
\boxed{
\delta_G:H_1(G/aG)\xrightarrow{\;\sim\;}
H_0(G)[a]=\mathfrak D_2[a].
}
\tag{21}
\]

In this particular finite carrier, vanishing of the marked Bockstein is therefore equivalent to the literal source divisibility

\[
[\bar y]=0
\quad\Longleftrightarrow\quad
y\in aM.
\tag{22}
\]

The fact that \(t_n\) has order dividing twelve does not make the cycle in (20) zero. It bounds its connecting image.

If the clearing scalar is enlarged from \(a\) to \(ba\), the corresponding cycle is represented by \(by\). The natural map of coefficient complexes sends \(\bar y\) to \(by\bmod baM\), and

\[
\delta_{ba}[by]=\delta_a[y]=nt_n.
\tag{23}
\]

Thus multiplying a primitive by a deeper clearing scalar preserves the marked Bockstein. It does not supply a saturation argument. At a fixed clearing scalar, the tensor \(W_n=a\mathsf c_n\) is itself independent of the chosen recursive witness. The Bockstein therefore cannot recover the primitive-specific state row after that row has been erased.

## The retained condition for a successful derived argument

The finite-window theorem identifies what a derived presentation must preserve: the complete state row (11), not only its vanished action on finitely many vacuum grades. Equivalently, a construction using full mode-transition objects must retain the nonvacuum channels until holomorphicity has been used in a way compatible with the selected observation.

The explicit Bockstein (20) is a finite source on which such a theorem could act. A successful argument would make this particular class zero using the genuine holomorphic state relation and the retained Ward map. Generic acyclicity, bounded order of its image, or increasing the scalar \(\alpha\) does not do so. The actual affine example shows that those physical relations alone cannot be strengthened to the desired conclusion.

This leaves a sharper research target than saturation of the entire Zhu algebra: prove divisibility of the specific state \(y=f_n^1(nW_n)\) by \(a=\alpha^n n!\), or produce a compatible integral homotopy that forces its Bockstein to vanish, while retaining the full state relation and all mode-source corrections. No such additional relation is proved here.
