# Extraspecial Spin and quotient-anomaly gate

This bounded calculation concerns

\[
E=(Q_8\times Q_8)/\langle(-1,-1)\rangle,
\qquad R=\mathbb H,
\qquad [a,b]x=axb^{-1},
\]

with $k=12n$ copies of $R$, for positive integral $n$. The real rank is $4k=48n$, the fermionic central charge is $2k=24n$, and $t=[-1,1]=[1,-1]$ acts as real parity. We determine actual normalized Spin lifts and the full anomaly of their positive-GSO quotient actions. No spectral comparison, orbifold extension, or choice of String trivialization is asserted.

## Result

The representation has exactly sixteen Spin lifts, all sending $t$ to the positive volume element. They are indexed by $\ell\in\operatorname{Hom}(A,C_2)$, where

\[
A=E/\langle t\rangle\cong C_2^4.
\]

Each gives a faithful actual action of $A$ on $V_{D_{24n}^+}$. All sixteen have the same String obstruction, which vanishes exactly when $n$ is even. The full bosonic anomaly vanishes exactly when $n$ is even and $\ell=0$, with zero denoting the canonical Spin lift described below. In particular, there is no additional anomaly invisible on all cyclic subgroups of this rank-four elementary abelian quotient.

## Actual Spin lift

The standard $\operatorname{Spin}(4)=\operatorname{Sp}(1)\times\operatorname{Sp}(1)$ action on one quaternion block gives the left-right action above. Its diagonal embedding into the Spin group of $k$ orthogonal blocks sends the element $(-1,-1)$ to $(-1)^k$. Since $k=12n$ is even, the map descends to a homomorphism

\[
\widehat\rho_0:E\longrightarrow\operatorname{Spin}(4k).
\]

In fact, the same construction descends from $\operatorname{Spin}(4)$ to the connected group $SO(4)$, and the lift on that connected group is unique. Its restriction is the canonical lift above. Each block sends $[-1,1]$ to a fixed sign times its oriented volume element. The same sign occurs in all blocks; its $k$th power is positive. Thus

\[
\widehat\rho_0(t)=\omega_{4k}.
\]

Any other lift is $\widehat\rho_\ell(g)=(-1)^{\ell(\bar g)}\widehat\rho_0(g)$. The commutator subgroup is $[E,E]=\langle t\rangle$, so every character kills $t$, and there are exactly $|A^*|=16$ such lifts. All are parity-normalized. Since the original $E\to SO(4k)$ representation is faithful, each lifted map is faithful as well.

In the positive parity bosonization,

\[
V=F_{\mathrm{even}}\oplus S^+\cong V_{D_{2k}^+},
\]

the volume element acts trivially, whereas the scalar $-1$ in the Spin group is the quantum involution $\tau$, acting as $+1$ on $F_{\mathrm{even}}$ and $-1$ on $S^+$. The kernel of this Spin action is $\{1,\omega_{4k}\}$. Hence each $\widehat\rho_\ell$ induces a faithful actual quotient action $q_\ell:A\to\operatorname{Aut}(V)$, with

\[
q_\ell(v)=\tau^{\ell(v)}q_0(v).
\]

## String obstruction

Put $W=R\otimes_{\mathbb R}\mathbb C$. It has complex rank four and trivial determinant, and its underlying real representation is $R\oplus R$ with the product orientation. The special-unitary Spin lift therefore gives the exact integral formula

\[
\lambda(2R)=-c_2(W)=p_1(R),
\qquad
\lambda(kR)=\frac{k}{2}p_1(R)=6n\,p_1(R).
\]

This argument does not divide an integral torsion class by two. The connected $SO(4)$ action identifies the lift obtained by pairing blocks with the canonical diagonal lift.

There is a direct bound on the order of $p_1(R)$. The standard left-right action on the two three-dimensional summands of $\Lambda^2R$ gives

\[
\Lambda^2R\cong\operatorname{Ad}_L\oplus\operatorname{Ad}_R.
\]

Each adjoint summand factors through one $Q_8/\{\pm1\}\cong C_2^2$ and is the sum of its three nontrivial real sign characters. Its first Pontryagin class is consequently killed by two. On the other hand, the integral Chern-root identity for the determinant-one rank-four bundle $W$ gives

