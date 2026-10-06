# A finite shell test in the balanced order-nine branch

This is a new derivation for independent review by the literature branch. It uses the frozen balanced reduction and the exact Lagrange identity from `work/lattice-shell-parity.md`; it does not ask for their verifiers to be rerun. All notation and hypotheses are those of `work/order-nine-balanced-quadratic.md`, and $3\nmid n$ throughout.

Write

\[
\Theta_L(q)=\sum_{m\ge0}N_mq^m,
\qquad \varphi(q)=\prod_{j\ge1}(1-q^j),
\qquad p_b(j)=[q^j]\varphi(q)^{-b}.
\]

The candidate conclusion is

\[
\boxed{\dim W_n\equiv\frac{P_L(0)}9
\equiv\sum_{j=0}^{\lfloor(n-1)/3\rfloor}
\frac{N_{n-3j}}9\,p_{8n}(j)\pmod3.}
\tag{1}
\]

Every quotient in (1) is an integer: a shell whose index is prime to three has no vector in $F=L^{\nu^3}=B(3)$, so all its $\nu$-orbits have length nine. This is a finite **actual-lattice** criterion. It supplies no general cancellation by itself.

## Derivation

Put $O=(\Theta_L-\Theta_F)/9\in\mathbb Z[[q]]$. Every coefficient of $D\Theta_F$ is divisible by nine, where $D=q\,d/dq$. Indeed its moving $\nu$-orbits have length three and norm index divisible by three, while its fixed vectors lie in $K=J(9)$ and have norm index divisible by nine. Thus

\[
\frac{D\Theta_L}{9}=\frac{D\Theta_F}{9}+DO,
\qquad \frac{D\Theta_F}{9}\in\mathbb Z[[q^3]].
\tag{2}
\]

The exact Lagrange identity is

\[
nP_L(0)=[q^n]\left(D\Theta_L-3n\Theta_L\frac{DE_4}{E_4}\right)\varphi^{-24n}.
\tag{3}
\]

Division by nine is coefficientwise legitimate: (2) gives $9\mid D\Theta_L$, and $DE_4$ has every coefficient divisible by three. Modulo three, $\varphi^{-24n}\equiv\varphi(q^3)^{-8n}$, so the first summand from $D\Theta_F/9$ does not contribute to $[q^n]$. The term with $DO$ contributes

\[
[q^n]DO\,\varphi(q^3)^{-8n}
\equiv n[q^n]O\,\varphi(q^3)^{-8n}\pmod3.
\tag{4}
\]

It remains to show that the divided Eisenstein correction vanishes modulo three. Let $S(q)=\sum_{m\ge1}m\sigma_3(m)q^m$, so $DE_4=240S$. The frozen Atkin argument gives $S\equiv\Delta\pmod3$. Since $\Theta_L\equiv\Theta_J(q^9)$, $E_4\equiv1$, and $\Delta\equiv q\varphi(q^3)^8$ modulo three, the correction in (3), after division by nine, is $-80n$ times

\[
C=[q^{n-1}]\Theta_J(q^9)\varphi(q^3)^{8(1-n)}\pmod3.
\tag{5}
\]

If $n\equiv2\pmod3$, then $C=0$ by support. If $n\equiv1\pmod3$, Frobenius reduces the series in (5) to

\[
\Theta_J(q^9)\varphi(q^9)^{8(1-n)/3}\pmod3.
\]

It is therefore zero unless $n\equiv1\pmod9$. In that remaining case write $n=9z+1$. The balanced type-zero parameters satisfy $n=3a+c$, $c>0$, and $c\equiv a\pmod3$. Consequently $a\le3z$ and $a\equiv1\pmod3$, hence $a<3z$. The integral theta expansion of the rank-$8a$ lattice $J$ gives

\[
\Theta_J\equiv\sum_{i=0}^{\lfloor a/3\rfloor}d_i\Delta^i\pmod3,
\qquad \lfloor a/3\rfloor<z.
\]

Now

\[
C=[x^z]\Theta_J(x)\varphi(x)^{-24z}
=\operatorname{CT}(\Theta_J\Delta^{-z})\equiv0\pmod3,
\tag{6}
\]

because the constant term of every nonzero integral power of $\Delta$ vanishes modulo three, as already proved in the frozen balanced note. Thus the correction vanishes in every allowed case. Divide (3) by $9n$, use (4), and expand the remaining coefficient. Since $n-3j$ is prime to three, $[q^{n-3j}]O=N_{n-3j}/9$. This proves the second congruence in (1). The first is exactly the frozen congruence $9\dim W_n\equiv P_L(0)\pmod{27}$.

## Consequence and next test

For the first possible parameter $n=4$, (1) becomes

\[
\dim W_4\equiv N_4/9+2N_1/9\pmod3.
\]

For $n=7$, it becomes

\[
\dim W_7\equiv N_7/9+2N_4/9+2N_1/9\pmod3.
\]

The important structural question is now whether actual equivariant gluing forces this weighted long-orbit count to vanish. An additional symmetry acting freely on the relevant nine-orbits would suffice, but is not assumed. The formal perturbation in the predecessor still shows why the scalar modular and orbit constraints alone do not give that final cancellation. Please check the general derivation and coefficient factors before this is preserved as a result.
