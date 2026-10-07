# Elliptic vanishing for a four-triple extension

Status: proved; author readback and the sole independent whole-note review passed. The [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this argument. It applies directly to the elementary abelian intermediate orbifold in the [one-dimensional weight-two construction](one-dimensional-weight-two-voa.md). The separate [pointed bridge](affine-line-pointed-transfer.md) transfers the required factor three to the final affine-line orbifold.

## Result

Let \(A\) be a strongly rational holomorphic VOA of central charge \(c_A=8\ell\), where \(\ell>0\) and \(3\nmid\ell\). Let \(g\) cyclically permute the three factors of \(A^{\otimes3}\), and put \(B_0=(A^{\otimes3})^{\langle g\rangle}\). For every actual strongly rational holomorphic conformal extension \(Y\) of \(B_0^{\otimes4}\), write
\[
c_Y=96\ell=24n,\qquad n=4\ell,\qquad
Z_Y(\tau)=Q(j(\tau)),\qquad Q\in\mathbb Z[X].
\tag{1}
\]
Then
\[
Q(0)=0,\qquad 24\mid\dim Y_n.
\tag{2}
\]
No anomaly-free cyclic extension of a single triple is assumed. In fact its cyclic permutation has nonzero type.

## Seed character

Set \(f=Z_A\), \(h=E_4/\eta^8\), and let \(r\in\{1,2\}\) be congruent to \(\ell\) modulo three. Then
\[
h^3=j,\qquad
f=h^rP(j),\qquad P\in\mathbb Z[X].
\tag{3}
\]
Here \(h\) specifies a global holomorphic cube root, so no arbitrary branch of \(j^{1/3}\) is being used.

To prove (3), the one-dimensional character representation of a holomorphic VOA has \(S\)-multiplier one and \(T\)-multiplier \(e^{-2\pi i\ell/3}\). The \(S\)-multiplier is positive because the character is positive on the positive imaginary axis, and its square is one. The functions \(f\) and \(h^r\) therefore have the same multipliers.

The function \(h\) has simple zeros precisely at the cubic elliptic orbit. At
\[
\tau_*=\frac{-1+i\sqrt3}{2},\qquad j(\tau_*)=0,
\tag{4}
\]
the \(ST\)-multiplier forces the order of vanishing of \(f\) to be congruent to \(r\) modulo three. Its order is nonnegative, hence at least \(r\). Thus \(f/h^r\) is an invariant modular function holomorphic on the upper half-plane, with its only possible pole at the cusp. It is a polynomial in \(j\). Moreover, \(h=q^{-1/3}(1+248q+\cdots)\) has integral coefficients, and its normalized power is an integral power-series unit. Hence \(f/h^r\) has an integral Laurent series. Successive subtraction of its leading terms in the monic integral series \(j=q^{-1}+744+\cdots\) proves \(P\in\mathbb Z[X]\). In particular \(f(\tau_*)=0\).

## Actual cyclic character

The actual permutation-twisted module construction of [Barron–Dong–Mason, Theorem 3.9](https://arxiv.org/html/math/9803118v2#S3), identifies the \(g\)-twisted vector space with \(A\) and gives
\[
L_0^{\mathrm{tw}}=\frac13L_0+\frac{c_A}{9},
\qquad
L_0^{\mathrm{tw}}-\frac{3c_A}{24}
=\frac13\left(L_0-\frac{c_A}{24}\right).
\tag{5}
\]
Its lowest weight is \(c_A/9>0\), and its cyclic type is \(c_A\bmod3\ne0\). The fixed point \(B_0\) is nevertheless strongly rational and has exactly nine irreducible modules, the eigenspaces in the three actual twisted sectors; no type-zero assumption enters [van Ekeren–Möller–Scheithauer, Theorems 5.1–5.2](https://arxiv.org/html/1507.08142#S5).

Write \(\zeta_m=e^{2\pi i/m}\). On the \(g\)-twisted copy of \(A\), choose the order-three implementing operator \(\exp(2\pi iL_0/3)\), with the inverse choice if the twist convention reverses \(g\). Equation (5) gives the insertion traces
\[
\operatorname{Tr}_{(A^{\otimes3})(g)}
\left(\exp(2\pi ibL_0/3)\,
q^{L_0^{\mathrm{tw}}-3c_A/24}\right)
=\zeta_9^{b\ell}\,
f\!\left(\frac{\tau+b}{3}\right),
\qquad b=0,1,2.
\tag{6}
\]
The scalar normalization removes the twisted ground weight; the implementing operator has order three because \(A\) is integer graded. The inverse cycle gives the same span, with the insertion index permuted. Changing a finite-order lift or relabeling its eigenspaces only introduces third roots of unity.

In the untwisted sector the three traces are \(f(\tau)^3,f(3\tau),f(3\tau)\). Fourier projection onto the eigencharacters therefore shows that every actual irreducible \(B_0\)-character lies in
\[
\operatorname{span}_{\mathbb Q(\zeta_9)}
\left\{
f(\tau)^3,\ f(3\tau),\
f(\tau/3),\
f((\tau+1)/3),\
f((\tau+2)/3)
\right\}.
\tag{7}
\]
This direct trace calculation is why the nonzero anomaly causes no uncontrolled complex scalar in the argument.

## Exact elliptic value

The classical degree-three modular polynomial, whose roots at \(X=j(\tau)\) are the four values \(j(3\tau)\) and \(j((\tau+b)/3)\), has specialization
\[
\begin{aligned}
\Phi_3(0,Y)
&=Y^4+36864000Y^3+452984832000000Y^2
  +1855425871872000000000Y\\
&=Y(Y+12288000)^3.
\end{aligned}
\tag{8}
\]
These exact coefficients are given in [Sutherland's modular-polynomial data](https://math.mit.edu/~drew/modpolys/jfiles/phi_j_3.txt); their factorization was independently checked by integer arithmetic. In particular the nonzero value is
\[
J_*=-12288000=-3\cdot160^3.
\tag{9}
\]
Thus each of the four neighbor \(j\)-values at \(\tau_*\) is either zero or \(J_*\).

Put \(\alpha=\sqrt[3]{3}>0\), \(p=P(J_*)\), and
\[
t=(-160)^r\alpha^r p.
\tag{10}
\]
Since \(h^3=j\), every nonzero neighbor value of \(f\) is \(t\) times a third root of unity. The zero neighbor gives zero by (3), and \(f(\tau_*)^3=0\). Equation (7) consequently puts every irreducible \(B_0\)-character value at \(\tau_*\) in \(t\mathbb Q^{\mathrm{ab}}\), where \(\mathbb Q^{\mathrm{ab}}\) is the maximal abelian extension of \(\mathbb Q\).

If \(p=0\), all these character values vanish, and so does every fourfold product. This case is separated explicitly: the polynomial \(P\) can be nonzero while \(P(J_*)=0\).

Suppose \(p\ne0\). Then
\[
t^4=160^{4r}3^rp^4\alpha^r,\qquad
\mathbb Q(t^4)=\mathbb Q(\alpha).
\tag{11}
\]
The last equality holds for both \(r=1\) and \(r=2\). The pure cubic field \(\mathbb Q(\alpha)\) is not Galois over \(\mathbb Q\), since it is real and does not contain the other two roots of \(X^3-3\). Every finite subfield of \(\mathbb Q^{\mathrm{ab}}\) is Galois and abelian. Therefore \(t^4\notin\mathbb Q^{\mathrm{ab}}\), and
\[
t^4\mathbb Q^{\mathrm{ab}}\cap\mathbb Q^{\mathrm{ab}}
=\{0\}.
\tag{12}
\]
Indeed, a nonzero equality \(t^4a=b\) with \(a,b\in\mathbb Q^{\mathrm{ab}}\) would put \(t^4=b/a\) in that field. A different cube-root branch only multiplies \(t^4\) by a third root of unity and does not change this conclusion.

## Extension and application

The rational VOA \(B_0^{\otimes4}\) has finitely many simple modules, each a tensor product of four \(B_0\)-modules. The actual extension \(Y\) is a finite direct sum of them with nonnegative integral multiplicities: complete reducibility gives the decomposition, and finite-dimensional conformal grades rule out an infinite multiplicity of any simple. Their conformal vectors agree, so their normalized characters multiply without a shift. Equations (7)–(12) imply
\[
Z_Y(\tau_*)\in t^4\mathbb Q^{\mathrm{ab}}
\quad\text{and}\quad
Z_Y(\tau_*)=Q(0)\in\mathbb Z,
\qquad\text{hence }Q(0)=0.
\tag{13}
\]
The same conclusion was already obtained directly when \(p=0\). The frozen [constant-term lemma](modular-route.md#constant-term-lemma) gives \(\dim Y_n=\operatorname{CT}Q(j)\equiv Q(0)\pmod{24}\), proving (2).

For the constructed seed of charge \(c_A=2^{10415}\), one has \(\ell=2^{10412}\) and \(r=1\). The translation group \(E\cong C_3^2\) acts on the twelve affine lines in four orbits of length three. On each parallel class its action factors through a surjection \(E\to C_3\). Therefore \(B_0^{\otimes4}\subset(A^{\otimes12})^E\) as conformal subVOAs. The reviewed full-anomaly calculation restricts to zero on \(E\), and every nonidentity twisted sector starts above weight two, so the [reviewed magnetic reconstruction](one-dimensional-weight-two-voa.md#magnetic-reconstruction) constructs an actual strongly rational holomorphic \(Y=A^{\otimes12}//E\). It is an extension covered by this theorem, with
\[
n=2^{10414},\qquad P_Y(0)=0,\qquad24\mid\dim Y_n.
\tag{14}
\]
The relation between this intermediate \(Y\) and the final \(H=\operatorname{AGL}_1(9)\) orbifold is outside this proof.

## Review

The exact modular-polynomial coefficients, factorization, and nonabelian cubic-field obstruction have passed a focused independent check. The author read back the complete fourteen-equation argument, including the nonzero cyclic anomaly, the finite module decomposition, and the \(p=0\) case: **PASS**. Root then completed the sole independent whole-note review, checking all fourteen equations, the elliptic vanishing order, the ninth-root insertion phase, the actual cyclic-module decomposition, and the primary sources: **PASS**, with no correction. The final \(H\)-orbifold uses the separate reviewed bridge linked above; its exact critical dimension is not computed.