\[
c_2(\Lambda^2W)=2c_2(W),
\qquad
p_1(\Lambda^2R)=2p_1(R).
\]

It follows that $4p_1(R)=0$ in $H^4(BE;\mathbb Z)$. On the left quaternion subgroup, $W$ restricts to two copies of the defining complex representation $U$, so $p_1(R)$ restricts to $-2c_2(U)$. The frozen quaternion calculation gives $c_2(U)$ exact order eight. Therefore $p_1(R)$ has exact order four, and

\[
\lambda(kR)=0\quad\Longleftrightarrow\quad n\equiv0\pmod2.
\]

Changing a Spin lift by a character preserves this conclusion globally. For the multiplication map $\mu:\operatorname{Spin}(4k)\times C_2\to\operatorname{Spin}(4k)$, the degree-four Künneth decomposition has no mixed term because $B\operatorname{Spin}(4k)$ is 3-connected. On the central $C_2$, the class $\lambda$ vanishes: use the Spin circle, whose real vector action has weight two, so that its $\lambda$ is $2z^2$, and restrict to $BC_2$. Hence $\mu^*\lambda=\operatorname{pr}_1^*\lambda$, proving the assertion for all sixteen lifts.

No uniqueness of a String trivialization is inferred from this vanishing.

## Cyclic quotient calculation

Choose coordinates $v=(x_1,x_2,x_3,x_4)$ for $A=A_L\oplus A_R$, with two coordinates on each quaternion quotient. The squaring quadratic form is

\[
q(v)=x_1+x_2+x_1x_2+x_3+x_4+x_3x_4\quad\text{in }\mathbb F_2,
\qquad
g^2=t^{q(\bar g)}.
\]

Among the fifteen nonzero classes, six have $q=1$: one quaternion coordinate is nonzero and the other is zero. The other nine have $q=0$: both quaternion coordinates are nonzero.

For an order-two automorphism with twisted lowest weight $h$, write its cyclic anomaly as $4h\pmod2$. All cyclic weights below refer to the actual Spin/GSO action above.

### Class with an order-four lift

All six classes with $q=1$ have the canonical cyclic-four action from the frozen quaternion calculation. The three left axes are conjugate inside the left $SU(2)$. Quaternion conjugation $x\mapsto\bar x$ exchanges the left and right actions and has determinant $-1$ on one block; on the even number $k$ of blocks it is orientation-preserving. Its Spin lift therefore conjugates the canonical left and right actions. There is no extra Spin character: the conjugated lifts agree on the connected $SU(2)$ groups before restriction to $Q_8$.

The canonical twisted lowest weight is

\[
h_0=\frac{k}{16}=\frac{3n}{4}.
\]

Multiplication by the quantum involution gives the other cyclic-four restriction, whose lowest weight is $h_1=(3n+1)/4$. Thus, for all six such $v$,

\[
\operatorname{type}_{q_\ell}(v)=n+\ell(v)\pmod2.
\]

### Class with an involutory lift

All nine classes with $q=0$ are conjugate under the connected left-right action to $[i,i]$. On one block this is quaternion conjugation by $i$: it is $+1$ on $\langle1,i\rangle$ and $-1$ on $\langle j,k\rangle$. In a complex-plane chart of the full lattice $L=D_{2k}^+$, its canonical Spin action is the inner action with shift

\[
a=(0,\tfrac12)^k.
\]

The quantum involution replaces this by $a+e_j$ for a lattice coordinate vector $e_j$. The two shifted lattices $L+a$ and $L+a+e_j$ have the same minimum squared norm $k/4$. Indeed, in each of the two lattice cosets, exactly $k$ coordinates of every shifted vector are half-integral, giving the lower bound $k/4$. That bound is attained in either parity class by changing the sign of one of these half-integral coordinates. The same reasoning applies if $e_j$ is chosen in a coordinate which initially has zero shift, since changing a half-integral coordinate adjusts the lattice parity without increasing the norm.

Consequently both actual Spin lifts have

\[
h=\frac{k}{8}=\frac{3n}{2},
\qquad
\operatorname{type}=4h=6n\equiv0\pmod2.
\]

