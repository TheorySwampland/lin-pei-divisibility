# Charged inserted twisted mode

Author derivation, 2026-10-27, batch 43. The [entry](../ENTRY.md) was reread in full. This note applies the genuine twisted trace identity to the original charged coevaluation of [the inserted modular transform](charged-inserted-modular-transform.md). Its result is an exact relation retaining the regular product and every singular return. In the pure reflection sector, the odd-parity relation has no Ward coefficient at all. It therefore does not give a vanishing or an integral replacement for the charged Ward insertion.

## Actual parity source

Keep \(h=nm\), \(N=2h\), \(\mathcal T=A\otimes A\), \(r=1\otimes R\), \(J=(R\otimes R)\tau\), and \(Q=rJ\). The original primary top states are

\[
x_I\in(M_1)_h\otimes(M_{-1})_h,
\qquad
y^I\in(M_{-1})_h\otimes(M_1)_h,
\qquad B(x_I,y^J)=\delta_{IJ}.
\tag{1}
\]

Use the same square-bracket convention as the preceding note. For \(a\geq-1\), set

\[
\mathcal C_{P,a}=\sum_I(Px_I)[a]y^I,
\qquad
\mathcal W_{P,a}=\mathcal C_{P,a}+r\mathcal C_{P,a},
\qquad P\in\{Q,J\}.
\tag{2}
\]

Thus \(\mathcal C_{Q,0}=\mathcal C_Q(0)\) is the actual Ward state. For \(\epsilon\in\{1,-1\}\), take the **unnormalized** parity fields

\[
u_I^\epsilon=Qx_I+\epsilon Jx_I,
\qquad
v^{I,\epsilon}=y^I+\epsilon ry^I.
\tag{3}
\]

Since \(rQ=J\) and \(rJ=Q\), direct expansion gives

\[
\boxed{
\mathcal S_{\epsilon,a}
:=\sum_Iu_I^\epsilon[a]v^{I,\epsilon}
=\mathcal W_{Q,a}+\epsilon\mathcal W_{J,a}.}
\tag{4}
\]

There is no new pairing or factor \(1/2\) in (3)–(4). In particular the same original coevaluation occurs for both parities, including the regular index \(a=-1\). The bounds are

\[
\mathcal W_{Q,a}=0\quad(a\geq3h),
\qquad
\mathcal W_{J,a}=0\quad(a\geq2N).
\tag{5}
\]

The first follows from the charged output's minimum weight \(h\); the second is ordinary lower truncation for two weight-\(N\) states. The change to square brackets preserves these bounds for nonnegative indices.

## Twisted trace normalization

Let \(\zeta=\zeta_m\), and put

\[
g_j=\gamma^{-j}\otimes R,
\qquad
d_{k,\eta}=\gamma^{-k}\otimes R^\eta,
\qquad \eta\in\{0,1\}.
\tag{6}
\]

On an actual \(g_j\)-twisted module \(\mathcal M_j\), with a chosen lift \(\phi(d_{k,\eta})\), write

\[
T(v)=\operatorname{Tr}_{\mathcal M_j}
o_{g_j}(v)\phi(d_{k,\eta})q^{L_0-N}.
\tag{7}
\]

Only complex twisted modules are used in this identity; no integral order on \(\mathcal M_j\) is assumed. The source eigenvalues are

\[
g_ju_I^\epsilon=\mu_\epsilon^{-1}u_I^\epsilon,
\qquad
d_{k,\eta}u_I^\epsilon=\lambda_\epsilon^{-1}u_I^\epsilon,
\qquad
\mu_\epsilon=\epsilon\zeta^j,
\quad
\lambda_\epsilon=\epsilon^\eta\zeta^k.
\tag{8}
\]

