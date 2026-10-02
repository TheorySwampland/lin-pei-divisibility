# Order-nine fixed unit correction

The full [entry](../ENTRY.md) governs this continuation; the Markdown style skill is applied. This note removes the primitive defect bound from the fixed unit cases of the [primitive-sector sum theorem](order-nine-primitive-sum.md#fixed-unit-part-at-defect-three). A moving correction cancels the primitive momentum residue, while both cube insertions are integral before selection. No frozen predecessor is modified.

## Result

Let $L$ be positive definite, even, and unimodular of rank $24n$, and let

\[
g=\widehat\nu e^{2\pi i h_0},\qquad h\in K\otimes\mathbb Q,\qquad K=L^\nu,
\]

be an actual type-zero automorphism of order nine. Here $\widehat\nu$ is a standard lift and the underlying isometry $\nu$ has exact order nine. Put

\[
W=V_L^{\operatorname{orb}(g)},\qquad
\chi_\nu=\Phi_1^r\Phi_3^s\Phi_9^t,
\]

and let $d_0$ be the rank modulo three of a Gram matrix of $K$. Then

\[
\boxed{
d_0=1\quad\text{or}\quad
\bigl(d_0=2\text{ and }3h\in K^*\bigr)
\quad\Longrightarrow\quad24\mid\dim W_n.
}
\tag{1}
\]

There is no restriction on the comparison between $r$ and $s$, and no lower bound on the primitive twisted defect $D$ beyond $D\ge1$. Every actual allowed fixed rational shift satisfying the displayed condition is included. For $d_0=1$, the membership $3h\in K^*$ follows automatically. The new case relative to the primitive-sector sum theorem is $D=1$.

## Fixed unit part

Put $R=\mathbb Z_{(3)}$, write $B$ for the lattice pairing, and set $Q(x)=B(x,x)/2$. Actual odd-order lifting gives

\[
v=9h\in K.
\]

The [type-zero norm condition](order-nine-small-defect-shift.md#norm-of-the-shift) gives

\[
Q(v)+3t\equiv0\pmod9,
\qquad Q(v)\in3\mathbb Z.
\tag{2}
\]

Choose the rational orthogonal decomposition from [the fixed unit construction](order-nine-small-defect-shift.md#fixed-unit-part),

\[
K\otimes R=U_R\perp K_1,
\qquad \operatorname{rank}U_R=d:=d_0,
\qquad \det U_R\in R^\times,
\qquad B(K_1,K_1)\subset3R.
\tag{3}
\]

Let $P_U$ be its rational orthogonal projection, extended by zero on the moving space, and put $v_U=P_Uv$. If $d=1$, equations (2)–(3) give $Q(v_U)\in3R$. The nondegenerate rank-one form modulo three is anisotropic, so $v_U\in3U_R$. If $d=2$, the assumed membership $v/3=3h\in K^*$ gives the same conclusion by unimodularity of $U_R$. Thus in both cases

\[
v_U=3w,\qquad w\in U_R.
\tag{4}
\]

Equations (3)–(4) also give $B(v,K\otimes R)\subset3R$. Since $v\in K$ and the pairing is integral globally, this implies

\[
3h=v/3\in K^*.
\tag{5}
\]

The unimodular submodule $U_R$ splits orthogonally in $L\otimes R$. Consequently

\[
S_0=P_U
\tag{6}
\]

is a rational, integral over $R$, self-adjoint operator commuting with $\nu$. It is supported on the fixed space and has trace $d\in R^\times$.

## Moving correction

We use the operator already constructed in [the defect-three correction](order-nine-defect-three-correction.md#shift-independent-correction), with its sign reversed. Its construction requires exact order nine, but does not require a defect bound or a comparison between $r$ and $s$.

For completeness, the completed integral representation classification used there says that each indecomposable $\mathbb Z_3[C_9]$-lattice has primitive ninth-cyclotomic multiplicity zero or one. Since $t>0$, choose an integral commuting projection $P$ onto a summand of profile $(r_i,s_i,1)$, and symmetrize $(1-\nu)P$. The perfect lattice form makes the adjoint integral. The resulting operator is self-adjoint, commuting, and zero on $V_1$, where $V_j$ denotes the rational $\Phi_j$ constituent. Its constituent traces are $0,3s_i,6$: the trace of $\nu$ on a primitive third-root constituent is $-1$, and on a primitive ninth-root constituent it is zero.

The rational-realization argument in the cited note preserves self-adjointness, commutation, annihilation of $V_1$, and these exact trace values. They are rational linear equations, and sufficiently close rational approximation preserves integrality at three. It supplies a rational operator $A$ with

\[
A(L\otimes R)\subset L\otimes R,\qquad
A^*=A,\qquad A\nu=\nu A,\qquad A|_{V_1}=0,
\]

\[
t_3(A)=3s_i,\qquad t_9(A)=6,\qquad
\operatorname{Tr}A=3s_i+6,
\tag{7}
\]

where $t_j(T)=\operatorname{Tr}(T|_{V_j})$ is the absolute constituent trace. Put

\[
T=3A,\qquad
S=S_0-\frac{Q(w)}7T.
\tag{8}
\]

The coefficient belongs to $R$, so $S$ is rational, integral over $R$, self-adjoint, and commuting. Its restriction to the fixed space is $S_0$, and

\[
t_1(T)=0,\qquad t_3(T)=9s_i,\qquad t_9(T)=18,
\]

\[
\operatorname{Tr}S
=d-\frac{Q(w)}7(9s_i+18)
\equiv d\pmod{3R}.
\tag{9}
\]

In particular $S$ has unit trace. The corresponding Heisenberg quadratic states are invariant under $g$: commutation handles the isometry, and the torus shift acts trivially on Heisenberg states.

## Primitive residue

Equation (5) makes the six primitive momentum cosets $K^*-ah$, for $a\in(\mathbb Z/9)^\times$, equal up to sign. The ordinary theta series and every quadratic weighted theta series are therefore common to those sectors. Define

\[
\Theta=\sum_{\beta\in K^*-h}q^{Q(\beta)},\qquad
\Theta_X=\sum_{\beta\in K^*-h}q_X(\beta)q^{Q(\beta)},
\qquad q_X(x)=\tfrac12B(x,Xx).
\tag{10}
\]

Since $T$ annihilates $K\otimes\mathbb Q$, equation (8) gives $\Theta_S=\Theta_{S_0}$.

For $\beta=\lambda-h$ with $\lambda\in K^*$, its projection to $U_R\otimes\mathbb Q$ is $\lambda_U-w/3$, where $\lambda_U=P_U\lambda\in U_R$. Hence

\[
6q_{S_0}(\beta)
=6Q(\lambda_U)-2B(\lambda_U,w)+\frac23Q(w),
\]

\[
6\Theta_S\equiv\frac23Q(w)\Theta\pmod R.
\tag{11}
\]

Congruences between series are coefficientwise; fractional exponents are allowed. The factor six in (11) is the number of primitive sectors.

Let $\mathcal L(y)=\sum_{m\ge1}\sigma_1(m)y^m$ and $x=q^{1/9}$. The exact summed oscillator insertion and summed vacuum anomaly for an operator $X$ are

\[
\begin{aligned}
\mathcal E(X)
={}&6t_1(X)\mathcal L(q)
+t_3(X)\bigl(\mathcal L(x^3)-3\mathcal L(x^9)\bigr)\\
&+\frac{t_9(X)}9
\bigl(\mathcal L(x)-3\mathcal L(x^3)\bigr),
\end{aligned}
\]

\[
\mathcal D(X)=\frac{t_3(X)}3+\frac{7t_9(X)}{27}.
\tag{12}
\]

These are the [exact primitive formulas](order-nine-defect-three-correction.md#exact-primitive-residue), before multiplication by the defect. In particular,

\[
\mathcal E(S_0),\mathcal E(T),\mathcal E(S)\in R[[q^{1/9}]],
\qquad \mathcal D(S_0)=0,
\qquad \mathcal D(T)=3s_i+\frac{14}3.
\tag{13}
\]

For $T$, the only possible oscillator denominator in (12) is cleared by $t_9(T)/9=2$. Linearity, (8), and (11) now give

\[
\begin{aligned}
6\Theta_S+\mathcal D(S)\Theta
&\equiv
\left(\frac23Q(w)-\frac{Q(w)}7\frac{14}3\right)\Theta\\
&=0\pmod R.
\end{aligned}
\tag{14}
\]

The omitted constant $-3s_iQ(w)/7$ is integral over $R$.

Write $\mathcal F$ for the common oscillator product and $\rho_{\mathrm{osc}}$ for its conformal minimum. The [common primitive character formula](order-nine-primitive-sum.md#primitive-insertion-sum) says that the sum of the six ordinary inserted characters is

\[
Dq^{\rho_{\mathrm{osc}}-n}\mathcal F
\left\{6\Theta_S+
\Theta\bigl(\mathcal D(S)+\mathcal E(S)\bigr)\right\}.
\tag{15}
\]

Equations (13)–(14) make every coefficient of (15) integral over $R$, for every $D\ge1$. No divisibility of a critical uninserted coefficient is used. For an actual type-zero order-nine automorphism, the entire integer-weight part of each primitive twisted module is its canonical selected constituent. Thus the constant coefficient of (15) is the sum of the six selected critical insertion traces, with no averaging denominator.

## Cube insertion

Let $F=L^{\nu^3}$ and $\pi_F=(1+\nu^3+\nu^6)/3$. In a cube twist, indexed by $j=3$ or $6$, a momentum has the form

\[
\beta=\pi_F\lambda-jh,\qquad \lambda\in L.
\tag{16}
\]

For $S_0$, equations (4) and (6) give

\[
P_U\beta=P_U\lambda-\frac j3w\in U_R,
\qquad q_{S_0}(\beta)\in R.
\tag{17}
\]

Its nonzero oscillator insertion is supported on the fixed space and has integer frequencies. Its anomaly vanishes. Thus its cube insertion eigenvalues are integral over $R$.

For $T=3A$, the shift contributes nothing because $Ah=0$. Self-adjointness and commutation give

\[
\begin{aligned}
q_T(\beta)
&=3q_A(\pi_F\lambda)\\
&=\frac12\sum_{\ell=0}^2 B(\lambda,A\nu^{3\ell}\lambda)
\in R.
\end{aligned}
\tag{18}
\]

The cube anomaly is exactly

\[
\frac{t_9(T)}{18}=1.
\tag{19}
\]

Every eigenvalue of $A$ is integral over $R$, since $A$ preserves $L\otimes R$. Cube oscillator frequencies have denominator at most three, so multiplication of the operator by three clears that denominator. Thus every cube insertion eigenvalue for $T$ is also integral over $R$.

Both insertions preserve the canonical selected subspaces. Restricting to such a subspace retains integral eigenvalues and introduces no averaging denominator. Their selected traces, and hence the selected trace for $S=S_0-Q(w)T/7$, are integral in the relevant algebraic extension of $R$. This argument needs no lower bound on the finite cube defect, its selected multiplicity, or the cube fixed dimension.

## Conclusion

The untwisted invariant insertion trace for $S$ is integral over $R$ by the [stable integral-lattice argument](lattice-order-nine-shift-quadratic.md#untwisted-invariant-lattice). The primitive sum is integral by (15), and both selected cube traces are integral by (17)–(19). Therefore the total critical insertion trace is integral over $R$.

The [quadratic primary identity](lattice-order-nine-quadratic.md#quadratic-state-and-critical-trace) gives

\[
\operatorname{Tr}_{W_n}o(a_S)
=\frac{\operatorname{Tr}S}{24}\dim W_n.
\tag{20}
\]

The right side is rational. Intersecting the integral closure of $R$ with $\mathbb Q$ puts it in $R$ itself. Equation (9) makes $\operatorname{Tr}S$ a unit at three, so $3\mid\dim W_n$. The [established factor eight](lattice-order-nine-projection.md#primitive-inserted-trace) then proves (1).

## Review

The author, supervising literature agent, and separate saved-note reviewer passed the complete note, including every displayed equation, all dependency anchors, and the stated scope. Their reviews checked correction availability without a profile or defect restriction, exact rational realization, the factor-six momentum residue, the $14/3$ anomaly cancellation, termwise cube integrality before selection, and the final unit-trace argument. The separate reader also reread the complete frozen defect-three correction dependency. Final review status: **PASS**. The note is frozen with the all-$D\ge1$ fixed unit scope in (1). The argument is algebraic and requires no numerical certificate.
