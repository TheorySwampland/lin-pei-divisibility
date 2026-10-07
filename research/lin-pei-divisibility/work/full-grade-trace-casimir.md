# Full grade trace Casimir

Status: proved and frozen; author verification and sole independent complete root review passed. For the full homogeneous space, the trace Casimir includes divided positive Möbius corrections. The uncorrected contraction fails on an actual charge-48 lattice VOA. The corrected state has an integral local residue presentation with dual coefficients and conformal degree two. This supplies neither an integral state in the original model nor a global elliptic cycle or a torsion annihilator.

## Exact trace state

Let \(V\) satisfy the [fixed problem](../input/problem.md), with central charge \(24n\), and normalize the invariant symmetric form by \(B(\mathbf1,\mathbf1)=1\). Write \(d_n=\dim V_n\), \(T=L_{-1}\), and

\[
T^{(j)}=\frac{T^j}{j!},\qquad E^{(j)}=\frac{L_1^j}{j!}.
\]

For \(B\)-dual bases \(u_i,u^i\) of the full space \(V_n\), define

\[
\boxed{\displaystyle
\kappa_n=(-1)^n\sum_{i,j,k\ge0}(-1)^j
\bigl(E^{(k)}u_i\bigr)_{2n-j-k-3}E^{(j)}u^i.}
\tag{1}
\]

The sum is finite, is independent of the basis, and belongs to \(V_2\). It represents the complete critical trace:

\[
B(\kappa_n,x)=\operatorname{Tr}_{V_n}x_1
\qquad(x\in V_2).
\tag{2}
\]

To prove this, skew symmetry and invariant adjointness give

\[
x_1u_i=\sum_{j\ge0}(-1)^jT^{(j)}(u_i)_{j+1}x,
\qquad
\bigl((u_i)_r\bigr)^*
=(-1)^n\sum_{k\ge0}\bigl(E^{(k)}u_i\bigr)_{2n-r-k-2}.
\tag{3}
\]

