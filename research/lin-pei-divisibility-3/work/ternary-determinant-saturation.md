# A canonical determinant for the ternary return

Research date: 2026-10-28. The complete normalized ternary return now has a canonical determinant presentation built from the actual current coinvariants and their primal evaluator. This replaces the freely chosen graph lattices by an insertion-specific fractional vacuum lattice. The resulting parameter family is a genuine integral correspondence between derived current complexes, but it is not a VOA deformation or an endomorphism of the original primal complex.

The determinant still has a possibly nonunit constant term. The first-jet saturation needed for three-integrality remains unproved. The full [task entry](../ENTRY.md) was reread for this batch; the source boundary is [input/README.md](../input/README.md). These are author derivations awaiting independent review.

## Fixed return and source

Use the arithmetic representative and full-coordinate integral seed, and work over a DVR \(R\) above three with fraction field \(K\). The complete crossed coefficient descent over \(K(\zeta_3)\) is established in [ternary-integral-return.md](ternary-integral-return.md#descent-of-the-complete-crossed-line); it is not a remaining premise.

Write

\[
W=V^{\otimes3},\qquad T=S^{\otimes3},\qquad
N=3n,\qquad a=P_V(0),\qquad
b=3^{6n}v_2\in W_2.
\]

The original geometric cover and cap normalization, all three intertwiners, and the finite charged kernel are retained. In particular,

\[
w\le3n,\qquad |r|\le6n,\qquad k+\ell\le36n.
\tag{1}
\]

Put

\[
P_W(q)=\sum_{m\ge0}\dim W_m\,q^m,
\qquad
\Sigma_N=\sum_{s=1}^{N}\sigma_1(s)\dim W_{N-s},
\qquad
c_N=16na\Sigma_N\in R.
\]

The [complete Ward cancellation](ternary-jacobi-source.md#complete-ward-cancellation) gives the actual source identity

\[
\boxed{
\mathcal J_n
=\operatorname{Tr}_{W_N}o(b)-c_N.
}
\tag{2}
\]

Here \(\mathcal J_n\) remains the normalized complete sum of the original kernel (1). Equation (2) does not replace its arithmetic by a character assumption.

Let

\[
A_N=R[q]/(q^{N+1}),\qquad K_N=K[q]/(q^{N+1}).
\]

The [primal current evaluator](integral-chiral-evaluation.md) constructs the genuine derived current complex

\[
\mathsf C_N(T)
=A_N\otimes^{\mathbf L}_{U_{A_N}(\mathfrak l_N)}
(T\otimes_R A_N)
\]

and its vacuum-normalized integral map

\[
\pi_N^T:\mathsf C_N(T)\longrightarrow A_N,
\qquad \pi_N^T([\mathbf1])=1.
\tag{3}
\]

Its zeroth homology modulo \(R\)-torsion is exactly \(A_N\). This uses the full generic holomorphic current quotient, after the integral evaluator has been constructed.

## The insertion-specific integral module

Choose a nonzero \(d\in R\) with \(db\in T\). Let \(L_b\) be the smallest graded \(T\)-module containing \(T\) and \(b\), also closed under the coefficients of the supplied full coordinate action. Then

\[
\boxed{T\subseteq L_b\subseteq d^{-1}T.}
\tag{4}
\]

Every generator of its closure preserves the right-hand module because the corresponding operation preserves \(T\). Each grade of \(L_b\) is therefore a finite free \(R\)-lattice. The module itself is independent of the chosen bound \(d\). No product closure between two arbitrary elements of \(L_b\) is asserted; it is a module for the original seed.

The same marked current source acts on \(L_b\). Hence the inclusion supplies an actual derived morphism

\[
\iota:\mathsf C_N(T)\longrightarrow\mathsf C_N(L_b),
\tag{5}
\]

where the right-hand complex uses the same current algebra \(\mathfrak l_N\). Multiplying an input by \(d\) reduces its trace identities to the primal identities. Thus the ordinary trace evaluator extends, with its original normalization, to

\[
\pi_N^{L_b}:\mathsf C_N(L_b)\longrightarrow d^{-1}A_N
\subset K_N.
\tag{6}
\]

This map is not asserted to take values in \(A_N\).

Define the actual fractional vacuum lattice

\[
\boxed{
I_b=\operatorname{im}\bigl(H_0\pi_N^{L_b}\bigr)
\subset K_N.
}
\tag{7}
\]

It satisfies

\[
A_N\subseteq I_b\subseteq d^{-1}A_N.
\tag{8}
\]

Consequently \(I_b\) is a finite free \(R\)-module of rank \(N+1\), and an \(A_N\)-module. It need not be free or perfect over \(A_N\).

After extension to \(K\), both modules in (4) become the original holomorphic \(W\). The generic current quotient is therefore \(K_N\), and the generic evaluator is its nonzero vacuum identification. As in the primal argument, this proves

\[
H_0\mathsf C_N(L_b)/\operatorname{tors}_R
\simeq I_b.
\tag{9}
\]

Thus the inclusion of torsionfree zeroth homology in (5) is the canonical inclusion

\[
j:A_N\hookrightarrow I_b.
\tag{10}
\]

The finite quotient \(D_b=I_b/A_N\) is a quotient of the actual relative current source. It records an extension of the primal vacuum lattice, not an arbitrary lattice chosen to clear a matrix denominator.

## A canonical first-jet determinant

Set

\[
z_b=\pi_N^{L_b}([b])
=P_W(q)^{-1}\sum_{m=0}^{N}
\operatorname{Tr}_{W_m}o(b)\,q^m\in I_b,
\]

and retain the integral coefficient functional

\[
\ell_N:A_N\longrightarrow R,
\qquad
\ell_N(x)=[q^N]\bigl(P_W(q)x\bigr).
\tag{11}
\]

It is \(R\)-linear, and generally not \(A_N\)-linear. Since \(P_W(0)=1\), one has \(\ell_N(q^N)=1\). Define

\[
u_b=z_b-c_Nq^N\in I_b.
\tag{12}
\]

Equation (2) says exactly

\[
\ell_{N,K}(u_b)=\mathcal J_n,
\tag{13}
\]

where \(\ell_{N,K}\) is the extension to \(K_N\).

There is now a canonical integral rank-one presentation family

\[
\boxed{
d_b(\lambda)=j-\lambda u_b\ell_N:
A_N[\lambda]\longrightarrow I_b[\lambda].
}
\tag{14}
\]

Its two lattices, vector, and covector are specified by the actual insertion, the original current source, and the vacuum-normalized evaluator. They are not freely selected graph lattices.

Choose bases only to write its determinant, and put \(\delta_b=\det j\). The matrix determinant lemma gives

\[
\boxed{
p_b(\lambda)=\det d_b(\lambda)
=\delta_b(1-\lambda\mathcal J_n),
\qquad p_b(\lambda)\in R[\lambda].
}
\tag{15}
\]

Changing either basis multiplies both coefficients by the same unit. The ideal \((\delta_b)\) is the determinant ideal of the actual inclusion (10). It is not presumed to be the unit ideal.

This gives the desired canonical form of the saturation problem:

\[
\boxed{
p_b'(0)\in p_b(0)R
\quad\Longleftrightarrow\quad
\mathcal J_n\in R.
}
\tag{16}
\]

The improvement over the earlier graph presentation is the origin of the determinant: its lattice index is the actual relative vacuum lattice supplied by the full current source and its evaluator. Equation (16) is not a proof of that index saturation.

## Which identities hold in the parameter family

The parameter \(\lambda\) in (14) is not assumed to deform the VOA, its conformal vector, or a normalized system of twist fusion maps. It is not a deformation of an \(A_N\)-linear vacuum line, because \(\ell_N\) extracts a marked coefficient and is only \(R\)-linear.

There is nevertheless an actual derived-current lift of (14). The degree-zero state

\[
u_{\mathrm{state}}=b-c_Nq^N\mathbf1
\]

defines a morphism \(\eta_u:R\to\mathsf C_N(L_b)\) in the derived category, represented by that cycle in a chosen current resolution. Form the composite

\[
F_b=\eta_u\circ\ell_N\circ\pi_N^T:
\mathsf C_N(T)\longrightarrow\mathsf C_N(L_b).
\tag{17}
\]

Each factor is an \(R\)-linear chain map, so

\[
\boxed{\mathfrak d_b(\lambda)=\iota-\lambda F_b}
\tag{18}
\]

is a genuine integral correspondence of derived current complexes. It annihilates Ward boundaries because the primal evaluator does so before homology is taken. Its torsionfree zeroth-homology map is exactly (14).

The state map \(\eta_u\) is a map after passage to the current complex. It is not claimed to be a \(T\)-module morphism from the trivial module before coinvariants. Nor is (18) an endomorphism of \(\mathsf C_N(T)\): its target is the larger insertion module \(L_b\).

No perfectness theorem for the full derived cone of (18) is available here. The finite determinant (15) is the determinant of its torsionfree zeroth-homology map, not the determinant of an unidentified perfect replacement of the entire derived current complex. Higher homology and the relative torsion cannot be discarded by calling the family a holomorphic VOA deformation.

The failure of \(A_N\)-linearity is explicit. Put \(\ell_m(x)=[q^m](P_W(q)x)\), and let \(F_0(x)=u_b\ell_N(x)\) on the generic vacuum line. Then

\[
\boxed{
[q,F_0]=q u_b\ell_N-u_b\ell_{N-1}.
}
\tag{19}
\]

This is not a Ward-boundary failure: (18) remains an \(R\)-linear chain correspondence. It is the additional compatibility that would be needed before interpreting the family as a deformation of an \(A_N\)-linear smoothing object.

## The canonical torsion trace of the first jet

The [Ward determinant construction](ternary-ward-determinant.md) identifies the first derivative with an actual self-extension of the finite torsion module \(D_b=I_b/A_N\). Write

\[
d_1=-u_b\ell_N:A_N\longrightarrow I_b.
\]

Reducing this map modulo \(j(A_N)\) gives a class

\[
\mathfrak e_b\in\operatorname{Ext}^1_R(D_b,D_b)
\tag{20}
\]

through the exact sequence \(0\to A_N\xrightarrow{j}I_b\to D_b\to0\). Its marked torsion trace is

\[
\boxed{
\operatorname{tr}_{\mathrm{tor}}(\mathfrak e_b)
=\operatorname{Tr}_K(j_K^{-1}d_1)\pmod R
=-\mathcal J_n\pmod R.
}
\tag{21}
\]

For an explicit calculation, choose elementary-divisor bases with \(j=\operatorname{diag}(\varpi^{e_i})\), where \(\varpi\) is a uniformizer of \(R\). Then (21) is

\[
\sum_i\frac{(d_1)_{ii}}{\varpi^{e_i}}\pmod R.
\]

Changing a representative by \(d_1\mapsto d_1+Bj-jA\), for integral endomorphisms \(B\) of \(I_b\) and \(A\) of \(A_N\), changes the trace by \(\operatorname{Tr}B-\operatorname{Tr}A\in R\). Hence the displayed residue is intrinsic to the extension class. A splitting of the whole extension would suffice, but is stronger than required: determinant saturation asks only for the particular torsion trace (21) to vanish.

This is the remaining mark on a canonical actual-source quotient. Chain compatibility of (18), the finite freeness of \(I_b\) over \(R\), and generic holomorphic rank one do not supply an integral null-homotopy or another identity killing this torsion trace.

## The retained stress contact

The original tensor seed contains the three unscaled conformal vectors \(\omega_i\). The complete normalized source has

\[
B(\omega_i,b)=\frac{8na}{3}.
\tag{22}
\]

Their positive conformal modes therefore put

\[
\frac{8na}{3}\mathbf1\in L_b.
\]

The canonical image lattice (7) consequently retains

\[
\frac{8na}{3}A_N\subseteq I_b.
\tag{23}
\]

Thus the new primal evaluator does not imply \(I_b=A_N\). Normalizing a generator of the enlarged degree-zero lattice to have value one would change the physical vacuum normalization and erase the marked contact.

The previously established stress Fourier comparison still has Smith factors \((1,\pi,\pi^2)\), where \(\pi=\zeta_3-1\) and \(\pi^2\) is associated to three. Its \(R/3R\) residue is not removed by the derived rank-one construction. The [paired residue transport](elliptic-local-duality.md) cancels the two sides of the node-coordinate factor with tangent valuation \(3/4\), but does not turn (23) into a primitive vacuum inclusion.

## Remaining saturation statement

The primal node evaluator and generic holomorphicity now construct the canonical lattice (7), the relative source (5), the derived correspondence (18), and its finite determinant (15). These structures preserve the actual complete return and explain exactly which Ward identities survive the artificial parameter.

What remains is a holomorphic sewing or return identity forcing the marked first coefficient of (15) to be saturated relative to its constant determinant. Equivalently, the actual relative insertion class must have integral value under the marked coefficient functional (11), or its torsion trace (21) must vanish. The constructed integral primal evaluator alone does not extend that functional across the contact (22), and no such extension or norm primitive has yet been established.
