# Odd screening on the full critical BRST sector

The odd screening has an explicit finite action on all of \(V_n\), including Virasoro descendants. Its action is not universally the primary scalar \(2n/45\). On the first descendant of a weight-\(n-1\) primary, the induced scalar in the specified gauges is
\[
\frac{(n-1)(45-2n)}{45}.
\]
The formulas below give every higher descendant correction by finite residues and a recursive universal Virasoro operator. They keep the original relative BRST complex and its index \(D=\dim V_n\); no screening cone or new differential is introduced.

Throughout, \(n\ge3\) is odd, \(c_V=24n\), and \(V\) is an eligible complex VOA. No unitarity is required. The new derivation has not received an independent proof review.

## Original screening

Use the notation of [the screening construction](brst-screening-repair.md):
\[
Q=e+(n-1)f,\quad (e,f)=1,\quad e^2=f^2=0,\quad
\alpha_+=e+2(n-1)f,\quad \alpha_-=(n-1)f.
\]
Put
\[
t=n-1,\qquad b=\frac{n+1}{2},\qquad
s=-e+bf,\qquad k=\frac{3n-1}{2}.
\]
The screening is
\[
S_{\rm odd}=\sigma_0(e^{-f})_0^k,
\]
where
\[
\begin{aligned}
\sigma={}&(T\omega)\otimes e^s+\frac43\omega\otimes f_{-1}e^s\\
&+\mathbf1\otimes\left[
\frac{16n}{5}(f_{-3}+f_{-2}f_{-1})
+\frac{32n}{45}f_{-1}^3\right]e^s.
\end{aligned}
\tag{1}
\]
Its ghost degree is zero and its momentum is \(-Q\). The common cocycle factor along the indicated screening path is normalized to one, as in the source note.

## Universal physical lift

Let \(F_r\) be a formal variable representing the source oscillator \(f_{-r}\), of oscillator level \(r\). On every source sector with \(e\)-coordinate one, the positive auxiliary Virasoro operators restricted to polynomials in the \(F_r\) are
\[
D_m=\sum_{j\ge1}(m+j)F_j\frac{\partial}{\partial F_{m+j}}
-m^2\frac{\partial}{\partial F_m},\qquad m\ge1.
\tag{2}
\]
The second term uses \((f,\alpha)=1\) and \((f,Q)=1\).

There is a unique universal formal operator
\[
U(F)=\sum_\lambda F^\lambda U_\lambda,\qquad U_\varnothing=I,
\tag{3}
\]
such that
\[
\boxed{D_mU=-L_mU\qquad(m\ge1).}
\tag{4}
\]
Here \(U_\lambda\) is a rational linear combination of words in positive Virasoro modes of total mode number \(|\lambda|\). If \(\lambda\) has multiplicities \(k_r(\lambda)\), then \(F^\lambda=\prod_rF_r^{k_r(\lambda)}\), and \(|\lambda|=\sum_r r k_r(\lambda)\).

The coefficients are given by the finite recurrence
\[
\boxed{
U_{\lambda\cup m}
=
\frac{
L_mU_\lambda+
\displaystyle\sum_{j:k_j(\lambda)>0}
(m+j)\bigl(k_{m+j}(\lambda)+1\bigr)
U_{(\lambda\setminus j)\cup(m+j)}
}{
m^2\bigl(k_m(\lambda)+1\bigr)
}.}
\tag{5}
\]
Every coefficient on the right has fewer parts than \(\lambda\cup m\). Thus the recurrence is well founded even though some terms have the same total mode number. Its first values are
\[
U_{(1)}=L_1,\qquad
U_{(2)}=\frac14L_2,\qquad
U_{(1,1)}=\frac12L_1^2+\frac14L_2.
\tag{6}
\]

For an existence certificate for all the compatible equations (4), put
\[
A_F(z)=\sum_{r\ge1}\frac{F_r}{r}z^r,\qquad
x_F(z)=z\exp\left(\int_0^z\frac{\exp(-A_F(w))-1}{w}\,dw\right).
\tag{7}
\]
The integral is a formal power-series integral. Direct differentiation gives
\[
D_mx_F(z)=z^{m+1}x'_F(z).
\]
Apply the positive-coordinate Virasoro representation with convention
\(R(x\circ\phi)=R(\phi)R(x)\) and infinitesimal action
\(R(z+\varepsilon z^{m+1})=I-\varepsilon L_m\).
Then \(U(F)=R(x_F)\) satisfies (4). There is no central term in this positive-mode representation. The change of variables \(F\mapsto x_F\) is invertible over \(\mathbb Q\), proving uniqueness.

For \(v\in V_n\), the source physical lift is
\[
\iota_+(v)=c_1\,U(F)v\otimes e^{\alpha_+}.
\tag{8}
\]
Equation (4) is precisely its positive Virasoro constraint. Each term has total matter weight one, so (8) is BRST closed. Only \(|\lambda|\le n\) can act nontrivially.

