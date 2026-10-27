# Fused state commutant on the pairing layer

Author derivation, 2026-10-27, from synchronized commit \(\mathtt{de5b177}\). The [entry](../ENTRY.md) and current next step were read in full. This note supplies an actual state-product constraint for the [joint root flux](layer-joint-flux.md), rather than another scalar Ward substitution.

For two integral quasiprimary weight-two states, the symmetrized weight-four fusion commutes with the first ordinary root. Subtracting twice the symmetrized weight-two product gives a commutant for the second ordinary root. The states have the original pairing depth \(e\), with no additive gain. Their critical product trace is a perfect form on the exact-depth quasiprimary quotient. The [finite quadratic transfer](layer-quadratic-transfer.md) and the [divided-root two-state calculation](layer-two-state-return.md) retain the intervening state-mode returns; they do not turn this quotient into a representation of the full critical operator algebra.

## Setting and current

Use the supplied integral order \(M\) over the DVR \(R\), the invariant pairing \(B\), the pairing filtration and its actual layers
\[
F^t=M\cap\pi^tM^\#,\qquad
G_t=F^t/(F^{t+1}+\pi F^{t-1}),\qquad
e=v_\pi(3).
\tag{1}
\]
Retain the hypothetical ternary failure \(3\nmid nD\), with \(c=24n\) and \(D=\dim V_n\). The [original trace comparison](layer-original-trace-comparison.md) gives
\[
M_2\subseteq F^e,\qquad
(F^i)_jF^l\subseteq F^{\max(i,l)},\qquad
D=\sum_{t\ge e}\dim(G_t)_n.
\tag{2}
\]
The last equation is an integer identity, not merely a residue-field trace.

Write
\[
T=L_{-1},\qquad E=L_1,\qquad
U=L_2,\qquad F=L_{-2},\qquad H=L_0.
\]
No assumption \(V_1=0\) is made. For \(a\in M_2\), set
\[
p(a)=a-\tfrac12TEa,\qquad v=Ea.
\tag{3}
\]
Invariance gives \(Ev=0\), and \(ETv=2v\), so \(p\) is an integral self-adjoint projection onto
\[
A_R=\ker(E:M_2\longrightarrow M_1).
\tag{4}
\]
Thus \(M_2=A_R\mathbin{\perp}TM_1\). Its zero-mode decomposition is
\[
a_1=p(a)_1-\tfrac12v_0.
\tag{5}
\]
The quasiprimary zero mode is self-adjoint, whereas \(v_0\) is skew-adjoint and commutes with every Virasoro mode and its supplied integral distributions.

For a self-adjoint insertion \(Z\), the trace of \(Z\) times a symmetrized product of one quasiprimary zero mode and one current zero mode is zero. Therefore the symmetric two-insertion trace is
\[
\begin{aligned}
\operatorname{Tr}\!\left(Z(a_1\circ b_1)\right)
={}&\operatorname{Tr}\!\left(Z(p(a)_1\circ p(b)_1)\right)\\
&+\tfrac14\operatorname{Tr}\!\left(Z((Ea)_0\circ(Eb)_0)\right),
\qquad X\circ Y=\tfrac12(XY+YX).
\end{aligned}
\tag{6}
\]
The last term need not vanish. For nonsymmetric operator products the full expansion of (5), including its mixed terms, remains. Consequently projecting the inputs in the argument below is compatible with the full class only when these current terms are retained.

## Actual fusion

For the rest of this section take \(a,b\in A_R\), and define actual integral states
\[
s=\tfrac12(a_1b+b_1a),\qquad
w=\tfrac12(a_{-1}b+b_{-1}a),
\tag{7}
\]
of weights two and four. Put
\[
\lambda_a=B(\omega,a),\qquad
\lambda_b=B(\omega,b),\qquad
\mu=B(a,b).
\]
All three scalars belong to \(3R\), by (2).

Skew symmetry and quasiprimary covariance give
\[
a_2b=-b_2a,\qquad
s=a_1b-\tfrac12T(a_2b)=p(a_1b),\qquad
Es=0,\qquad
a_0b+b_0a=Ts.
\tag{8}
\]
The positive Virasoro modes of \(w\) are exactly
\[
\boxed{
\begin{aligned}
Ew&=\tfrac32Ts,\\
L_2w&=4s+\lambda_ab+\lambda_ba,\\
L_3w&=0,\\
L_4w&=6\mu\mathbf1,\\
L_mw&=0\qquad(m\ge5).
\end{aligned}}
\tag{9}
\]
For example, \([E,a_{-1}]=3a_0\) yields the first line after (8), and
\([L_2,a_{-1}]=4a_1+\lambda_a I\) yields the second. Thus (9) uses the actual state product, including its central terms.

