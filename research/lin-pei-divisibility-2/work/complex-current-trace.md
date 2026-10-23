# Complex current trace and asymptotic charge ellipse

Research date: 2026-10-23. The entry was reread in full for the continuation from `08d0b24`. This note starts from the accepted centered Jacobi theorem in [the preceding current-trace note](background-current-jacobi.md). It proves that the asymptotic complex-charge body is an ellipse, obtains a finite-grade charge bound, and excludes anomalous currents whose charge ellipse degenerates to a line. A genuinely two-dimensional ellipse remains possible under the derived inequalities, so this does not yet establish CFT type. These are author deductions; no separate review is claimed.

The continuation [Joint current charge and the remaining torus direction](joint-current-charge.md) constructs a canonical torus from the actual charge group and shows that a surviving anomaly forces an outer integral-spectrum conformal derivation. It isolates the remaining current-lift obstruction and proves that finite-index repetition of the vacuum coset sector would eliminate the complex-charge alternative; the required lift or coset-sector finiteness is still unproved.

## Setting and result

Let \(H=\bigoplus_{n\geq0}H_n\) be simple, rational and \(C_2\)-cofinite, with itself as its only irreducible ordinary module. Let \(u\in H_1\) satisfy

\[
L_1u=a1,\qquad D=u_0,\qquad Q=D+a/2,
\qquad \kappa=\eta(u_1u),
\tag{1}
\]

where \(\eta:H_0\to\mathbb C\) is the residue character of the local weight-zero algebra. Neither semisimplicity of \(D\) nor a scalar state \(u_1u\) is assumed. Write \(\Lambda_n\) for the finite eigenvalue multiset of \(D|_{H_n}\), including algebraic multiplicities, and

\[
P_n=\operatorname{conv}\{\lambda+a/2:\lambda\in\Lambda_n\}
\subset\mathbb C\cong\mathbb R^2.
\tag{2}
\]

The preceding note proves normal convergence, the bound \(|\lambda|=O(\sqrt{n+1})\), and the identities

\[
F(z,\tau)=\operatorname{Tr}_H e^{2\pi izQ}q^{L_0-c/24},
\qquad
F(z/\tau,-1/\tau)=e^{\pi i\kappa z^2/\tau}F(z,\tau),
\qquad F(-z,\tau)=F(z,\tau).
\tag{3}
\]

In particular each \(P_n\) is centrally symmetric. The central charge \(c\) is real by ordinary modular invariance. If \(H\ne\mathbb C1\), then \(c>0\): \(c<0\) contradicts \(\chi(iy)=\chi(i/y)\) and the nonzero vacuum term as \(y\downarrow0\); if \(c=0\), positivity of the character coefficients and the same limit force all positive grades to vanish, and simplicity then gives \(H=\mathbb C1\). Only the nontrivial case is considered below.

Define the compact asymptotic charge body by

\[
K=\bigcap_{N\geq1}\overline{\operatorname{conv}}
\bigcup_{\substack{n\geq N\\H_n\ne0}}
\frac1{\sqrt n}\Lambda_n.
\tag{4}
\]

The charge bound makes these nested convex sets compact, and the centered reflection in (3) makes their intersection centrally symmetric. For the support convention \(h_K(v)=\sup_{z\in K}\operatorname{Re}(vz)\), put

\[
A(v)=\limsup_{n\to\infty}\frac1{\sqrt n}
\max_{\lambda\in\Lambda_n}|\operatorname{Re}(v\lambda)|,
\qquad B(v)=A(iv).
\tag{5}
\]

Empty grades are omitted. Then \(A(v)=h_K(v)\), and \(B(v)\) is the corresponding asymptotic imaginary-charge width. Constant centering by \(a/2\) does not affect these limits.

**Theorem.** There is a real number \(R\geq|\kappa|\) such that

\[
\boxed{\ h_K(v)^2=R|v|^2+\operatorname{Re}(\kappa v^2)\ }
\qquad(v\in\mathbb C).
\tag{6}
\]

Thus \(K\) is an ellipse, possibly degenerate, with squared semiaxes \(R+|\kappa|\) and \(R-|\kappa|\). With \(C=c/24\), every finite grade satisfies