The null screenings \((e^{-f})_0^k\) act as the identity on this oscillator polynomial, changing only its momentum to
\[
\alpha'=e+\frac{n-3}{2}f.
\tag{9}
\]
Indeed, they have pairing \(-1\) with every intermediate ground momentum, and the \(f\)-oscillators have no contraction with \(e^{-f}\).

## Target lift and exact projection

The normalized target null oscillator is
\[
G_r=\frac{e_{-r}}t.
\]
It satisfies \((e/t,Q)=1\) and \((e/t,\alpha_-)=1\). Consequently
\[
\iota_-(v)=c_1\,U(G)v\otimes e^{\alpha_-}
\tag{10}
\]
is the analogous target physical lift.

Both (8) and (10) induce isomorphisms
\[
V_n\simeq H^1_{\rm rel}(\alpha_\pm).
\]
For example, the relevant light-cone quartet coefficients are \(-m\), up to the harmless nonzero normalization \(t\), for every \(m\ne0\); the algebraic contraction leaves exactly \(V_n\) in ghost number one. The source argument and its primary reference are recorded in [the screening note](brst-screening-repair.md#critical-relative-cohomology).

There is also a direct injectivity check that identifies the projection normalization. Pair the source lift with its BPZ-dual sector, using the same null oscillator \(f\) on both sides. Since \(f^2=0\), only the leading oscillator-free terms pair, giving the original invariant form on \(V_n\). The same applies to the target using \(e/t\). No Gram inverse of \(V_n\) is required.

Let an arbitrary ghost-\(c_1\) target physical state have polynomial coefficients in the two auxiliary oscillator directions. To calculate its class in the target gauge, first set all \(e_{-r}\) in this state to zero and write the result as
\[
\sum_\lambda F^\lambda y_\lambda.
\]
The exact target projection is
\[
\boxed{
\pi_-\left(\sum_\lambda F^\lambda y_\lambda\right)
=
\sum_\lambda
\frac{(-1)^{\ell(\lambda)}z_\lambda}{t^{\ell(\lambda)}}
\,U_\lambda^\dagger y_\lambda,
\qquad
z_\lambda=\prod_r r^{k_r(\lambda)}k_r(\lambda)!.
}
\tag{11}
\]
Here \(\ell(\lambda)=\sum_r k_r(\lambda)\), and \(\dagger\) reverses words and sends \(L_m\) to \(L_{-m}\).

To prove (11), pair with the dual target physical lift \(U(G)w\). Terms containing an \(e\)-oscillator in the first state pair to zero. The remaining oscillator pairing is
\[
B(F^\lambda,G^\mu)
=\delta_{\lambda\mu}
\frac{(-1)^{\ell(\lambda)}z_\lambda}{t^{\ell(\lambda)}}.
\]
Moving \(U_\lambda\) through the invariant form on \(V\) gives (11). The BRST-invariant pairing descends to cohomology, and the target gauge pairing is the nondegenerate form on \(V_n\), so this determines the class exactly.

For example,
\[
\begin{aligned}
\pi_-(F_1y)&=-\frac1tL_{-1}y,\\
\pi_-(F_2y)&=-\frac1{2t}L_{-2}y,\\
\pi_-(F_1^2y)&=\frac1{t^2}
\left(L_{-1}^2+\frac12L_{-2}\right)y.
\end{aligned}
\tag{12}
\]

## Full finite residue formula

Define
\[
f_F(z)=z^{-1}+\sum_{r\ge1}F_rz^{r-1},
\qquad T_V(z)=\sum_{m\in\mathbb Z}L_mz^{-m-2},
\]
and
\[
K_F(z)=\frac{16n}{5}
\left(\frac12f_F''(z)+f_F'(z)f_F(z)\right)
+\frac{32n}{45}f_F(z)^3.
\tag{13}
\]
In \(U(F+z^{-\bullet})\), replace every \(F_r\) by \(F_r+z^{-r}\).

After the null screenings and after setting the target \(e\)-oscillators to zero, the entire output of \(\sigma_0\) is the operator-valued polynomial
\[
\boxed{
Y_n(F)=\operatorname{Res}_{z}
z^2\exp\bigl(bA_F(z)\bigr)
\left[
\partial_zT_V(z)+\frac43f_F(z)T_V(z)+K_F(z)
\right]
U(F+z^{-\bullet}).
}
\tag{14}
\]
The stress modes act on the coefficients of \(U\) to their right. Thus the induced operator on the full original critical space is
\[
\boxed{
\mathcal S_n
=
\sum_{|\lambda|\le n}
\frac{(-1)^{\ell(\lambda)}z_\lambda}{(n-1)^{\ell(\lambda)}}
U_\lambda^\dagger\,[F^\lambda]Y_n(F)
\quad\text{on }V_n.
}
\tag{15}
\]

Every quantity in (15) is specified by (5) and (13)–(14). The formula has no uncomputed physical projection or omitted longitudinal remainder. It is a universal rational Virasoro operator, valid on the actual \(V_n\).

The four ingredients of (14) follow directly from the lattice vertex operator:

* \((s,\alpha')=2\) gives \(z^2\).
* The surviving creation exponential is \(\exp(bA_F(z))\).
* Since \((s,f)=-1\), the annihilation exponential replaces \(F_r\) by \(F_r+z^{-r}\).
* The source \(f_0\)-eigenvalue is one, so normal-ordered \(f\)-fields act as \(f_F(z)\).

All sums are finite on \(V_n\). Positive Virasoro words lower the \(V\)-weight, so \(U_\lambda v=0\) for \(|\lambda|>n\). In the residue, the allowed input and output weights imply that it suffices to retain oscillator level at most \(n\) and stress modes \(-n\le m\le n\). The target projection then raises exactly the oscillator weight removed.

## First descendant correction

The critical-primary action is recovered immediately:
\[
L_m v=0\ (m>0),\quad v\in V_n
\quad\Longrightarrow\quad
\mathcal S_n v=\lambda_0v,\qquad
\lambda_0=\frac{2n}{45}.
\tag{16}
\]

Now let \(u\) be a primary of weight \(h=n-1\), and put \(v=L_{-1}u\). The full source lift is
\[
v+2h\,uF_1.
\]
Before projection, (14), with the target \(e\)-oscillator restored, gives
\[
\begin{aligned}
S_{\rm odd}\iota_+(v)
=c_1\Bigg[
&\frac{32n-30}{45}\,v
+\frac{2h(45-2n)}{45}\,u e_{-1}\\
&+\frac{h(2n^2-15n+15)}{45}\,u f_{-1}
\Bigg]\otimes e^{\alpha_-}.
\end{aligned}
\tag{17}
\]
Its target \(L_1\)-constraint is zero; all higher constraints vanish by degree.

The physical null at this level is
\[
v+h\,u f_{-1},
\]
the translation of the weight-zero primary \(u\otimes e^{\alpha_-}\). Subtracting its multiple from (17) gives
\[
\boxed{
\mathcal S_n(L_{-1}u)=\lambda_1L_{-1}u,\qquad
\lambda_1=\frac{(n-1)(45-2n)}{45}.
}
\tag{18}
\]
The target representative is \(\lambda_1(v+2u e_{-1})\). This agrees with (11).

Thus a longitudinal correction survives on every such actual primary summand. The formula is conditional only on the presence of that summand in \(V\); it does not assert that every eligible VOA has a primary in weight \(n-1\). In particular, it gives no counterexample to Lin–Pei.

In universal positive-mode normal order, the first terms of (15) are
\[
\mathcal S_n
=
\frac{2n}{45}I
+\frac{-2n^2+45n-45}{90(n-1)}L_{-1}L_1
+\text{terms of total positive-mode number at least two}.
\tag{19}
\]
The higher terms are precisely the finite coefficient formula (15), not a discarded error term. Equation (19) only isolates its first correction for readability.

## Denominator at two three and five

No scalar renormalization has been made: (15) retains the \(2n/45\) primary normalization.

The first two eigenvalues have exact valuations
\[
\begin{array}{c|c|c}
&\lambda_0&\lambda_1\\ \hline
v_2&1&v_2(n-1)\\
v_3&v_3(n)-2&v_3(n-1)+v_3(45-2n)-2\\
v_5&v_5(n)-1&v_5(n-1)+v_5(45-2n)-1.
\end{array}
\tag{20}
\]
For \(3\nmid n\), the second entry at three is \(v_3(n-1)-2\). For \(5\nmid n\), the analogous entry at five is \(v_5(n-1)-1\).

There is a completely finite denominator bound for the entire formula. Choose a fixed PBW order for positive Virasoro words, and let \(d_n\) be the least common multiple of the denominators of all coefficients of \(U_\lambda\) with \(|\lambda|\le n\), calculated by (5). Then
\[
\boxed{
45\,n!\,(n-1)^n d_n^2\,\mathcal S_n
}
\tag{21}
\]
has integer coefficients in the Virasoro enveloping algebra when acting in degree \(n\). The proof uses the two copies of \(U\), the target factors \((n-1)^{-\ell(\lambda)}\), and the coefficient denominator \(z_\lambda\mid n!\) in \(\exp(bA_F)\). After multiplying the screening by \(45\), its displayed coefficients and differentiated oscillator polynomials are integral.

Consequently the coefficient loss at a prime \(p\) is bounded by
\[
v_p(45)+v_p(n!)+n\,v_p(n-1)+2v_p(d_n).
\]
This is an explicit conservative bound, not a sharp conductor claim for a chosen integral form of \(V_n\). Actual cancellations can improve it; (20) already illustrates that distinction. Formula (15) retains the exact coefficients and therefore permits a sharper selected trace computation without changing the normalization.

## Consequence for the research route

The missing descendant action has been replaced by the finite universal operator (15). It preserves the original BRST sectors and index and requires no inverse Gram matrix of the critical VOA space. The screening is nevertheless not universally scalar under these gauges, and its rational coefficients do not prove the arithmetic integrality needed for Lin–Pei. A trace argument must use the complete operator, including terms such as (19), and justify the required integral normalization.