Set \(W=o(w)=w_3\) and \(S=o(s)=s_1\). The general Virasoro commutator and (9) give, for every \(m\in\mathbb Z\),
\[
\begin{aligned}
[L_m,W]={}&3m\,w_{m+3}\\
&+\left(4\binom{m+1}{3}
-\tfrac32(m+2)\binom{m+1}{2}\right)s_{m+1}\\
&+\binom{m+1}{3}
\left(\lambda_ab_{m+1}+\lambda_ba_{m+1}\right).
\end{aligned}
\tag{10}
\]
The possible vacuum term from \(L_4w\) is zero: its vacuum mode could contribute only at \(m=0\), where its binomial coefficient is zero. Generalized binomial coefficients in (10) cover negative \(m\).

After reduction on any actual layer, (10) becomes
\[
\boxed{[L_m,\bar W]=\binom{m+1}{3}s_{m+1}.}
\tag{11}
\]
In particular,
\[
[E,\bar W]=[T,\bar W]=[H,\bar W]=0.
\tag{12}
\]
On the other hand, quasiprimary covariance gives \([L_m,S]=m\,s_{m+1}\). Hence the corrected fusion
\[
\boxed{Y=W-2S}
\tag{13}
\]
satisfies
\[
\boxed{[U,\bar Y]=[F,\bar Y]=[H,\bar Y]=0.}
\tag{14}
\]
Thus \(\bar W\) commutes with the first-root Casimir and projector, while \(\bar Y\) commutes with the second-root Casimir and projector. Equations (12) and (14) are coupled constraints on an actual common state product.

These are ordinary-root statements. They do not imply commutation with every divided coordinate. Indeed, the supplied first divided operators satisfy
\[
\boxed{
[E^3/3,\bar W]=2w_6,\qquad
[T^3/3,\bar W]=w_0.
}
\tag{15}
\]
For the first formula, write \([E,W]=3(w_4-\tfrac32s_2)\); its second iterated commutator after cancellation is \(2w_6-9s_4\). For the second,
\[
[T^3/3,W]=-3w_2T^2+6w_1T-2w_0.
\]
The surviving terms in (15) are actual fused-state modes and have not been set to zero.

## Finite return behind the commutant

Let \(A_r=a_{r+1}\), \(B_r=b_{r+1}\), and define
\[
J=A_0\circ B_0,\qquad
D_r=A_{-r}B_r+B_{-r}A_r\quad(r\ge1).
\]
Normal ordering gives the exact operator identity
\[
\boxed{W=J+S+\sum_{r\ge1}D_r.}
\tag{16}
\]
On old grade \(h\), this sum is finite: every \(D_r\) factors through the actual grade \(h-r\), and terms with \(r>h\) vanish. This proves that (12) is a constraint on the two-insertion product together with its retained lower-grade returns, not a claim that \(J\) alone commutes with the first root. Likewise (14) controls
\[
Y=J-S+\sum_{r\ge1}D_r.
\tag{17}
\]

