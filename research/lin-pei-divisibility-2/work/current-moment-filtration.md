# Current moment identity and the socle filtration

Research date: 2026-10-23. This note records a distinct consequence of the higher-detector calculation. The moment identity holds at every stage of a finite socle annihilator filtration, not only at its first nonzero stage. It gives an integral semisimple current action on the ground algebra and an exact Heisenberg current satisfying the socle field equation. The latter connects this argument to global bosonization.

## Setting

Let \(H=\bigoplus_{n\geq0}H_n\) be a simple self-contragredient VOA, with nondegenerate invariant form \((\ ,\ )\). Assume that \(B=H_0\) is local Frobenius and \(B\ne\mathbb C\). Write \(\mathfrak m\) for its maximal ideal, \(\epsilon:B\to\mathbb C\) for the residue, and choose the socle generator \(b\) so that

\[
(b,x)=\epsilon(x)\qquad(x\in B).
\]

For currents define

\[
\eta(u,v)=\epsilon(u_1v),\qquad
\chi(v)=\epsilon(L_1v),\qquad
R=\operatorname{rad}\eta.
\tag{1}
\]

The zero modes preserve \(\mathfrak m\), and invariance gives

\[
v_0b=-\chi(v)b,\qquad (Tb,v)=\chi(v).
\tag{2}
\]

