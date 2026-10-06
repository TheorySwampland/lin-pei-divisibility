# Extraspecial Spin and parity audit

This independent audit concerns only the real representation, its Spin lift, parity normalization, and the characteristic class $\lambda=p_1/2$. It does not assert a spectral comparison or a VOA extension.

Let

\[
E=(Q_8\times Q_8)/\langle(-1,-1)\rangle,
\qquad
R=\mathbb H,
\qquad
[a,b]\cdot x=axb^{-1}.
\]

Give $R$ its standard quaternion orientation. Its central element $t=[-1,1]=[1,-1]$ acts as $-I$. Put $\rho_k=R^{\oplus k}$, with $k=12n$ in the intended application.

## Spin descent

The usual $\operatorname{Spin}(4)=\operatorname{Sp}(1)\times\operatorname{Sp}(1)$ covering realizes the action on one quaternion block. Embed the $k$ Spin groups in $\operatorname{Spin}(4k)$ by their mutually orthogonal blocks. The diagonal element $(-1,-1)$ is the scalar $-1$ in each block, so the resulting lift from $Q_8\times Q_8$ sends it to $(-1)^k$. It therefore descends to $E$ exactly when $k$ is even.

This is also necessary for the existence of any Spin lift. Any two lifts on $Q_8\times Q_8$ differ by a homomorphism to $C_2$. Every such homomorphism kills $(-1,-1)$, since the central $-1$ in either quaternion factor is a commutator. Thus a different lift cannot repair the failed descent when $k$ is odd.

For one oriented block, the lift of $t$ is either plus or minus that block's volume element, with the same sign in every identically identified block. For even $k$, their product is the positive volume element in dimension $4k$, independently of that one-block sign. Hence the descended lift of $\rho_{12n}$ is parity-normalized.

The commutator subgroup of $E$ is $\langle t\rangle$, and $E/\langle t\rangle\cong C_2^4$. Consequently the set of Spin lifts is a torsor for

\[
\operatorname{Hom}(E,C_2)\cong C_2^4.
\]

There are exactly sixteen lifts, and all sixteen send $t$ to the same positive volume element.

## Invariance under a central twist

For the stable Spin ranks used here, let $\mu:\operatorname{Spin}\times C_2\to\operatorname{Spin}$ multiply by the central scalar. Since $B\operatorname{Spin}$ has no positive-degree integral cohomology below degree four, the degree-four Künneth decomposition has no mixed term. It follows that

\[
\mu^*\lambda=\operatorname{pr}_1^*\lambda+\operatorname{pr}_2^*i^*\lambda,
\]

where $i:C_2\to\operatorname{Spin}$ is the central inclusion. Factor this inclusion through the Spin circle $\operatorname{Spin}(2)\cong U(1)$. Its vector action is the weight-two oriented plane, so the restriction of $\lambda$ to $BU(1)$ is $2x^2$. Restriction to $BC_2$ annihilates this class. Therefore $i^*\lambda=0$, and changing a Spin lift by any character preserves $\lambda$ globally.

## Direct global vanishing

There is a representation-theoretic proof of the required vanishing which does not infer it from cyclic restrictions or require computing $H^4(BE;\mathbb Z)$.

Set $W=R\otimes_{\mathbb R}\mathbb C$, a determinant-one complex representation of dimension four. Write $V=E/\langle t\rangle\cong\mathbb F_2^4$, and define the split nondegenerate quadratic form $q$ by $g^2=t^{q(\bar g)}$. The character of $W$ is $4$ at the identity, $-4$ at $t$, and zero elsewhere. Consequently

\[
\operatorname{char}(\psi^2W)(g)=4(-1)^{q(\bar g)}.
\]

Fourier transform over $V$ gives a virtual decomposition into all sixteen linear characters $L_\ell$ of $V$:

\[
\psi^2W=\sum_{\ell\in V^*}\epsilon_\ell L_\ell,
\qquad
\epsilon_\ell=\frac14\sum_{v\in V}(-1)^{q(v)+\ell(v)}=(-1)^{q^*(\ell)}.
\]

Here $q^*$ is again split, so ten signs are positive and six are negative. In split coordinates $q^*(\ell)=\ell_1\ell_2+\ell_3\ell_4$, each coordinate is present in four of the six negative characters. Their sum in $V^*$ is therefore zero.

For completeness, the degree-four Chern calculation is integral. Put $x_\ell=c_1(L_\ell)$; these classes are killed by two. For the direct sum of all sixteen characters, $c_1=0$ and $c_2=0$: relative to four degree-two generators, the coefficient of each square in $c_2$ is $\binom82=28$, and the coefficient of each mixed product is $8\cdot8-4=60$. All are even. To change a positive character into a negative virtual character, multiply the total Chern class by $(1+x_\ell)^{-2}$. Its degree-two part is zero and its degree-four part is $x_\ell^2$. Hence

\[
c_2(\psi^2W)=\sum_{\epsilon_\ell=-1}x_\ell^2
=\left(\sum_{\epsilon_\ell=-1}x_\ell\right)^2=0.
\]

The splitting principle gives $c_2(\psi^2W)=4c_2(W)$, so

\[
4c_2(W)=0\quad\text{in }H^4(BE;\mathbb Z).
\]

The underlying real representation of $W$ is $R\oplus R$ with its product orientation. Its special-unitary Spin lift has $\lambda=-c_2(W)$. For even $k$, taking $k/2$ copies and using the already established invariance under changing the Spin lift proves

\[
\lambda(\rho_k)=-\frac{k}{2}c_2(W).
\]

In particular,

\[
\lambda(\rho_{12n})=-6n\,c_2(W)=0\qquad(n\text{ even}).
\]

This holds for all sixteen parity-normalized Spin lifts. The established quaternion calculation supplies a further exactness check: on the subgroup $Q_8\times\{1\}$, $W$ restricts to two copies of the defining complex representation, whose $c_2$ has order eight. Thus $\lambda(\rho_{12n})$ restricts to $-12n\,c_2$, which is nonzero for odd $n$. Subject only to that already established order-eight quaternion input, the String obstruction vanishes exactly for even $n$.

## Audit result

Spin descent, positive parity, the count of sixteen lifts, and central-twist invariance all pass. The direct Adams-operation calculation proves global $\lambda$-vanishing for even $n$ and retains the integral torsion information needed for that conclusion. No choice or uniqueness claim for a String trivialization is made here.
