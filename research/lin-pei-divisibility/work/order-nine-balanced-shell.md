# A shell criterion for balanced order nine

The full [entry](../ENTRY.md) and [problem](../input/problem.md) govern this result. It converts the unresolved arithmetic in the [balanced quadratic theorem](order-nine-balanced-quadratic.md) into a finite weighted count of actual lattice vectors. The earlier proofs and certificates are reused; this note does not claim that the count always vanishes.

## Result

Retain all hypotheses of the balanced theorem. Thus $L$ is positive definite, even and unimodular of rank $24n$, $\nu$ has exact order nine and profile

\[
\chi_\nu=\Phi_1^r\Phi_3^r\Phi_9^t,
\qquad t>r,
\qquad K=L^\nu=J(9),
\]

where $J$ is even and unimodular. The actual type-zero lift, including its allowed fixed shift, has canonical orbifold $W$. Assume $3\nmid n$. Write

\[
\Theta_L(q)=\sum_{m\ge0}N_mq^m,
\qquad \varphi(q)=\prod_{b\ge1}(1-q^b),
\qquad p_a(j)=[q^j]\varphi(q)^{-a},
\qquad Z_L=P_L(j).
\tag{1}
\]

The last $j$ is the classical modular invariant; the integer argument of $p_a$ is a coefficient index. Then

\[
\boxed{
\dim W_n\equiv\frac{P_L(0)}9
\equiv\sum_{b=0}^{\lfloor(n-1)/3\rfloor}
\frac{N_{n-3b}}9\,p_{8n}(b)\pmod3.}
\tag{2}
\]

Every quotient is an integer. The known divisor eight and the assumption $3\nmid n$ make Lin–Pei equivalent to the vanishing of the final sum. Only positive shell indices congruent to $n$ modulo three occur. In particular, divisibility of each relevant $N_m$ by 27 is sufficient, but is not assumed.

## Orbit input

The balanced theorem proves

\[
r=8a,\qquad t-r=4c,\qquad
n=3a+c,\qquad c>0,\qquad c\equiv a\pmod3,
\tag{3}
\]

and $F=L^{\nu^3}=B(3)$ for an even unimodular lattice $B$. All shifts are conjugate away. These are established structural inputs, including at the smallest primitive defect.

Every vector outside $F$ has a nine-element $\nu$-orbit. Consequently

\[
O(q)=\frac{\Theta_L(q)-\Theta_F(q)}9\in\mathbb Z[[q]].
\tag{4}
\]

If $3\nmid m$, there is no vector of half-norm $m$ in $F$, so $[q^m]O=N_m/9$ is an integer.

Let $D=q\,d/dq$. Inside $F$, every orbit not contained in $K$ has length three and half-norm divisible by three. The vectors in $K=J(9)$ have half-norm divisible by nine. Thus

\[
\frac{D\Theta_F}{9}\in\mathbb Z[[q^3]],
\qquad
\frac{D\Theta_L}{9}=\frac{D\Theta_F}{9}+DO.
\tag{5}
\]

This uses the derivative's norm factor as well as orbit size.

## Lagrange coefficient

The [exact Lagrange identity](lattice-shell-parity.md#lagrange-coefficient), before its odd-parameter specialization, is

\[
nP_L(0)=[q^n]
\left(D\Theta_L-3n\Theta_L\frac{DE_4}{E_4}\right)
\varphi^{-24n}.
\tag{6}
\]

It holds for every positive $n$. Dividing its integrand by nine preserves integral coefficients: (5) handles $D\Theta_L$, and $DE_4\in240q\mathbb Z[[q]]$ handles the second term. In particular, since $3\nmid n$, this already gives $9\mid P_L(0)$.

Frobenius gives

\[
\varphi^{-24n}\equiv\varphi(q^3)^{-8n}\pmod3.
\tag{7}
\]

The $D\Theta_F/9$ term cannot contribute to $[q^n]$ after (7), by its support in (5). Moreover, every contributing monomial from $O$ has degree congruent to $n$ modulo three, so

\[
[q^n]DO\,\varphi(q^3)^{-8n}
\equiv n[q^n]O\,\varphi(q^3)^{-8n}\pmod3.
\tag{8}
\]

## Eisenstein correction

Put $S(q)=\sum_{m\ge1}m\sigma_3(m)q^m$, so $DE_4=240S$. The [all-degree Atkin argument](order-nine-balanced-quadratic.md#atkin-moment) proves $S\equiv\Delta\pmod3$ from the classical tau congruence. Also

\[
\Theta_L\equiv\Theta_J(q^9),\qquad E_4\equiv1,
\qquad \Delta\equiv q\varphi(q^3)^8\pmod3.
\tag{9}
\]

Hence the correction in (6), after division by nine, reduces to $-80n$ times

\[
C=[q^{n-1}]\Theta_J(q^9)\varphi(q^3)^{8(1-n)}\pmod3.
\tag{10}
\]

If $n\equiv2\pmod3$, support immediately gives $C=0$. If $n\equiv1\pmod3$, another Frobenius step turns the series in (10) into

\[
\Theta_J(q^9)\varphi(q^9)^{8(1-n)/3}\pmod3.
\]

It contributes only if $n\equiv1\pmod9$. In that case write $n=9z+1$. Equation (3) gives $a\le3z$ and $a\equiv1\pmod3$, so $a<3z$. In particular $z=0$ admits no such parameters.

The rank-$8a$ theta series has its integral triangular expansion

\[
\Theta_J=\sum_{i=0}^{\lfloor a/3\rfloor}
d_iE_4^{a-3i}\Delta^i,
\qquad d_i\in\mathbb Z,
\qquad \lfloor a/3\rfloor<z.
\tag{11}
\]

Consequently

\[
C=[x^z]\Theta_J(x)\varphi(x)^{-24z}
=\operatorname{CT}(\Theta_J\Delta^{-z})
\equiv\sum_i d_i\operatorname{CT}\Delta^{i-z}
=0\pmod3.
\tag{12}
\]

The final vanishing holds for every nonzero integral power of $\Delta$, including negative powers, by the Frobenius support argument in the frozen balanced note. Thus the divided Eisenstein correction vanishes for every allowed parameter.

Apply (8) to (6), divide by the unit $n$ modulo three, and use (4) on the relevant shell indices. This proves the second congruence in (2). The first is the established balanced identity $9\dim W_n\equiv P_L(0)\pmod{27}$.

## Small parameter and scope

The first possible parameter is $n=4$, where (2) becomes

\[
\dim W_4\equiv N_4/9+2N_1/9\pmod3.
\tag{13}
\]

For $n=7$ it becomes

\[
\dim W_7\equiv N_7/9+2N_4/9+2N_1/9\pmod3.
\tag{14}
\]

The weights follow from $p_{32}(1)=32$, $p_{56}(1)=56$, and $p_{56}(2)=1652$. No shell enumeration is required to prove the general criterion.

The actual-lattice task remains to prove cancellation of this weighted count, or to exhibit an actual compatible lattice where it does not vanish. The formal perturbation in the balanced note still shows that its scalar modular and orbit constraints do not force the needed cancellation. Equation (2) identifies the finite shell data that any new gluing or neighbor argument must control; it supplies no unconditional extension of the covered VOA family by itself.

## Review

The [independent review](../msg/literature-shell-review-2026-10-06.md) passed the complete derivation, the factor $-80n$, the endpoint $n\equiv1\pmod9$, and both small-parameter weights. The author read back the saved theorem and proof. Established predecessor certificates were reused; no redundant script run or finite experiment was used in place of the all-parameter argument.