The [companion divided-root calculation](layer-two-state-return.md#actual-quadratic-root-commutant) constructs the actual invariant
\[
\begin{aligned}
K={}&(A_0+\lambda_a/4)\circ(B_0+\lambda_b/4)\\
&-\tfrac12(A_2\circ B_{-2}+A_{-2}\circ B_2).
\end{aligned}
\tag{18}
\]
It commutes with \(U,F,H\) and their supplied divided distributions before reduction. Its comparison with the fused state is
\[
\begin{aligned}
K={}&Y-\sum_{r\ge1}D_r-\tfrac12D_2
+\tfrac{\lambda_a}{4}B_0+\tfrac{\lambda_b}{4}A_0\\
&+\left(\tfrac{\lambda_a\lambda_b}{16}-\tfrac{\mu}{2}\right)I.
\end{aligned}
\tag{19}
\]
In particular,
\[
\boxed{\bar K=\bar Y-\sum_{\substack{r\ge1\\r\ne2}}\bar D_r.}
\tag{20}
\]
The disappearance of \(r=2\) follows from the coefficient \(1+\tfrac12=\tfrac32\); it is not removal of a return by an assumed vanishing. Formula (19) follows from (16) and
\[
[A_2,B_{-2}]-[A_{-2},B_2]=4S+2\mu I.
\]
The symmetrized current terms cancel in this last commutator. These equations exhibit the actual state-product content of the second-root invariant.

All states in (7) lie in \(F^e\), and every word displayed in (16)–(20) has the original trace comparison after reduction. Before reduction the scalar terms in (19) can multiply the uninserted character. They do not justify discarding its low-depth term \(\ell(q^3)\); those terms disappear in the displayed reduction because their scalar coefficients belong to \(3R\).

## Sharp state depth

The maximum-depth bound in (2), together with the filtration-preserving projection \(p\), proves only
\[
s,w\in F^e.
\tag{21}
\]
It does not give \(s,w\in F^{2e}\), or even \(F^{e+1}\).

There is a universal sharp witness inside the actual conformal subalgebra. Take \(a=b=\omega\). Then
\[
s=2\omega,\qquad w=L_{-2}^{\,2}\mathbf1,
\]
and
\[
B(\omega,\omega)=12n,\qquad
B(w,w)=(c+8)\,12n.
\tag{22}
\]
Since \(n\) and \(c+8=24n+8\) are units at three, both states have exact depth \(e\). Thus symmetrized fusion gives no automatic additional pairing valuation, even before other state components are considered.

## Critical product trace

The original critical Casimir identity is
\[
\operatorname{Tr}_{V_n}(x_1)=\frac D{12}B(\omega,x)
\qquad(x\in V_2).
\tag{23}
\]
For arbitrary \(a,b\in M_2\), the adjoint formula and skew symmetry give
\[
a_1^\dagger\omega=2a-TEa.
\]
Consequently,
\[
\boxed{
\begin{aligned}
\operatorname{Tr}_{V_n}o(a_1b)
&=\frac D{12}\left(2B(a,b)-B(Ea,Eb)\right)\\
&=\frac D6 B(p(a),p(b)).
\end{aligned}}
\tag{24}
\]
For quasiprimary inputs this is \(D B(a,b)/6\). It evaluates the zero mode of the actual product state; it is different from \(\operatorname{Tr}_{V_n}(a_1b_1)\). For those quasiprimary inputs, (16) relates the two traces through the fused state and lower returns. General inputs retain (5)–(6); in particular (24) does not discard the current-current term.

There is an intrinsic exact-depth interpretation. Write
\[
3=\varepsilon\pi^e,\qquad \varepsilon\in R^\times,
\]
and form
\[
A_e=A_R/(A_R\cap F^{e+1}).
\tag{25}
\]
Because \(M_2\subseteq F^e\), one has \(\pi M_2\subseteq F^{e+1}\), so (25) is precisely the \(p\)-summand of \((G_e)_2\). The perfect layer pairing restricts to the perfect form
\[
\beta_e(\bar a,\bar b)=\overline{\pi^{-e}B(a,b)}
\quad(a,b\in A_R).
\tag{26}
\]
The actual product
\[
a*b=p(a_1b)
\]
is commutative, has unit \(\omega/2\), and preserves \(A_R\cap F^{e+1}\) as an ideal by the maximum-depth bound. It therefore descends to \(A_e\). Its form (26) is invariant:
\[
\beta_e(x*y,z)=\beta_e(x,y*z).
\]
No associativity is asserted.

The functional
\[
t(\bar a)=\overline{\operatorname{Tr}_{V_n}(a_1)}
\]
is well-defined on (25) by (23). Equation (24) gives
\[
\boxed{
t(x*y)=\frac{\bar D}{2\bar\varepsilon}\,\beta_e(x,y).
}
\tag{27}
\]
Thus the critical product trace is nondegenerate on this finite algebra under the hypothetical failure. Its unit has
\[
t(\omega/2)=\overline{nD/2}.
\]
This is an actual state-product condition with the original critical normalization.

The quotient in (25) does not dispose of the critical operator problem. A state in \(F^{e+1}\) annihilates \(G_e\), but may act nontrivially on higher \(G_t\). Even on \(G_e\), zero modes do not preserve the product \(x*y\): equation (16) retains the lower returns. Thus neither (27) nor its nondegeneracy identifies the full critical operator family with a representation of this finite nonassociative algebra.

## Remaining arithmetic step

The new data are the coupled ordinary-root commutants (12)–(14), their actual divided obstruction (15), the finite lower-return comparison (20), and the exact product-trace form (27). The [quadratic transfer](layer-quadratic-transfer.md) uses the first-root commutant to retain the regular product correction and both cross-block state-mode products. The [divided-root calculation](layer-two-state-return.md#reduced-product-source) applies the second-root invariant to the complete original two-state covariance.

These constraints preserve all \(V_1\) contributions through (5)–(6), the uninserted low-depth term, the full critical Casimir, and the integer rank in (2). A relation annihilating the remaining combined return at its required arithmetic normalization has not been proved. The universal divisibility statement remains unresolved.