\[
\boxed{\begin{aligned}
h_{P_n}(v)^2\leq{}&
\bigl[R(n+C)+2\sqrt{Cn}\sqrt{R^2-|\kappa|^2}\bigr]|v|^2\\
&+(n-C)\operatorname{Re}(\kappa v^2).
\end{aligned}}
\tag{7}
\]

If \(a\ne0\), then the ellipse is nondegenerate, \(R>|\kappa|\), and

\[
\boxed{\ R|a|^2+\operatorname{Re}(\overline\kappa a^2)
\leq\frac c6\bigl(R^2-|\kappa|^2\bigr).\ }
\tag{8}
\]

For the normalized anomaly \(a=1\), (8) is equivalent to

\[
R\geq\frac3c+\left|\kappa+\frac3c\right|,
\qquad R>|\kappa|.
\tag{9}
\]

The proof uses full modular covariance along oblique rays. It does not assume modularity of an infinite-order twisted module.

## High-temperature bound

For a fixed direction \(v\in\mathbb C\), real \(r\), and \(y>0\), positivity of the ordinary grade multiplicities gives

\[
|F(rv,x+iy)|
\leq e^{\pi cy/12}
\sum_{n\geq0}\dim H_n\,
e^{-2\pi yn+2\pi|r|\max_{\lambda\in\Lambda_n}
|\operatorname{Im}(v(\lambda+a/2))|}.
\tag{10}
\]

For every \(b>B(v)\), the maximum in (10) is at most \(b\sqrt n+O_b(1)\). For \(0<\delta<1\), Young's inequality gives

\[
2\pi|r|b\sqrt n
\leq2\pi\delta yn+\frac{\pi r^2b^2}{2\delta y}.
\tag{11}
\]

The remaining sum is an ordinary character at imaginary part \((1-\delta)y\). Its \(S\)-transformation gives the exact exponential growth \(\pi c/[12(1-\delta)y]\). Optimizing over \(\delta\), then letting \(b\downarrow B(v)\), yields

\[
\limsup_{y\downarrow0}y\log|F(rv,x_y+iy)|
\leq\pi\left[
\frac c{12}+|r|B(v)\sqrt{\frac c6}
+\frac{r^2B(v)^2}{2}\right]
\tag{12}
\]

for any choice of real \(x_y\). This is obtained directly from character positivity and modularity; no coefficientwise Cardy asymptotic is required.

## Low-temperature phase control

Complex charges prevent positivity of the flowed trace, but they do not prevent computing its exponential growth as a limsup. Set

\[
G_t(\tau)=e^{\pi i\kappa t^2\tau}F(t\tau,\tau)
=F(t,-1/\tau).
\tag{13}
\]

Its exponents, before subtracting \(c/24\), are

\[
E_{n,\lambda}(t)=n+t(\lambda+a/2)+\kappa t^2/2.
\tag{14}
\]

For fixed \(t\) and real \(x\), the real parts
\(\operatorname{Re}((1-ix)E_{n,\lambda}(t))\) tend to positive infinity with \(n\), by the square-root charge bound. Their minimum is therefore attained in a finite set, and a positive gap separates that minimum from the next distinct value. Along \(\tau=T(x+i)\), the contribution at that minimum is an exponential factor times a finite sum

\[
P(T)=\sum_j m_j e^{i\alpha_jT},\qquad m_j>0.
\tag{15}
\]

After combining equal frequencies, the Cesàro mean of \(|P(T)|^2\) is \(\sum_jm_j^2>0\). Thus \(|P(T)|\) stays bounded below along an unbounded sequence of \(T\). All remaining terms are exponentially smaller, with their sum controlled by convergence at any fixed positive \(T\). Consequently

\[
\limsup_{T\to\infty}\frac1T\log|G_t(T(x+i))|
=2\pi\left[\frac c{24}
-\min_{n,\lambda}\operatorname{Re}((1-ix)E_{n,\lambda}(t))\right].
\tag{16}
\]

This is the phase-control step missing from a direct positive-summand argument. It uses a limsup rather than claiming that the complex trace has a positive lower bound for every large \(T\).

## The oblique-ray inequality