Combining the two cases, the cyclic anomaly function of the actual action is the Boolean polynomial

\[
T_\ell(v)=\bigl(n+\ell(v)\bigr)q(v).
\tag{1}
\]

Its degree is at most three after imposing $x_i^2=x_i$.

## Full quotient anomaly

For $A=C_2^4$, put $x_i\in H^1(BA;\mathbb F_2)$ and $u_i=\beta x_i\in H^2(BA;\mathbb Z)$, where $\beta$ is the integral Bockstein. Integral Künneth gives

\[
H^4(BA;\mathbb Z)\cong(C_2)^{14}
\]

with basis

\[
u_i^2\ (1\le i\le4),\qquad
u_iu_j\ (i<j),\qquad
\beta(x_ix_jx_l)\ (i<j<l).
\]

Independence can also be checked after reduction modulo two: the reductions are $x_i^4$, $x_i^2x_j^2$, and $x_i^2x_jx_l+x_ix_j^2x_l+x_ix_jx_l^2$. Along the cyclic subgroup generated by $v\in\mathbb F_2^4$, their restrictions are respectively

\[
v_i u^2,\qquad v_iv_j u^2,\qquad v_iv_jv_l u^2.
\]

For the last equality, $\beta(z^3)=u^2$ on $BC_2$. The fourteen squarefree Boolean monomials of degrees one, two, and three are linearly independent as functions on $\mathbb F_2^4$. All vanish at zero, so restriction to the fifteen nontrivial cyclic subgroups is injective. In particular, a type-III class is not invisible on all cyclic lines for this elementary abelian 2-group.

It follows that (1) determines the entire class in $H^3(A;U(1))\cong H^4(BA;\mathbb Z)$. For the canonical lift it is explicitly

\[
\alpha_0=(n\bmod2)\left(u_1^2+u_2^2+u_1u_2+u_3^2+u_4^2+u_3u_4\right).
\]

For any character $\ell$, the unique corresponding class is obtained from the squarefree coefficients of $T_\ell$: degree-one monomials correspond to $u_i^2$, degree-two monomials to $u_iu_j$, and degree-three monomials to $\beta(x_ix_jx_l)$. This gives a complete anomaly description for all sixteen actual quotient actions, including possible type-III terms introduced by a noncanonical Spin lift.

If $n$ is even, vanishing forces $\ell(v)=0$ on all six classes with $q=1$. Those classes span $A$, so $\ell=0$; this lift does have zero full anomaly. If $n$ is odd, vanishing would require $\ell=1$ on all three nonzero elements of the left two-dimensional quotient. A linear functional cannot take value one on $v$, $w$, and $v+w$ simultaneously. Thus no normalized lift has an anomaly-free quotient for odd $n$.

## Scope and review

This gate establishes the actual finite action, parity normalization, integral String obstruction, and full quotient anomaly. It deliberately stops before twisted-pair traces, coherent extension construction, and spectral comparison. The committed quaternion and cyclic-four results are used only as frozen statements for their established restrictions.

The final saved note passed two independent whole-file reviews, including the connected-group clarification and every anomaly statement:

* [Clifford whole-file review](clifford-extraspecial-combined-review-2026-10-06.md): **PASS**, no correction required.
* [Physical and full-anomaly whole-file review](fusion-review-extraspecial-full-anomaly-2026-10-06.md): **PASS**, no correction required. This report also expands all sixteen anomaly classes and verifies the primary-source anomaly framework.

The constituent checks are [the actual Spin/GSO gate](clifford-extraspecial-spin-gso-gate-2026-10-06.md), its [independent integral and whole-file review](fermion-extraspecial-integral-spin-gate-2026-10-06.md), [the independent Spin and parity audit](modular-extraspecial-spin-parity-audit-2026-10-06.md), and [the complete elementary-two anomaly detector](walsh-review-elementary-two-anomaly-detection-2026-10-06.md). The parent read the complete main note and passed it; the author read these saved constituent and whole-file reports in full and passed them as well.

This bounded gate and its descendant work are complete and frozen. No spectral comparison or coherent-extension follow-up is started by this result.
