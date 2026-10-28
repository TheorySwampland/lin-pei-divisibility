# The actual source of the dyadic Jacobi parity

For odd \(n\), the complete selected order-four Jacobi moment has one remaining parity: the dimension of an actual negative eigenspace in a holomorphic permutation orbifold. Its local collision state is explicit, including every current-pair term. Under the weaker genus-two integrality premise, half that dimension has exactly the marked quadratic value of the original complete trace state. These statements identify the source and its integer contact; they do not prove the remaining parity vanishes.

A possible proof by an order-four isometric square root of the quantum involution is too strong globally. A supplied actual VOA, tensored with the Monster VOA, gives an odd-dimensional negative space in weight two and excludes such a root, even though its original Lin–Pei assertion holds. This is an obstruction to that intermediate mechanism, not a counterexample to the target. All new deductions below are author arguments awaiting independent review.

## The actual parity carrier

Let \(V\) be a strongly rational holomorphic complex VOA of central charge \(24n\), with \(n\) odd. Put

\[
f=Z_V,\qquad D=\dim V_n,\qquad
A=V^{\otimes4},\qquad g=(1234),\qquad U=A^{\langle g\rangle}.
\tag{1}
\]

Retain the type-zero labels \((a,j)\in(\mathbb Z/4)^2\) and the actual holomorphic extension

\[
B=\bigoplus_{x\in H}U_x,
\qquad H=\{(0,0),(0,2),(2,0),(2,2)\}.
\tag{2}
\]