Apply (12) to the right side of (13) with \(t=rv\) and

\[
-\frac1{T(x+i)}=\frac{-x+i}{T(1+x^2)}.
\]

Combining with (16), and using either sign of \(r\), gives for every centered charge \(\mu=\lambda+a/2\in P_n\), every \(r\geq0\), and every real \(x\),

\[
\begin{aligned}
0\leq{}&n+Cx^2-r|\operatorname{Re}((1-ix)v\mu)|
+(1+x^2)rB(v)\sqrt C\\
&+r^2\left[
\frac12\operatorname{Re}((1-ix)\kappa v^2)
+\frac{1+x^2}{4}B(v)^2\right],
\qquad C=\frac c{24}.
\end{aligned}
\tag{17}
\]

The quadratic coefficient must be nonnegative, since (17) holds for arbitrarily large \(r\). Minimizing in \(r\), then dividing by \(n\) and taking a charge-support limsup, gives

\[
A((1-ix)v)^2
\leq2\operatorname{Re}((1-ix)\kappa v^2)
+(1+x^2)B(v)^2.
\tag{18}
\]

Zero quadratic coefficient is covered by taking the corresponding limiting inequality. At \(x=0\), applying (18) to both \(v\) and \(iv\) gives equality:

\[
A(v)^2-B(v)^2=2\operatorname{Re}(\kappa v^2).
\tag{19}
\]

On its own, (19) would permit a nonelliptical fourfold-symmetric correction. The oblique parameter \(x\) removes it. Write

\[
f(\theta)=A(e^{i\theta})^2,
\qquad g(\theta)=f(\theta)-\operatorname{Re}(\kappa e^{2i\theta}).
\]

Set \(x=\tan\delta\) in (18), with \(|\delta|<\pi/2\), and use (19). Since \((1-ix)e^{i\theta}=\sqrt{1+x^2}e^{i(\theta-\delta)}\), one obtains

\[
g(\theta-\delta)\leq g(\theta).
\tag{20}
\]

The same inequality with the directions interchanged is the reverse inequality. Hence \(g\) is constant, say \(R\), proving (6). Nonnegativity of every squared support value gives \(R\geq|\kappa|\).

## Finite-grade envelope

Already (17) at \(x=0\), followed by (19), gives the useful weaker bound

\[
h_{P_n}(v)\leq\sqrt n\,A(v)+\sqrt C\,B(v),
\qquad
P_n\subset\sqrt n\,K+\sqrt C\,iK.
\tag{21}
\]

The sharper ellipse in (7) follows by keeping the target functional \(w=(1-ix)v\) fixed while varying \(x\) in (17). Put

\[
A=A(w),\quad B=B(w),\quad J=\operatorname{Im}(\kappa w^2),
\quad \Delta=A^2B^2-J^2=(R^2-|\kappa|^2)|w|^4.
\]

Using (6), the quadratic coefficient in (17) becomes \(A^2/4\). Minimization in \(r\) then gives, for every real \(x\),

\[
h_{P_n}(w)
\leq A\sqrt{n+Cx^2}
+\sqrt C\sqrt{B^2+2Jx+A^2x^2}.
\tag{22}
\]

For \(A,C>0\), set \(y=Ax\) and divide by \(\sqrt C\). The right side is

\[
\sqrt{y^2+A^2n/C}
+\sqrt{(y+J/A)^2+\Delta/A^2}.
\]

The reflection principle for the sum of two Euclidean distances makes its infimum the distance with the vertical components added. Squaring gives

\[
h_{P_n}(w)^2\leq A^2n+2\sqrt{Cn\Delta}+CB^2,
\tag{23}
\]

which is exactly (7). Boundary cases follow by continuity. After rotating the charge plane so that \(\kappa\geq0\) is real, this bounding ellipse has semiaxes

\[
\sqrt n\sqrt{R+\kappa}+\sqrt C\sqrt{R-\kappa},
\qquad
\sqrt n\sqrt{R-\kappa}+\sqrt C\sqrt{R+\kappa}.
\tag{24}
\]

## Why degeneracy excludes the anomaly