Move \(T^{(j)}\) across the form as \(E^{(j)}\), then apply the second identity to \(r=j+1\). Summing \(B(x_1u_i,u^i)\) proves (2) and (1). The [established critical trace identity](../msg/weight-two-perfect-model-obstruction-2026-10-07.md#trace-identity) therefore yields

\[
\boxed{\kappa_n=\frac{d_n}{12}\omega.}
\tag{4}
\]

In contrast, the raw contraction

\[
C_n=\sum_i(u_i)_{2n-3}u^i
\tag{5}
\]

agrees with \((-1)^n\kappa_n\) when all basis states are quasiprimary, but need not do so on the full homogeneous space. Formula (1) retains its descendants.

## Actual charge 48 check

For any self-contragredient CFT-type VOA, \(L_1V_1=0\) and the orthogonal decomposition

\[
V_2=\ker L_1\oplus TV_1,
\qquad
B(Ta,Tb)=2B(a,b),
\tag{6}
\]

gives the exact identity

\[
\boxed{\kappa_2=C_2-2C_1.}
\tag{7}
\]

Here \(\kappa_2\) denotes the trace state from (1) at grade two, whether or not that grade is critical. To check the correction, choose dual bases \(a_i,a^i\) of \(V_1\), so the descendant bases are \(Ta_i,\tfrac12Ta^i\). In (1), both mixed correction sums vanish: one uses \((Ta)_0=0\), the other uses \(\sum_i(a_i)_0a^i=0\), the contraction of an antisymmetric Lie bracket with a symmetric inverse form. The double correction is \(-2\sum_i(a_i)_{-1}a^i=-2C_1\). The raw descendant contribution also vanishes because \((Ta)_1=-a_0\) and \([T,a_0]=0\).

Take the actual strongly rational holomorphic lattice VOA \(V_{\Lambda\oplus\Lambda}\), where \(\Lambda\) is the Leech lattice. Its charge is 48. The [Leech character](tmf-character-normalization.md) is

\[
Z_{V_\Lambda}=j-720=q^{-1}+24+196884q+O(q^2),
\]

so

\[
d_1=48,\qquad d_2=2\cdot196884+24^2=394344.
\tag{8}
\]

All weight-one states are Heisenberg currents. With the normalized invariant VOA form, an orthonormal lattice-current basis \(h_a\) has \(B(h_a,h_b)=-\delta_{ab}\). Consequently

\[
C_1=-\sum_{a=1}^{48}(h_a)_{-1}h_a=-2\omega.
\]

Equations (4) and (7) give

\[
\boxed{\kappa_2=32862\omega,\qquad C_2=32858\omega.}
\tag{9}
\]

This is a counterexample to the raw full-grade trace formula. Its critical dimension satisfies the requested divisibility.

## Integral coefficient module

Let \(A\subset K\) be the DVR and \(M\subset V_K\) a model from the [local coordinate construction](local-coordinate-model.md): each grade is finite free, the pairing is integral, and all modes, \(T^{(j)}\), and \(E^{(j)}\) preserve \(M\). Define the graded dual lattice

\[
M_h^\vee=\{v\in(V_K)_h:B(v,M_h)\subseteq A\},
\qquad N=\bigoplus_hM_h^\vee.
\tag{10}
\]

Invariant adjointness (3) shows that \(N\) is an \(M\)-module. Also \(E^{(j)}N\subseteq N\), since its adjoint is \(T^{(j)}\), which preserves \(M\). The integral pairing gives \(M\subseteq N\).

For an \(A\)-basis \(e_i\) of \(M_n\), its \(B\)-dual basis \(e^i\) gives the canonical tensor

\[
\mathsf c_n=\sum_i e_i\otimes e^i\in M_n\otimes_A M_n^\vee.
\tag{11}
\]

This tensor lies in \(M_n\otimes_A M_n\) exactly when \(M_n^\vee\subseteq M_n\), hence, under the integral-pairing assumption, exactly when the grade-\(n\) pairing is perfect. Equation (11) itself requires no perfectness.

For any \(M\)-module \(P\), use the two-term local residue presentation

\[
\mathcal C_1^{\mathrm{loc}}(M,P)
=\frac{M\otimes_A P\otimes_A A[z,z^{-1}]}
{\langle Ta\otimes v\otimes f+a\otimes v\otimes f'\rangle},
\qquad
\mathcal C_0^{\mathrm{loc}}(M,P)=P,
\]

\[
\partial[a\otimes v\otimes f]
=\operatorname{Res}_{z=0}f(z)Y(a,z)v
=a_mv\quad(f=z^m).
\tag{12}
\]

The translation relation is killed by formal integration by parts. This uses the residue differential and translation relation appearing in [van Ekeren–Heluani, §5.1–5.4, equations (5.1), (5.5), and (5.6)](https://arxiv.org/html/2103.06322#S5), with unrestricted Laurent polynomials and an explicit coefficient module. This local presentation is not the global elliptic complex of that source.

There is an integral element

\[
\Xi_n=(-1)^n\sum_{i,j,k\ge0}(-1)^j
\left[E^{(k)}e_i\otimes E^{(j)}e^i\otimes z^{2n-j-k-3}\right]
\in\mathcal C_1^{\mathrm{loc}}(M,N),
\tag{13}
\]

and the exact formula is

\[
\partial\Xi_n=\kappa_n\in M_2^\vee.
\tag{14}
\]

Thus the corrected state is a local residue boundary with dual coefficients. This calculation does not place it in \(M_2\). Passing to \(P=N/M\), the image of (13) has boundary \(t_n=[\kappa_n]\). It is not a degree-one cycle when \(t_n\ne0\). Moreover, unrestricted local exactness contains no torsion information: \(\partial[\mathbf1\otimes v\otimes z^{-1}]=v\) for every coefficient \(v\).

## Euler degree and global scope

The Euler operator compatible with (12) is

\[
\mathcal E_0=L_0,\qquad
\mathcal E_1=L_0\otimes1+1\otimes L_0-z\partial_z-1.
\tag{15}
\]

The commutator \([L_0,Y(a,z)]=Y(L_0a,z)+z\partial_zY(a,z)\), followed by integration by parts, gives \(\mathcal E_0\partial=\partial\mathcal E_1\). The translation quotient is homogeneous for this operator. For homogeneous \(a,v\), its degree is

\[
\deg(a\otimes v\otimes z^m)=\operatorname{wt}(a)+\operatorname{wt}(v)-m-1.
\tag{16}
\]

Every term of (13) therefore has degree

\[
(n-k)+(n-j)-(2n-j-k-3)-1=2.
\tag{17}
\]

Counting only the original first input as having weight \(n\) omits the second input and coordinate contribution and does not commute with the residue map. Hence this local construction supplies no Euler homotopy acting by \(n\) on the trace torsion. No homotopy acting by two is asserted either.

The global elliptic complex in the cited source restricts the coefficient functions to elliptic functions with prescribed poles; arbitrary Laurent monomials are not available there. Replacing the functions in (13) requires additional terms and a separate global cycle calculation. Equations (13)–(17) make no claim about such a lift, an integral cyclic comparison, isotropy of a discriminant pairing, or annihilation of \(t_n\).

## Review

Author verification passed. The sole independent complete root review checked the skew-symmetry and adjoint signs, both mixed corrections and the double correction at grade two, the actual Leech-square example, the coevaluation criterion, the local residue presentation and Euler degree, and the primary source's §5.1–5.4, equations (5.1), (5.5), and (5.6). The complete review passed without correction. The result is frozen with the local and global scope stated above.