This is the \(\langle g^2\rangle\)-orbifold endpoint constructed in [the twisted-fusion calculation](twist-associative-order.md#order-four-holonomy-and-half-period-descent). It has central charge \(96n\) and character

\[
f_H=Z_B=\frac12\left(f^4+f(2\tau)^2+
f(\tau/2)^2+f((\tau+1)/2)^2\right).
\tag{3}
\]

The character of the extension grading

\[
\chi|_{U_{(a,j)}}=(-1)^{(a+j)/2}I
\tag{4}
\]

is an actual involutive VOA automorphism of \(B\). It is multiplicative because \(H\) is the simple-current grading group. Its negative space is

\[
B^-=U_{(0,2)}\oplus U_{(2,0)}.
\tag{5}
\]

Fourier transforming the electric labels, with the same normalization as (2), gives its twining character

\[
\boxed{Z_{B,\chi}(\tau)=f(4\tau)-f(\tau+\tfrac12).}
\tag{6}
\]

Both terms have constant coefficient \(D\). Set

\[
C=\dim B_{4n}=\operatorname{CT}f_H,
\qquad E=(B^-)_{4n}.
\]

The \(+1\) and \(-1\) eigenmultiplicities of \(\chi\) on \(B_{4n}\) are therefore equal. Consequently

\[
\boxed{L_n:=\dim E=\frac C2\in\mathbb Z.}
\tag{7}
\]

This is a genuine dimension statement about the actual orbifold, not a claim that the individual twisted OPE return operators are projectors.

The character-polynomial congruence applied to (3) yields

\[
C=\frac{\operatorname{CT}f^4+3\operatorname{CT}f^2}{2}
\equiv\frac{D^4+3D^2}{2}\pmod4.
\tag{8}
\]

The residue on the right is two when \(4\nmid D\), and zero when \(4\mid D\). Thus

\[
\boxed{L_n\text{ is even}\quad\Longleftrightarrow\quad4\mid D.}
\tag{9}
\]

This is exactly the dyadic target for odd \(n\).

## The complete return is retained

Let \(\Psi_H\) be the actual order-four scalar refinement with separation doubled, index \(15n\), and collision (3). Write its Jacobi coefficients as \(c_H(a,r)\). The [complete collection](dyadic-jacobi-collection.md) proves

\[
\sum_{\substack{r\in\mathbb Z\\r\ \mathrm{odd}}}c_H(0,r)
=L_n.
\tag{10}
\]

It also supplies the exact finite source

\[
L_n=\sum_{w=0}^{4n}\sum_{J=0}^{8n-1}
K_{w,J}\mathcal R_{w,J},
\tag{11}
\]

\[
\mathcal R_{w,J}
=\sum_{x\in\{(0,2),(2,0)\}}
\operatorname{Tr}_{U_x[w]}
\left(v_{\nu+J-w-1/2}u_{w-J-3/2}\right),
\qquad \nu=\frac{15n}{2}.
\tag{12}
\]

The coefficient \(K_{w,J}\) is the full prime-form and partial-binomial coefficient in [equation (9) of that note](dyadic-jacobi-collection.md#the-complete-finite-odd-return). No extreme-coefficient approximation is made. In particular, every intermediate \(V_{4J+2}\), every descendant through seed grade \(32n-2\), the original pairings, and both original normalized intertwiner maps remain. Equation (7) is the result of collecting this complete source; it is not substituted into the summands of (11).

Put \(f_H=q^{-4n}\sum b_mq^m\) and

\[
S_H=\sum_{s=1}^{4n}\sigma_1(s)b_{4n-s}\in\mathbb Z.
\]

The complete weighted polar moment is

\[
\boxed{
\mathcal M_n:=\sum_{r>0}r^2c_H(0,r)
=\frac{5n}{2}L_n-30nS_H
\equiv\frac{L_n}{2}\pmod{\mathbb Z}.}
\tag{13}
\]

The last congruence uses odd \(n\). Its integer contact is exactly
\(\frac{5n-1}{2}L_n-30nS_H\). Thus coefficientwise integrality of the charged slice is stronger than the required arithmetic. Only the parity of the collected integer (11) remains.

## The collision state is explicit

Use the opposite twist vectors \(u,v\), of conformal weight \(h=15n/4\), with the fixed paired normalization giving vacuum coefficient one. Define the actual collision states

\[
a_k=v_{2h-k-1}u\in U_k,\qquad a_0=\mathbf1.
\tag{14}
\]

The collection note proves, keeping its radial coordinate and every prime-form contact,

\[
\eta=a_2-\frac12L_{-1}a_1,
\qquad
\mathcal M_n=4\operatorname{Tr}_{B_{4n}}o(\eta)-30nS_H.
\tag{15}
\]

For these particular permutation ground fields, the state can be evaluated completely. Normalize the original current form by

\[
\kappa(x,y)\mathbf1=x_1y,
\qquad \kappa=-B_V|_{V_1}.
\]

For \(\kappa\)-dual bases \(e_a,e^a\) of \(V_1\), and distinct sheets \(j,k\in\mathbb Z/4\), put

\[
\Omega_{jk}=\sum_a e_a^{(j)}(e^a)^{(k)}
\in V_1^{(j)}\otimes V_1^{(k)}\subset A_2.
\tag{16}
\]

This is the original current coevaluation; it is not replaced by a perfect integral one. It is symmetric in \(j,k\). Let

\[
\Omega_{\mathrm{adj}}=
\Omega_{01}+\Omega_{12}+\Omega_{23}+\Omega_{30},
\qquad
\Omega_{\mathrm{opp}}=\Omega_{02}+\Omega_{13}.
\]

Then

\[
\boxed{
a_1=0,\qquad
\eta=a_2=
\frac{5\omega_B-2\Omega_{\mathrm{adj}}-\Omega_{\mathrm{opp}}}{64}.}
\tag{17}
\]

Here \(\omega_B=\sum_j\omega_V^{(j)}\). If there are no currents, the two \(\Omega\) terms are zero.

**Derivation.** In the canonical order-four twisted module, the cover is \(z=t^4\). The four sheets above \(z=1\) have coordinates \(1,i,-1,-i\), and a current acquires the Jacobian \(dt/dz=t/4\). Its one-point vacuum function vanishes. Every state in \(U_1\) is the diagonal sum of a seed current, so the ground-field functional vanishes on \(U_1\). Opposite-pair invariance and the nondegenerate form on \(U_1\) give \(a_1=0\).

For two currents on distinct sheets the twisted ground matrix element is

\[
\frac{t_jt_k}{16(t_j-t_k)^2}\kappa(x,y)
=\begin{cases}
-\kappa(x,y)/32,&j,k\text{ adjacent},\\
-\kappa(x,y)/64,&j,k\text{ opposite}.
\end{cases}
\tag{18}
\]

The original tensor-product pairing satisfies
\(B_A(\Omega_{jk},x^{(j)}y^{(k)})=\kappa(x,y)\): both weight-one pairings contribute their minus sign. Hence (18) gives the two current terms in (17).

For a state supported on one sheet, the vacuum expectation of its transformed primary part vanishes. The only scalar contribution in weight two is its conformal component. The Schwarzian of \(t=z^{1/4}\) is \(15/(32z^2)\). Thus the single-sheet stress expectation is \((24n/12)\cdot15/32=15n/16\). Since \(B_V(\omega_V,\omega_V)=12n\), its representing state is \(5\omega_V/64\). Summing over the sheets gives the first term in (17). The decomposition of \(A_2\) into the single-sheet \(V_2\) spaces and the two-sheet current spaces is exhaustive and orthogonal. This proves the state identity.

Every cross-current state \(\Omega_{jk}\) is Virasoro-primary for the diagonal conformal vector: positive Virasoro modes act separately on its two primary weight-one inputs. The complete critical trace-state identity for \(B\) therefore kills these terms in degree \(4n\). Formula (17) gives

\[
\operatorname{Tr}_{B_{4n}}o(\eta)
=\frac5{64}(4n)C=\frac{5nC}{16},
\tag{19}
\]

which recovers (13) from the literal collision source. The current terms have not been omitted before this actual trace identity is applied.

For a current-free input, (17) is the literal equality \(\eta=5\omega_B/64\). No graded mode-closed lattice with finite free grades can contain that state at a prime above two: its zero mode would act by \(10/64\) on the nonzero weight-two lattice and by \(15/64\) on the nonzero weight-three lattice. This is the same conformal-line saturation argument as in [the discriminant construction](discriminant-quadratic.md#the-conformal-line-is-saturated). Consequently universal integrality of all normalized opposite-twist jets is not an available substitute for the parity of (11).

## Comparison with the marked quadratic value

Use the eligible arithmetic representative and the global even grade-two seed provided by [the discriminant construction](discriminant-quadratic.md#source-and-model). Its actual complete trace state is

\[
\tau=\frac D{12}\omega_V,\qquad
t=[\tau]\in M^\#/M,
\qquad
nq(t)=\frac{n^2D^2}{24}\bmod R.
\tag{20}
\]

These data concern the original character; neither the larger orbifold parameter \(4n\) nor its conformal vector is substituted in (20). Equality of characters transfers the scalar \(L_n\) to this arithmetic representative. It does not identify the full OPE tensor of that representative with the original complex VOA.

Assume the weaker selected genus-two scalar is integral:

\[
\mathcal T_2=\frac{nD^2}{12}\in\mathbb Z.
\tag{21}
\]

For odd \(n\), this implies \(D\) is even and \(3\mid nD\). Write

\[
\operatorname{CT}f^4=D^4+24\alpha,
\qquad
\operatorname{CT}f^2=D^2+24\gamma,
\qquad \alpha,\gamma\in\mathbb Z.
\]

Then the exact difference is

\[
\boxed{
\frac{L_n}{2}-\frac{n^2D^2}{24}
=\frac{3D^4+(9-n^2)D^2}{24}
+3\alpha+9\gamma\in\mathbb Z.}
\tag{22}
\]

For divisibility by eight in the first numerator, put \(D=2d\); its numerator becomes \(4d^2(12d^2+9-n^2)\), and the parenthesis is even because \(n\) is odd. Divisibility by three follows from \(3\mid nD\): either \(3\mid D\), or \(3\mid n\) makes the parenthesis \(3D^2+9-n^2\) divisible by three. This proves the integer assertion. The same dyadic proof works over a DVR above two when only the local premise \(\mathcal T_2\in R\) is given.

Combining (13), (20), and (22) gives the complete marked comparison

\[
\boxed{[\mathcal M_n]=[L_n/2]=nq(t)\quad\text{in }K/R.}
\tag{23}
\]

This is an equality of actual selected scalar evaluations with an explicit integer contact. It is not a constructed morphism from the critical negative eigenspace to the grade-two discriminant module. The missing vanishing remains \(L_n\equiv0\pmod2\), or equivalently \(nq(t)=0\) under (21).

## A global order-four root is too strong

An isometric square root of \(\chi\) would be sufficient. Suppose a grading-preserving complex-linear isometry \(J\) of \(B\) obeyed \(J^2=\chi\). On every negative eigenspace of \(\chi\), its eigenvalues would be \(i\) and \(-i\). The symmetric invariant form vanishes on each of those eigenspaces paired with itself, since \(i^2=(-i)^2=-1\), and pairs them nondegenerately with each other. Their dimensions would therefore be equal. In particular \(\dim E=L_n\) would be even.

The usual permutation normalizer cannot supply this root. It is the dihedral group \(N_{S_4}(\langle g\rangle)\). Every element has square \(1\) or \(g^2\), both acting as \(+1\) on the actual electric module \(U_{(0,2)}\). A lift to (2) can differ on this order-two electric summand only by a scalar whose square is one, because its product with itself is fixed in \(U\). Thus the square of any such lift still acts as \(+1\) on \(U_{(0,2)}\), while \(\chi\) acts as \(-1\). This summand has a nonzero vector at weight \(4n\), obtained by an alternating four-sheet sum of a nonzero vacuum Virasoro descendant in \(V_{4n}\). Hence the normalizer lifts cannot have the required square.

There is a stronger actual obstruction to a global root, including roots that do not come from that normalizer. If \(V_1=0\), the magnetic \(g^2\)-twisted sectors have lowest weight \(3n>2\). At weight two, therefore,

\[
B_2=(A^{\langle g^2\rangle})_2
\simeq V_2\oplus V_2,
\qquad
(B^-)_2\simeq V_2.
\tag{24}
\]

The two copies are the sums over the sheet pairs \(\{1,3\}\) and \(\{2,4\}\); \(\chi\) exchanges them in this untwisted sector. A global isometric root would force \(\dim V_2\) to be even.

The supplied research record [*A holomorphic VOA with one-dimensional weight two*, Result (1) and construction (14)](../../lin-pei-divisibility/work/one-dimensional-weight-two-voa.md#result), pinned by the input chain at repository commit `adaae4f7dae63e75d0921576afbdae399a83a47b`, asserts an actual strongly rational holomorphic complex VOA \(W\) with

\[
c_W=24\cdot2^{10414},\qquad W_1=0,
\qquad W_2=\mathbb C\omega_W.
\tag{25}
\]

That source records the finite extension and solvable-orbifold construction as proved and independently reviewed. It is used here as the supplied research result in its stated scope; no unitarity claim about \(W\), independent audit, or new existence proof is added.

Take \(V=W\otimes V^\natural\), using the Monster VOA with \((V^\natural)_1=0\), \(\dim(V^\natural)_2=196884\), and character \(j-744\), as recorded in [the supplied modular note](../../lin-pei-divisibility/work/modular-route.md#variant-with-no-weight-one-state). Tensor products preserve the target VOA hypotheses. This gives

\[
n=2^{10414}+1\text{ odd},\qquad
V_1=0,\qquad \dim V_2=196885\text{ odd}.
\tag{26}
\]

Equation (24) then excludes every grading-preserving isometric square root of \(\chi\) on the associated \(B\), including every VOA-automorphism square root. Nevertheless this \(V\) satisfies Lin–Pei: its character has the factor \(j-744\), so its polynomial constant at \(j=0\) is divisible by 24, and the inherited constant-term congruence gives \(24\mid D\). Thus the global-root premise is strictly stronger than the desired arithmetic.

This single example is used only to reject a proposed universal mechanism. It does not reject a special operation defined on the critical negative space alone. Producing a nondegenerate alternating form or an isometric square root of \(-I\) on that space would itself require a new actual source construction; its existence is equivalent to the remaining parity and is not supplied by the symmetric invariant form.

## Remaining source relation

The complete weighted calculation now has three compatible descriptions: the finite odd OPE return (11), the literal collision state (17), and the critical negative-sector dimension (7). Under (21), their half-integral residue is the marked quadratic evaluation (23). Every normalization and original pairing is retained.

The local collision Ward identity cancels the higher product data in this one weighted scalar, but does not establish the additional factor of two. Integrality of every normalized twisted OPE state in a mode-closed conformal seed is false in the current-free branch by (17), and a universal global order-four root is false by (25)–(26). These obstructions do not assert nonintegrality of the individual charged Jacobi coefficients. A successful continuation must supply an actual relation on the complete collected return or on its critical parity carrier, rather than either stronger substitute.