The form \(\eta\) is symmetric and invariant on the current Leibniz algebra, with \(TB\subseteq R\). In particular, \(R\) is a two-sided ideal. These are the standard low-weight identities of [Mason–Yamskulna, §4](https://arxiv.org/html/1310.0545v1#S4).

For every \(c\in B\), one has

\[
c_{-2}b=0.
\tag{3}
\]

Indeed, \((c_{-2}b,v)=(b,c_0v)=-(b,v_0c)=0\) for every \(v\in H_1\), because \(v_0c\in\mathfrak m\). Notice that \(\mathbf1_{-2}b=0\); it is \(b_{-2}\mathbf1\), with the arguments reversed, that equals \(Tb\).

## Moment identity

Fix \(k\geq2\), \(a\in\mathfrak m\), and a quasiprimary \(f\in H_k\). Assume only

\[
a_{-k}b=0.
\tag{4}
\]

Set

\[
q=a_{k-1}f,\qquad h=a_{k-2}f,\qquad
\ell_f(c)=\epsilon(c_{k-1}f).
\tag{5}
\]

Möbius covariance gives \(L_1h=-kq\). The exact identity is

\[
\boxed{\eta(h,v)=\ell_f(v_0a)\qquad(v\in H_1).}
\tag{6}
\]

Here is the calculation including the anomalous current terms. By the mode-adjoint formula and (3),

\[
\eta(h,v)=-(v,h_{-1}b).
\]

Equation (2) gives \(h_0b=k\epsilon(q)b\), so skew symmetry gives

\[
h_{-1}b=b_{-1}h+k\epsilon(q)Tb.
\]

Consequently,

\[
\eta(h,v)=-(a_{-k}b_{-1}v,f)-k\epsilon(q)\chi(v).
\tag{7}
\]

On the other hand,

\[
b_{-1}v=v_{-1}b+\chi(v)Tb,
\qquad
[v_{-1},a_{-k}]=(v_0a)_{-k-1}.
\]

Using (4) and \([T,a_{-k}]=k a_{-k-1}\), this yields

\[
a_{-k}b_{-1}v
=-(v_0a)_{-k-1}b-k\chi(v)a_{-k-1}b.
\tag{8}
\]

Finally, the adjoint formula for weight-zero states gives

\[
(c_{-k-1}b,f)=\ell_f(c).
\]

Substituting (8) in (7) cancels the two \(k\chi(v)\ell_f(a)\) terms and proves (6). No assumption that \(v_0b=0\), that \(q\) is a unit, or that \(k\) is globally minimal is needed.

## Filtration

For \(k\geq2\), define

\[
A_k=\{a\in\mathfrak m:\ a_{-j-1}b=0\text{ for }0\leq j<k\}.
\tag{9}
\]

The socle relation and (3) give \(A_2=\mathfrak m\). Every current zero mode preserves every \(A_k\): apply it to the defining vanishing relation and use (2).

The filtration terminates at zero. Indeed, the adjoint identity identifies its annihilator conditions with the vanishing of all lower-weight functionals \(\ell_f\). On \(B\), skew symmetry gives

\[
\ell_f(a)=(-1)^j\epsilon(o(f)a)\qquad(f\in H_j).
\tag{10}
\]

The top level \(B\) of the simple module \(H\) is a simple Zhu-algebra module; its image is \(\operatorname{End}_{\mathbb C}(B)\) by finite-dimensional density. Hence the functionals in (10), as \(f\) varies through the homogeneous states, separate \(B\). Finite dimensionality then implies \(A_K=0\) for some \(K\).

At the \(k\)-th step it suffices to use quasiprimary \(f\). Namely,

\[
H_k=\ker L_1\oplus T H_{k-1}\qquad(k\geq2),
\tag{11}
\]

and \(\ell_{Tu}(a)=(k-1)\ell_u(a)=0\) for \(a\in A_k\). For completeness, \(L_1T:H_{k-1}\to H_{k-1}\) is invertible: on the successive quotients of the filtration \(T^jH_{k-1-j}\), its diagonal factors are \((j+1)(2k-j-2)>0\), for \(0\leq j\leq k-1\). This proves (11).

Taking \(v=r\in R\) in (6) now proves

\[
\boxed{r_0A_k\subseteq A_{k+1}\qquad(r\in R).}
\tag{12}
\]

Thus every \(r_0\) is nilpotent on \(B\). Its eigenvalue on the socle is \(-\chi(r)\), so

\[
\boxed{R\subseteq\ker\chi.}
\tag{13}
\]

## Integral ground grading

Because of (13), the character \(\chi\) descends to \(H_1/R\). Choose \(z\in H_1\) whose class is its \(\eta\)-dual:

\[
\eta(z,v)=\chi(v)\qquad(v\in H_1).
\tag{14}
\]

The class of \(z\) is central: \(\chi\) vanishes on current commutators, and \(\eta\) is invariant. Applying (6) and \(L_1(a_{k-2}f)=-k a_{k-1}f\) gives

\[
\ell_f(z_0a)=-k\ell_f(a),\qquad
(z_0+k)A_k\subseteq A_{k+1}.
\tag{15}
\]

If \(A_K=0\), then \(\prod_{k=2}^{K-1}(z_0+k)\) annihilates \(\mathfrak m\). Its roots are distinct. Therefore \(z_0\) is semisimple on \(B\), with zero eigenspace \(\mathbb C\mathbf1\) and strictly negative integral spectrum on \(\mathfrak m\).

In particular, for an integer \(\nu\geq2\),

\[
z_0b=-\nu b,\qquad
\boxed{\chi(z)=\eta(z,z)=\nu.}
\tag{16}
\]

Thus \(-z_0\) supplies a positive integral grading of the local ground algebra, and its current class is nonisotropic. The conclusion is stronger than a scalar action on the first detected cotangent quotient: the whole finite filtration is essential to exclude an isotropic anomaly-dual class.

## Scalar normalization

The invertibility of \(D=z_0\) on \(\mathfrak m\) gives a further finite normalization. Write \(q=z_1z\), so \(\epsilon(q)=\nu\), and choose

\[
a=\tfrac12 D^{-1}(\nu\mathbf1-q)\in\mathfrak m,
\qquad u=z+Ta.
\tag{17}
\]

The elementary current identities give

\[
u_0=D,\qquad
u_1u=q+2Da=\nu\mathbf1,\qquad
u_0u=\tfrac12T(u_1u)=0.
\tag{18}
\]

Thus \(u\) is an actual nondegenerate Heisenberg current. In particular its modes satisfy \([u_m,u_n]=m\nu\delta_{m+n,0}I\).

Its anomaly can also be scalarized while preserving the grading. Since \(L_1Ta=0\), the state \(p=L_1u\) has residue \(\nu\). Put

\[
w=D^{-1}(p-\nu\mathbf1)\in\mathfrak m,
\qquad \omega'=\omega+\tfrac12T^2w.
\tag{19}
\]

The standard weight-zero conformal shift has the same \(T,L_0\), and central charge. Its changed operator on currents is \(L'_1=L_1+w_0\). Hence

\[
L'_1u=p-Dw=\nu\mathbf1,\qquad D\omega'=0.
\tag{20}
\]

## Socle field equation

The defining duality (14) also supplies an exact state identity. The mode-adjoint formula, together with (3), gives

\[
\eta(z,v)=-(z_{-1}b,v),\qquad
\chi(v)=(Tb,v)\qquad(v\in H_1).
\]

Nondegeneracy of the invariant form on \(H_1\) therefore implies

\[
\boxed{z_{-1}b=-Tb.}
\tag{21}
\]

The derivative correction in (17) preserves this equation, because \((Ta)_{-1}b=a_{-2}b=0\). Hence the current \(h=-u\), relative to the conformal vector in (19), satisfies

\[
\boxed{
Tb=h_{-1}b,\qquad h_0b=\nu b,\qquad
h_1h=\nu\mathbf1,\qquad L'_1h=-\nu\mathbf1.
}
\tag{22}
\]

Thus the filtration argument supplies the exact socle field equation required by the general criterion in [socle bosonization](socle-bosonization.md). Global current semisimplicity and integral spectrum are obtained there from the dressed socle field; that quantization proof is not repeated in this note. This construction supplies the criterion directly, independently of the first-self-OPE construction in that note.