If \(K\) degenerates, there is a nonzero real-linear functional \(\ell(z)=\operatorname{Re}(vz)\) with \(A(v)=0\). Equation (21) then bounds \(\ell(\lambda+a/2)\) uniformly over every grade.

Simplicity upgrades this uniform bound to exact vanishing on the uncentered spectrum. [Li, *Simple vertex operator algebras are nondegenerate*, Proposition 2.6](https://arxiv.org/pdf/math/0204309#page=4), gives \(Y(s,z)t\ne0\) for nonzero states \(s,t\) in a simple VOA. For actual \(D\)-eigenvectors of charges \(\lambda,\lambda'\), every nonzero mode product has charge \(\lambda+\lambda'\). Therefore the spectrum is closed under addition; in particular \(m\lambda\) occurs for every positive integer \(m\). No estimate on the grade of that occurrence is needed here. The uniform transverse bound forces \(\ell(\lambda)=0\) for every eigencharge.

Thus the entire spectrum lies on one real line through zero. Rescale the current to make that line real and apply the accepted real-spectrum obstruction. It gives \(a=0\). If \(K=\{0\}\), the same argument in two independent directions gives zero spectrum and again zero anomaly. This proves

\[
a\ne0\quad\Longrightarrow\quad R>|\kappa|.
\tag{25}
\]

In particular, the complex-charge exception cannot consist of a real charge line with merely bounded or sub-square-root transverse fluctuations. More directly, (21) at \(n=0\), using the vacuum centered charge \(a/2\), gives

\[
|\operatorname{Re}(va)|\leq\sqrt{\frac c6}\,B(v).
\tag{26}
\]

For \(a=1\) and \(v=1\), a nonzero anomaly requires

\[
\limsup_{n\to\infty}\frac{
\max_{\lambda\in\Lambda_n}|\operatorname{Im}\lambda|}{\sqrt n}
\geq\sqrt{\frac6c}.
\tag{27}
\]

Thus the previous real-spectrum theorem extends, in particular, to currents whose imaginary eigenvalues are \(o(\sqrt n)\).

## Quantitative anomaly constraint and remaining bridge

At grade zero, (7) says \(P_0\subset\sqrt C\,iK\). Since \(a/2\in P_0\), the anomaly lies in \(\sqrt{c/6}\,iK\). When \(R>|\kappa|\), writing this ellipse inclusion with its inverse quadratic form gives (8), and elementary completion of the square gives (9). If \(\kappa\) is real and nonnegative and \(a=1\), it simplifies to

\[
R-\kappa\geq6/c.
\tag{28}
\]

The inequalities do not force the anomaly to vanish when \(R>|\kappa|\). They instead identify the unresolved alternative sharply: an anomalous current must have a two-dimensional asymptotic charge ellipse, genuine square-root transverse charge growth, and the quantitative width prescribed by (8). Full covariance has imposed an ellipse rather than an arbitrary charge body, but it has not produced a real-spectrum current inside the VOA. The existence of such a current, or a structural reason excluding this nondegenerate charge ellipse for the anomaly direction, remains the missing bridge.

No infinite-order module category, real form of the entire weight-one algebra, or algebraicity of the image of current zero modes is assumed in these deductions.

## Finite-moment limitation

The full analytic identity is essential to this argument. [The supporting modular-jet construction](complex-charge-modular-jet.md) shows that any prescribed finite set of charge moments can miss a nonzero anomaly. For \(M>N\) divisible by four and \(\zeta^M=1\), the formal trace

\[
F_N(z,\tau)=
\left(\sum_{j=0}^{M-1}e^{2\pi izr\zeta^j}\right)
\frac{E_4(\tau)^3}{\Delta(\tau)}
\tag{29}
\]

has finite positive integral multiplicities in every grade and centered charges \(r\zeta^j\), with anomaly parameter \(a=2r\ne0\). It satisfies every modular Taylor identity through order \(N\), and exact \(T\), \(-I\), and \(S\)-fixed-point identities, because its charge polynomial is \(M+O(z^M)\). It fails the global \(S\)-identity at order \(M\), so it is neither a counterexample to (6) nor a claimed VOA. A version retaining a local Frobenius ground algebra is recorded in the supporting note. This isolates the limitation of bounded moment calculations without weakening the full-covariance theorem above.
