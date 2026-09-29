# Order-eight fixed-kernel content

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) were read, and the Markdown skill is applied. This note studies the difference between the full fixed lattice and the kernel of its shift character. It supplements the [order-eight defect calculation](lattice-order-eight-defect.md) without changing that note's hypothesis.

## Result

The hypothesis that the surviving fixed kernel has pairing content eight does **not** imply the bound \(D\ge4\), even for odd \(n\), actual order eight, and type zero. There is an explicit example on \(V_{E_8^9}\) with

\[
\boxed{n=3,\quad D=1,\quad
K\cong E_8(8)\perp\langle4\rangle^2,\quad
K_0\cong E_8(8)\perp\langle8\rangle^2.}
\tag{1}
\]

Here \(E_8(8)\) means that the bilinear form on \(E_8\) is multiplied by eight. Thus the full fixed lattice has content four, while \(K_0\) has content eight and index two in \(K\). The four odd twisted sectors each have lowest conformal weight three and ground dimension four. Their canonical grade-three contribution is therefore 16.

This is a counterexample to the proposed auxiliary bound on \(D\), not to Lin–Pei divisibility. It also illustrates why \(D\), the scalar factor in a twisted character, must be distinguished from the actual ground dimension: the shifted momentum coset contributes four shortest vectors.

The assertion concerns the displayed lattice presentation. Its last-factor isometry lies in the \(E_8\) Weyl group, so that factor is not chamber-preserving. The example does not refute a further claim restricted to the chamber-preserving representatives in the [normal-form theorem](lattice-normal-form.md). The eight-cycle still gives the full action genuine outer order eight.

## Exact lift condition

Let \(L\) be even unimodular, let \(\nu\) have order eight, and write

\[
K=L^\nu,\qquad
g=\widehat\nu e^{2\pi i h_0},\qquad
h\in K\otimes\mathbb Q,\qquad
\chi(k)=e^{2\pi iB(h,k)}.
\]

The standard lift may have order sixteen. Put \(T_8=1+\nu+\cdots+\nu^7\). Primitivity and unimodularity give

\[
T_8(L)=8K^*.
\]

For \(v=T_8\lambda\), direct expansion gives

\[
\frac{B(v,v)}8
=B(\lambda,\lambda)
+2\sum_{j=1}^{3}B(\lambda,\nu^j\lambda)
+B(\lambda,\nu^4\lambda).
\]