The eigenvalues of \(v^{I,\epsilon}\) are the inverses of those in (8). If \(\mu=e^{2\pi i\alpha}\), \(0\leq\alpha<1\), the modes of \(u\) have indices in \(\alpha+\mathbb Z\). This is the convention of [Dong–Li–Mason, *Modular-invariance of trace functions in orbifold theory*, §3, (3.3)–(3.4) and Remark 3.1](https://arxiv.org/html/q-alg/9703016v2#S3); its sign differs from their earlier twisted-Zhu paper. Thus the two fractional mode grids are

\[
\alpha_+=\frac jm\pmod1,
\qquad
\alpha_-=\frac jm+\frac12\pmod1.
\tag{9}
\]

For \((\mu,\lambda)\ne(1,1)\), fix the normalization

\[
\begin{aligned}
\mathsf Q_0(\mu,\lambda;\tau)&=-1,\\
\mathsf Q_\ell(\mu,\lambda;\tau)
&=\frac1{(\ell-1)!}
\sum_{n\geq0}
\frac{\lambda(n+\alpha)^{\ell-1}q^{n+\alpha}}
{1-\lambda q^{n+\alpha}}\\
&\quad+\frac{(-1)^\ell}{(\ell-1)!}
\sum_{n\geq1}
\frac{\lambda^{-1}(n-\alpha)^{\ell-1}q^{n-\alpha}}
{1-\lambda^{-1}q^{n-\alpha}}
-\frac{B_\ell(\alpha)}{\ell!},
\qquad \ell\geq1.
\end{aligned}
\tag{10}
\]

At \(\alpha=0\), the \(n=0,\ell=1\) power is interpreted as \(1\). Formula (10) uses the positive-mode denominator also appearing in the proof of DLM Proposition 4.9. In [DLM, §5, (5.1), (5.4), and Theorem 8.1](https://arxiv.org/html/q-alg/9703016v2#S5), the invariant-pair identity \(T(u[0]v)=0\) is replaced, for a nontrivial eigenpair, by the relation with all \(\mathsf Q_\ell\), including \(\mathsf Q_0=-1\).

Applying that relation to (3), and then summing the original index \(I\), gives

\[
\boxed{
-T(\mathcal S_{\epsilon,-1})
+\sum_{\ell=1}^{2N}
\mathsf Q_\ell(\mu_\epsilon,\lambda_\epsilon;\tau)
T(\mathcal S_{\epsilon,\ell-1})=0.}
\tag{11}
\]

This applies whenever \((\mu_\epsilon,\lambda_\epsilon)\ne(1,1)\). In particular both parity relations apply for every \(j\ne0\). The upper limit \(2N\) includes the complete neutral vacuum return. All terms have total modular weight \(2N\).

## Retained regular return

The regular state in (11) is explicit:

\[
\mathcal C_{P,-1}
=\sum_I\operatorname{Res}_z
\frac{(1+z)^{N-1}}{\log(1+z)}
Y(Px_I,z)y^I.
\tag{12}
\]

Its leading kernel term is \(z^{-1}\). Consequently it contains \(\sum_I(Px_I)_{-1}y^I\), as well as the singular corrections from the rest of the kernel. It is not one of the singular-only polynomials \(\mathcal C_P(t)\). Equation (12) follows by setting \(z=e^w-1\) in \(\operatorname{Res}_w w^{-1}Y[Px_I,w]y^I\).

For \(j\ne0\), write

\[
A_\ell=\mathsf Q_\ell(\mu_+,\lambda_+)
+\mathsf Q_\ell(\mu_-,\lambda_-),
\qquad
B_\ell=\mathsf Q_\ell(\mu_+,\lambda_+)
-\mathsf Q_\ell(\mu_-,\lambda_-).
\tag{13}
\]

Adding and subtracting (11) yields the exact coupled return:

\[
\boxed{
\begin{aligned}
2T(\mathcal W_{Q,-1})
&=\sum_{\ell=1}^{2N}
\left(A_\ell T(\mathcal W_{Q,\ell-1})
+B_\ell T(\mathcal W_{J,\ell-1})\right),\\
2T(\mathcal W_{J,-1})
&=\sum_{\ell=1}^{2N}
\left(B_\ell T(\mathcal W_{Q,\ell-1})
+A_\ell T(\mathcal W_{J,\ell-1})\right).
\end{aligned}}
\tag{14}
\]

Thus solving for the charged Ward trace in this relation also requires actual regular and higher singular traces. The original conductor for the critical neutral return does not, by itself, supply those data.

## Pure reflection specialization

Take \(j=k=0\), with either \(\eta=0\) or \(\eta=1\). The plus fields have \((\mu_+,\lambda_+)=(1,1)\), so the invariant-pair identity gives

\[
T(\mathcal S_{+,0})
=T(\mathcal W_{Q,0})+T(\mathcal W_{J,0})=0.
\tag{15}
\]

For the minus fields, \(\mu_-=-1\) and \(\lambda_-=(-1)^\eta\). In (10), set \(\alpha=1/2\). Reindexing \(n\mapsto n-1\) in the second sum makes the two summation sequences equal; also \(B_{2a+1}(1/2)=0\). Therefore

\[
\boxed{
\mathsf Q_{2a+1}(-1,1;\tau)
=\mathsf Q_{2a+1}(-1,-1;\tau)=0
\qquad(a\geq0).}
\tag{16}
\]

The entire minus relation is consequently

\[
\boxed{
T(\mathcal S_{-,-1})
=\sum_{\ell=1}^{N}
\mathsf Q_{2\ell}(-1,(-1)^\eta;\tau)
T(\mathcal S_{-,2\ell-1}).}
\tag{17}
\]

In particular the coefficient of
\(T(\mathcal S_{-,0})=T(\mathcal W_{Q,0})-T(\mathcal W_{J,0})\)
is identically zero. Equation (17) imposes no additional Ward equation beyond (15). Its missing coefficient cannot be interpreted as vanishing of that Ward trace.

## All-grade mode form and arithmetic scope

There is also an elementary mode expression for the same source. Put

\[
\mathcal S_\epsilon(t)
=\sum_I\operatorname{Res}_z
(1+z)^{N+t-1}Y(u_I^\epsilon,z)v^{I,\epsilon}
=\mathcal W_Q(t)+\epsilon\mathcal W_J(t).
\tag{18}
\]

For every allowed \(s\in\alpha_\epsilon+\mathbb Z\), the twisted Jacobi commutator gives

\[
o_{g_j}(\mathcal S_\epsilon(s))
=\sum_I
\left[(u_I^\epsilon)_{N-1+s},
(v^{I,\epsilon})_{N-1-s}\right].
\tag{19}
\]

Taking the trace in (7), graded cyclicity gives the exact identity

\[
\boxed{
T(\mathcal S_\epsilon(s))
=(1-\lambda_\epsilon q^s)
\sum_I\operatorname{Tr}_{\mathcal M_j}
(u_I^\epsilon)_{N-1+s}
(v^{I,\epsilon})_{N-1-s}
\phi(d_{k,\eta})q^{L_0-N}.}
\tag{20}
\]

The factor follows because the second mode raises degree by \(s\) and has \(d_{k,\eta}\)-eigenvalue \(\lambda_\epsilon\). This is an identity on all grades, not an application of the lowest-space twisted Zhu algebra at the critical grade. When \(j\ne0\), neither mode grid contains \(s=0\); substituting a nonexistent fractional zero mode into (19) would therefore be invalid.

For these modules the grade-preserving mode still satisfies

\[
o_{g_j}(\mathcal W_{Q,0})
=2o_{g_j}(\mathcal C_{Q,0}),
\tag{21}
\]

because the first magnetic charge is zero and the \(r\)-odd component has no grade-preserving twisted mode. Equations (11), (14), (17), and (20) are complex identities with the original coevaluation. None identifies the right side of (21) with twice an integral trace at the original conductor. Obtaining that arithmetic statement still requires a relation or integral realization controlling the actual surviving regular and fractional-mode returns. The selected original target remains \([q^0]\Phi_{1,Q}(\tau;0)\); no doubled selector difference has replaced it here.