The exact standard-lift formula in [Gemünden–Keller, Theorem 3.3, equation (11)](https://arxiv.org/html/1802.10581v1#S3.SS2) and commutation with the fixed shift therefore give

\[
\boxed{g^8=1\quad\Longleftrightarrow\quad
\chi(v)=(-1)^{B(v,v)/8}\quad(v\in8K^*).}
\tag{2}
\]

The exponent on the right is an integer. Since the underlying isometry has order eight, \(g^8=1\) already means that \(g\) has actual order eight. Restricting to \(V_K\) also gives \(\chi^8=1\). Replacing (2) by triviality of \(\chi\) on \(8K^*\) would incorrectly omit possible cancellation of lift doubling.

## Integral matrix test

Suppose \(K_0=\ker\chi\) has pairing content divisible by eight. Write \(q=[K:K_0]\), so \(q\mid8\). An adapted basis has

\[
K_0=\langle q e_0,e_1,\ldots,e_{r-1}\rangle,
\qquad \chi(e_0)=e^{2\pi i/q},\quad \chi(e_i)=1\ (i>0).
\]

Its Gram matrix has the form

\[
G=\begin{pmatrix}a&v^T\\v&H\end{pmatrix},
\qquad
a\in2\mathbb Z,\quad
H\equiv0\pmod8,\quad qv\equiv0\pmod8,\quad q^2a\equiv0\pmod8.
\tag{3}
\]

The discriminant exponent divides eight, so \(F=8G^{-1}\) is integral. Applying (2) to the vectors \(8G^{-1}z\), with \(z\in\mathbb Z^r\), gives the exact finite test

\[
\boxed{\frac{2F_{0j}}q\in\mathbb Z,
\qquad
\frac{2F_{0j}}q\equiv F_{jj}\pmod2
\quad(0\le j<r).}
\tag{4}
\]

Indeed the two sides of the parity identity for a general \(z\) are \(2e_0^TFz/q\) and \(z^TFz\); the latter reduces to \(\sum_jF_{jj}z_j\) modulo two. Thus checking the basis vectors is sufficient. Conditions (3) and (4) separate the kernel-content restriction from the actual lift-order restriction.

There can be at most two Smith factors of \(G\) smaller than eight. One quick proof works modulo eight: every column except the first lies in the cyclic module \((\mathbb Z/8\mathbb Z)e_0\), and those columns generate a cyclic submodule. Together with the first column, they generate the image using at most two elements. The Smith decomposition then permits at most two nonzero cyclic summands in that image. Since every Smith factor divides eight, at least \(r-2\) factors equal eight.

In particular, if \(q_8\) counts the factors equal to eight, then

\[
q_8\ge r-2.
\tag{5}
\]

Together with the independently reviewed [bound \(q_8\le\min(t,s,u)\)](lattice-order-eight-defect.md#order-eight-smith-factor), this restricts small-defect cases but does not rule out (1).

The possible exceptional Smith factors and character orders admit the following sharper necessary classification. Every unlisted Smith factor equals eight.

| Full content of \(K\) | Smith factors smaller than eight | \(q=[K:K_0]\) | \(v_2(\det K)\) |
| --- | --- | --- | --- |
| \(1\) | \(1,1\) | \(8\) | \(3r-6\) |
| \(2\) | \(2\) | \(2\) or \(4\) | \(3r-2\) |
| \(2\) | \(2,2\) | \(4\) | \(3r-4\) |
| \(4\) | \(4\) | \(2\) | \(3r-1\) |
| \(4\) | \(4,4\) | \(2\) | \(3r-2\) |

For the character bound, if the full content is \(2^e\), with \(e=0,1,2\), then

\[
2^{3-e}K\subseteq8K^*,\qquad
\frac{B(2^{3-e}x,2^{3-e}x)}8
=2^{3-2e}B(x,x)\in2\mathbb Z.
\]

Equation (2) forces \(q\mid2^{3-e}\). Evenness makes the rank of \(G\bmod2\) even, so a Smith factor one must occur twice. The only remaining mixed possibility is \(2,4\). Over \(\mathbb Z_2\), it would give a summand \(\langle2\varepsilon\rangle\perp\langle4\eta\rangle\), with \(\varepsilon,\eta\) units, and a remaining block divisible by eight. Every vector of norm divisible by eight must have both displayed coordinates even. Thus \(K_0\bmod2\) would have codimension at least two, contradicting the cyclic quotient. Finally, for content two and \(q=2\), (3) has \(v\equiv0\pmod4\) and \(a\equiv2\pmod4\); eliminating this first entry leaves a block divisible by eight, so only a single exceptional factor two is possible. These observations give the table.

The table supplies necessary lattice and character data. It does not assert that every row or every positive Gram matrix in a row occurs as a fixed lattice of an actual order-eight isometry.

## Rank-eight factor

Use the concrete realization

\[
E_8=D_8\cup\left(D_8+\tfrac12(1,\ldots,1)\right),
\qquad
D_8=\{x\in\mathbb Z^8:\textstyle\sum_i x_i\in2\mathbb Z\}.
\]

Define the signed permutation

\[
\mu(x_1,\ldots,x_8)
=(x_4,x_1,x_2,x_3,x_5,-x_7,x_6,-x_8).
\tag{6}
\]

It has a positive four-cycle, one fixed coordinate, a negative two-cycle, and a negative one-cycle. The two sign changes preserve both cosets in the displayed realization of \(E_8\). Thus \(\mu\) is an actual lattice isometry of order four, with multiplicities

\[
(r_\mu,t_\mu,s_\mu)=(2,2,2).
\]

A fixed real vector has coordinates \((a,a,a,a,b,0,0,0)\). The half-integral coset cannot contain such a vector. In the integral coset, the even coordinate sum forces \(b\) to be even. Hence

\[
K_\mu=\mathbb Ze\perp\mathbb Zf,\qquad
e=(1,1,1,1,0,0,0,0),\qquad
f=(0,0,0,0,2,0,0,0),
\]

\[
B(e,e)=B(f,f)=4,\qquad B(e,f)=0,
\qquad K_\mu^*=\tfrac14K_\mu.
\tag{7}
\]

Set

\[
h=\frac{e+f}{8},\qquad
g_\mu=\widehat\mu e^{2\pi i h_0}.
\tag{8}
\]

The shift character on \(K_\mu\) is \(\chi(xe+yf)=(-1)^{x+y}\). Its kernel is generated by \(e+f,e-f\), whose Gram matrix is \(8I_2\).

## Cancellation and conformal weight

The fourth-power cancellation is exact. Put \(T_4=1+\mu+\mu^2+\mu^3\). Equation (7) gives \(T_4(E_8)=4K_\mu^*=K_\mu\). If \(v=T_4\lambda=xe+yf\), then

\[
B(\lambda,\mu^2\lambda)
\equiv\frac{B(v,v)}4
=x^2+y^2
\equiv x+y\pmod2.
\]

The shift contributes \(e^{2\pi iB(h,v)}=(-1)^{x+y}\), cancelling the standard lift's fourth-power sign on every lattice state. Thus \(g_\mu^4=1\); its Heisenberg action has order four, so its actual order is four. The unshifted standard lift has order eight: for example, \(\lambda=(1,0,0,0,1,0,0,0)\in E_8\) has \(B(\lambda,\mu^2\lambda)=1\).

The moving oscillator energy is

\[
\rho_{\mathrm{osc},\mu}
=\frac{t_\mu}{16}+\frac{3s_\mu}{32}
=\frac5{16}.
\]

The shifted momentum coset is

\[
K_\mu^*-h
=\left\{\frac{(2a-1)e+(2b-1)f}{8}:a,b\in\mathbb Z\right\}.
\tag{9}
\]

Its minimum energy is \(1/16\), attained at the four vectors \((\pm e\pm f)/8\). Consequently

\[
\rho_{g_\mu}=\frac38.
\tag{10}
\]

The factor \(g_\mu\) is of type two at order four; no separate type-zero orbifold of this rank-eight factor is invoked. The full order-eight tensor product below has type zero.

## Order-eight example

Let \(\pi\) cyclically permute eight copies of \(E_8\), and use its ordinary tensor permutation lift \(p\). Define

\[
L=E_8^8\perp E_8,
\qquad \nu=\pi\perp\mu,
\qquad g=p\otimes g_\mu.
\tag{11}
\]

The first factor has actual order eight. Its eigenvalue multiplicities are \(r=t=s=u=8\), its fixed lattice is \(E_8(8)\), and its oscillator energy is \(21/8\). Its momentum minimum and defect exponent are zero. Therefore

\[
\begin{gathered}
\operatorname{rank}L=72,\quad n=3,\quad
(r,t,s,u)=(10,10,10,8),\\
K=E_8(8)\perp\langle4\rangle^2,
\quad \det K=2^{28},\\
K_0=E_8(8)\perp\langle8\rangle^2,
\quad [K:K_0]=2,\\
D=2^{(t+s+u-28)/2}=1,\qquad
\rho_g=\frac{21}8+\frac38=3.
\end{gathered}
\tag{12}
\]

Thus \(g\) has actual order eight and type zero. All nonidentity powers have positive moving oscillator energy, so the canonical holomorphic cyclic orbifold exists by [EMS, Theorem 5.16](https://arxiv.org/html/1507.08142v3#S5).

The character \(\chi\) on the full \(K\) has order two, so \(2h\in K^*\) and all four odd shifted momentum cosets agree. Their moving spectra agree as well. Each odd twisted module has its lowest weight exactly at grade three, with four ground states. For odd \(j\), the type-zero conformal form \(q(j,k)=jk/8\) permits integer weight only for \(k=0\). Hence all these ground states belong to the canonical summand \(X_{j0}\), and

\[
\boxed{\dim(X_{10})_3=\dim(X_{30})_3
=\dim(X_{50})_3=\dim(X_{70})_3=4,
\qquad E=16.}
\tag{13}
\]

## Companion with defect two

A nearby example realizes \(D=2\) under the same kernel-content hypothesis. On the last \(E_8\), replace (6) by a negative two-cycle on coordinates 1–2, a negative two-cycle on coordinates 3–4, and a positive four-cycle on coordinates 5–8. Its fixed lattice is \(\mathbb Ze'\), where \(e'=(0,0,0,0,1,1,1,1)\) has norm four, and its multiplicities are \((r,t,s)=(1,1,3)\).

The shift \(h'=e'/8\) cancels the fourth power of its standard lift by the same norm identity. The resulting actual order-four factor has oscillator energy \(11/32\), momentum minimum \(1/32\), and lowest weight \(3/8\). Tensoring with the same eight-cycle gives

\[
\begin{gathered}
n=3,\quad (r,t,s,u)=(9,9,11,8),\quad
K=E_8(8)\perp\langle4\rangle,\\
K_0=E_8(8)\perp\langle16\rangle,\quad
\det K=2^{26},\quad D=2,\quad\rho_g=3.
\end{gathered}
\tag{14}
\]

There are two shortest shifted momenta, so its ground dimension is again four and its total odd canonical contribution is again \(E=16\).

## Boundary and review

The full-content-eight hypothesis in the existing defect theorem cannot be replaced by a condition on \(K_0\). In both examples, the full fixed lattice has content four and the character kernel has content eight; the scalar defects are respectively one and two. The character kernel still controls surviving integral currents, while the defect formula uses the determinant of the full fixed lattice. These are distinct inputs.

The `gaussian_subspace` reviewer independently passed the first example, including preservation of \(E_8\), the fixed lattice, actual lift cancellation, type, determinant, four shortest momenta, and the canonical odd-sector selection. It independently discovered and checked the second example, and passed the exact matrix criterion and necessary Smith table. Its whole-note readback passed after one clarification of the two-generator argument; the chamber-preserving qualification was also checked. A separate exact rational calculation checked preservation of all 240 \(E_8\) roots by (6), the fourth power, and the cancellation character on the root generators. No classification of all realizable isometries or all type-zero content jumps is claimed here. Final focused review status: **PASS**.
