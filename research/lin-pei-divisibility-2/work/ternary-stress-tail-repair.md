# Ternary stress tail repair

Research date: 2026-10-23. The [entry](../ENTRY.md) was reread in full for the continuation from clean `516ca1c`. This is an author construction using the actual coordinate hull, not a PBW-lattice replacement or a family scan. It gives two substantive conclusions. The first selected stress-current line has a full-distribution-invariant completed correction with zero constant sewing coefficient, already in the smaller module \(K\). Two further proposed scalar certificates fail because explicit integral negative-flow states detect their retained endpoints at every sufficiently large power-of-three grade. The full global Ward system remains unresolved. The inputs are the [completed translation invariant](completed-translation-invariant.md), the [global Ward relation](global-ward-translation-relation.md), and the [actual negative coordinate flow](saturated-virasoro-invariant.md#the-surviving-cubic-state-and-all-of-its-modes).

## Module and detector

Work above three with \(3\nmid n\), \(V_2=F\omega\), \(\kappa=12n\), \(\nu=n/12\), and the accepted actual lattices. Put

\[
K=\nu I/A\subseteq H_I,\qquad
K^\vee=U/(A+3U),\qquad 3K=0.
\tag{A1}
\]

The formula for the dual follows from \(I=A\cap3U\), hence \(I^\#=U+\frac13A\); its annihilator in \(U\) under the linking is \(A+3U\). The natural map \(W_\nu=U/(A+C)\to K^\vee\) is surjective because \(C\subseteq3U\).

The full translation quotient of \(K^\vee\) is the filtered direct limit of its grades \(P=3^r\). For a finite positive state \(v=\sum v_b\), its transport is

\[
\Xi_P(v)=\sum_b c(P,b)^{-1}T^{(P-b)}v_b,
\qquad c(P,b)=(-1)^{P-b}\binom{P-1}{b-1}.
\tag{A2}
\]

Every normalizer is one modulo three. The dual of this direct limit is exactly \((\widehat K)^{\widehat{\mathbb G}_m}\), by the completed-translation theorem.

For \(P=3^r\), set

\[
m=(P-1)/2,\qquad
w_m=L_{-2}^m\mathbf1/m!\in A,
\qquad x_P=Tw_m\in I_P.
\tag{A3}
\]

The integral negative flow supplies every \(w_m\), and ordinary translation kills \(A/I\), giving the last inclusion. Thus \(\nu x_P\in K_P\) is an actual allowed probe. These probes need not be compatible as a tower. Nonzero pairing at every cofinal stage nevertheless proves that a transported class never becomes zero.

For a finite Virasoro state \(M\), define the connected coefficients by

\[
B((e^TM)_{2m+1},Tw_m)
=\kappa F_{M,m}+\kappa^2G_{M,m},
\qquad F_M(s)=\sum_mF_{M,m}s^m.
\tag{A4}
\]

This notation is coefficientwise finite, involving a fixed finite state and one fixed output grade. Every coefficient lies in \(\mathbb Z[1/2]\). The direct kernel derivation is given below. The \(\kappa^2\) contribution is integral in every linking evaluation used here.

The three actual endpoint detections are

\[
\begin{array}{c|c|c}
\text{endpoint }v&\langle\Xi_{3^r}(v),\nu x_{3^r}\rangle&\text{range}\\ \hline
S_2&(-1)^r\nu\pmod S&r\ge2\\
S_3&(-1)^rn^2/3\pmod S&r\ge3\\
D_{w_2}^{+}&(-1)^{r+1}n^2/3\pmod S&r\ge2.
\end{array}
\tag{A5}
\]

Each value has exact annihilator \(3S\). Since the endpoints themselves are killed by three in \(K^\vee\), all three classes have exact annihilator \(3S\) in its full translation direct limit, and therefore in the translation quotient of \(W_\nu\) as well: three already kills each of these finite endpoint classes there.

## A completed repair of the first stress line

The original first-stress endpoint is

\[
S_2=\kappa^{-1}
(L_{-6}+4L_{-5}+6L_{-4}+4L_{-3}+L_{-2})\omega,
\]

and its actual boundary is

\[
d[J_2(\omega);\omega/\kappa]
=S_2-Q^2G_2\pmod{Q^3},
\qquad \varepsilon(d)=-\nu Q^2.
\tag{A6}
\]

By (A5), its direct-limit class generates a copy of \(S/3S\). Send this class to \(-\nu\) in \(F/S\). Injectivity of \(F/S\) extends that homomorphism over the entire translation quotient of \(K^\vee\). By the actual linking duality, the extension is represented by

\[
k_2\in(\widehat K)^{\widehat{\mathbb G}_m},
\qquad \langle S_2,k_2\rangle=-\nu.
\]

Consequently

\[
\boxed{h(Q)=Q^2k_2\pmod{Q^3}}
\tag{A7}
\]

is an actual full-distribution-invariant correction for the entire selected first-stress current/input line. Its sewing coefficients \(h_0,h_1\) vanish. Since \(k_2\ne0\), the exact inverse-limit reconstruction forces it to have infinite conformal support. This uses the actual completion; it does not apply an uncontrolled exponential or replace that support by a finite cutoff. It is not a solution for every global current.

The same argument applied to \(S_3\) gives \(k_3\in(\widehat K)^{\widehat{\mathbb G}_m}\) with

\[
\langle S_3,k_3\rangle=-4n^2/3.
\]

Then \(h(Q)=Q^3k_3\pmod{Q^4}\) solves the actual derivative selected line described next, with all lower sewing corrections zero. Again this is a finite current/input subsystem, not the full Ward system.

## Every derivative smoothing endpoint

Put

\[
p_j=T^{(j)}\omega=L_{-j-2}\mathbf1,
\quad h=j+2,
\quad N_j=\binom{j+3}{3}.
\]

Its correct opposite input is

\[
b_j=\iota_h(p_j)
=(-1)^j\sum_{\ell=0}^j
\binom{j+3}{j-\ell}T^{(\ell)}\omega.
\tag{A8}
\]

This follows from \(L_1^{(k)}T^{(j)}\omega=\binom{j+3}{k}T^{(j-k)}\omega\). Since \(p_j\in I\), the input \(b_j/3\) lies in \(U\).

The first smoothing coefficient of the selected current is \(Q^hz^{-1}p_j\,dz\). Divided integration by parts gives

\[
D_j=[Q^h]\rho(J_h(p_j))(b_j/3)
=\frac13\operatorname{Res}_{u=0}
(1+u)^{-j-1}Y(\omega,u)b_j\,du.
\]

Its exact scalar and positive translation class are

\[
\boxed{(D_j)_0=-\frac{\kappa N_j}{3}\mathbf1,
\qquad [(D_j)_{>0}]=-2(j+2)[\omega/3].}
\tag{A9}
\]

Here is a finite binomial derivation. On \(u_\ell=T^{(\ell)}\omega\), the positive action in the displayed residue, after \([u_k/3]=(-1)^k(k+1)[\omega/3]\), has coefficient

\[
\begin{aligned}
A_{j,\ell}
&=(-1)^{\ell+1}\sum_{r=0}^{\ell+1}
\binom{j+r}{r}(\ell+r+1)(\ell-r+2)\\
&=2(j+2)(-1)^{\ell+1}\binom{j+\ell+3}{\ell}.
\end{aligned}
\]

Write the quadratic factor as \((\ell+1)(\ell+2)-r(r-1)\) and apply the two hockey-stick sums. Substitution of (A8) then uses

\[
\sum_{\ell=0}^j(-1)^\ell
\binom{j+3}{j-\ell}\binom{j+\ell+3}{\ell}
=[x^j](1+x)^{j+3}(1+x)^{-j-4}=(-1)^j.
\]

The vacuum sum reduces to the same identity using
\(\binom{j+\ell+3}{\ell+3}\binom{\ell+3}{3}=N_j\binom{j+\ell+3}{\ell}\).

For \(j=1\), the smoothing positive class is zero, whereas the vacuum linking is \(-4n^2/3\ne0\). The constant endpoint is

\[
S_3=-\frac13\sum_{r=0}^6 c_r
L_{r-9}(L_{-3}+4L_{-2})\mathbf1,
\quad(c_0,\ldots,c_6)=(7,36,75,80,45,12,1).
\tag{A10}
\]

Its reduction in \(K^\vee\) is the numerator

\[
3S_3\equiv
-(L_{-9}+2L_{-6}+L_{-3})(L_{-3}+L_{-2})\mathbf1\pmod{3A}.
\tag{A11}
\]

The nonzero detector (A5) proves that this regular endpoint cannot be discarded. Thus \(p=T\omega\) does not give a single-boundary inconsistency, despite the vanishing of its positive smoothing endpoint.

## The divided-square candidate

Take the actual state

\[
p=w_2=L_{-2}^2\mathbf1/2\in I_4,
\qquad B(p,p)=\kappa(\kappa+4)/2.
\]

It has the relevant exact three-adic norm valuation. Its opposite-state difference is

\[
\iota_4(p)-p=\tfrac32T\omega+3\omega\in3A.
\tag{A12}
\]

Hence replacing the raw input \(p/3\) by the correct opposite input changes the positive endpoint by \(A\). It changes the prescribed vacuum linking by an integral value because the current label belongs to \(I\).

The normal-order mode formula is

\[
p_j=\frac12\sum_{m\le-2}L_mL_{j-m-3}
+\frac12\sum_{m\ge-1}L_{j-m-3}L_m.
\tag{A13}
\]

On input \(p\), each sum is finite. The first smoothing coefficient uses \(\sum_{j\ge0}(-1)^jp_jp/3\). Reducing its positive numerator modulo three gives

\[
\begin{aligned}
G={}&\omega+L_{-3}\mathbf1+2L_{-6}\mathbf1\\
&+2L_{-2}^2\mathbf1+L_{-3}L_{-2}\mathbf1
+L_{-3}^2\mathbf1+L_{-4}L_{-2}\mathbf1
+L_{-5}L_{-2}\mathbf1.
\end{aligned}
\tag{A14}
\]

For a reproducible short mode calculation, the nonzero \(p_jp\) reductions are

\[
\begin{array}{c|l}
j&p_jp\pmod{3A}\\ \hline
0&L_{-5}L_{-2}\mathbf1\\
1&2L_{-3}^2\mathbf1+2L_{-4}L_{-2}\mathbf1+L_{-6}\mathbf1\\
2&L_{-3}L_{-2}\mathbf1\\
3&L_{-2}^2\mathbf1\\
4&L_{-3}\mathbf1\\
5&2\omega.
\end{array}
\]

The terms at \(j=6,7\) are zero modulo three. These formulas use the actual restricted coordinate relations, in particular \(L_{-2}^3A\subseteq3A\); they do not assume unsaturated PBW independence.

The third line of (A5) proves that \(G/3\) survives in the full translation quotient with exact annihilator \(3S\). Thus the divided-square candidate does not give a single-boundary certificate either. Its positive smoothing endpoint alone already requires a nontrivial correction. No conclusion is drawn about combinations with other currents.

## Common connected-kernel calculation

The next three proof sections are finite-jet derivations of (A5). They are included in full so that the persistence statements do not rely on sampled tower grades or an inferred generating-function pattern.

## The weight-three constant endpoint survives translation

This proves the nonzero pairing for every sufficiently large grade \(P=3^r\), rather than extrapolating finite calculations.

Retain \(\kappa=12n\), \(\nu=n/12\), \(3\nmid n\), and the actual first derivative endpoint \(S_3\). Modulo \(3A\), its numerator is

\[
N:=3S_3\equiv
-(L_{-9}+2L_{-6}+L_{-3})(L_{-3}+L_{-2})\mathbf1.
\tag{1}
\]

For \(P=3^r\), put \(m=(P-1)/2\) and use the actual integral negative-flow state

\[
w_m=L_{-2}^m\mathbf1/m!,\qquad Tw_m\in I_P.
\tag{2}
\]

The conclusion is

\[
\boxed{
\left\langle\Xi_P(S_3),\nu Tw_m\right\rangle
\equiv\frac{(-1)^r n^2}{3}\pmod S
\qquad(r\ge3).
}
\tag{3}
\]

Consequently the constant endpoint has exact annihilator \(3S\) in the full divided-translation direct limit. The weight-three smoothing endpoint is translation-zero, but its constant endpoint is not.

### The connected stress kernel

It suffices to compute the coefficient linear in \(\kappa\) in the pairing. Every higher central-degree term is divisible by \(\kappa^2\), and the coefficients below belong to \(\mathbb Z[1/2]\). Since \((\nu/3)\kappa^2\in S\), those terms disappear from the desired linking value.

Define \(F_m\) by

\[
B\!\left((e^T N)_{2m+1},Tw_m\right)
=\kappa F_m+O(\kappa^2),
\qquad F(s)=\sum_{m\ge0}F_ms^m.
\tag{4}
\]

Every coefficient in (4) uses a finite translated part of the fixed finite state \(N\). This is not an evaluation of \(e^{L_1}\) on an uncontrolled product completion.

The actual \(L_{-2}\) coordinate flow gives the familiar connected kernel, which can also be obtained directly by applying its field covariance to the vacuum two-point function:

\[
f_s(z)=z(1-2sz^2)^{-1/2},
\qquad
K_s(x,y)=\frac{f_s'(x)^2f_s'(y)^2}{(f_s(x)-f_s(y))^4}.
\tag{5}
\]

The coefficient of \(\kappa\) in the two-stress pairing is \(K_s\). Pairing with \(Tw_m\) applies \(L_1\) on the other side, so use

\[
H_s=(x^2\partial_x+4x+y^2\partial_y+4y)K_s.
\tag{6}
\]

After shifting \(x,y\) to \(1+x,1+y\), the coefficient associated with \(L_{-a}L_{-b}\mathbf1\) is the coefficient of \(x^{a-2}y^{b-2}\). Expand diagonal poles in the ordering \(|x|>|y|\). Their principal parts have negative \(x\)-degree and do not enter these nonnegative jets. Equation (1) therefore specifies exactly six jets of (6).

### One Cartier step from the kernel

Reduce the coefficients modulo three, and let

\[
\mathcal C\!\left(\sum a_ms^m\right)=\sum a_{3m+1}s^m.
\tag{7}
\]

In characteristic three,
\(f_s(z)=z(1+sz^2)^{-1/2}\). Write \(S=s^3\),

\[
A=(1+Sx^6)^{-1/2},\qquad B=(1+Sy^6)^{-1/2},
\]

so that

\[
f_s(x)=(x+sx^3)A,\qquad f_s'(x)=A.
\]

Set \(D_0=xA-yB\), \(D_1=x^3A-y^3B\). The identity

\[
D_0^3+S D_1^3=D_1
\]

and \((1+t)^{-4}=(1+t)^2(1+t^3)^{-2}\) give

\[
\mathcal C K_s
=2A^2B^2D_0/D_1.
\tag{8}
\]

Here and below the retained variable \(S\) is renamed \(s\) after Cartier extraction. Applying (6), whose scalar coefficient \(4\) becomes \(1\), yields

\[
\boxed{
\mathcal C H_s
=\frac{(x-y)A^2B^2(xA+yB)}{x^3A-y^3B}.
}
\tag{9}
\]

All derivatives of \(A,B,D_1\) in \(x,y\) vanish, since their variables are cubes.

Now shift \(x=1+u\), \(y=1+v\). The factors \(A,B,D_1\) depend only on \(u^3,v^3\). The jets in (1) have \(u\)-degree \(3k-2\) for \(k=1,2,3\), and \(v\)-degree either zero or one. In the numerator of (9), those residue classes select respectively

\[
u(A+B),\qquad uv(B-A).
\]

The two contributions add to \(2B\) after extracting their required residue monomials. Writing \(X=u^3\), \(Y=v^3\), and using the coefficients \((1,2,1)\) of (1), one obtains

\[
\begin{aligned}
\mathcal C F(s)
&=-2\sum_{k=1}^3 c_k[X^{k-1}Y^0]
\frac{A^2B^3}{f_s(1+X)-f_s(1+Y)}\\
&=-2B_0^3[X^2]
\frac{f_s(1+X)^2}{f_s(1+X)-f_s(1)},
\end{aligned}
\tag{10}
\]

where \((c_1,c_2,c_3)=(1,2,1)\) and \(B_0=(1+s)^{-1/2}\). The second equality uses \((1+X)^2A^2=f_s(1+X)^2\). Extracting \(Y^0\) means setting \(Y=0\) in its ordered Laurent expansion.

Put \(q=f_s(1)=B_0\), \(G=f_s(1+X)\). Since \(f_s''=0\) in characteristic three,

\[
[X^2]\frac{G^2}{G-q}
=q^2[X^2]\frac1{G-q}.
\]

The relevant Taylor coefficients are

\[
\alpha=[X]G=B_0^3,
\qquad
\gamma=[X^4]G=-s^3B_0^9,
\qquad [X^2]G=0.
\]

Therefore

\[
[X^2](G-q)^{-1}=-\gamma/\alpha^2=s^3B_0^3.
\]

Substituting into (10) proves the short rational identity

\[
\boxed{\mathcal C F(s)=\frac{s^3}{(1+s)^4}.}
\tag{11}
\]

This derivation uses the finite kernel jets directly; it does not infer a rational generating function from sample coefficients.

### Every power-of-three grade

Two further elementary Cartier extractions give

\[
\mathcal C^2F(s)=\frac{2s}{(1+s)^2},
\qquad
\mathcal C^3F(s)=\frac2{1+s}.
\tag{12}
\]

Also

\[
\mathcal C\bigl((1+s)^{-1}\bigr)=-(1+s)^{-1}.
\tag{13}
\]

The integer \(m_r=(3^r-1)/2\) has exactly \(r\) base-three digits, all equal to one. Hence

\[
F_{m_r}=[s^0]\mathcal C^rF(s)=(-1)^r
\qquad(r\ge3).
\tag{14}
\]

To return to the actual transported state, the normalizers \(c(P,b)^{-1}\) in \(\Xi_P\) are all one modulo three. Replacing the exact numerator \(3S_3\) by (1), or these normalizers by one, changes the numerator pairing by a multiple of nine: the changes have a factor three, and \(Tw_m\in I\) pairs with every actual \(A\)-state in \(3S\). Such changes are integral after multiplication by \(\nu/3\).

Finally \((\nu/3)\kappa=n^2/3\). Equations (4), (14), and the discarded \(\kappa^2\) terms therefore give (3).

## The divided-square smoothing detector

This is a direct finite-jet proof of the universal power-of-three coefficient, using the same actual negative coordinate flow as the weight-three endpoint proof. It does not extrapolate a finite list of pairings.

Work modulo three in the coefficient linear in \(\kappa\). Let the actual smoothing numerator have reduction

\[
\begin{aligned}
G={}&\omega+L_{-3}\mathbf1+2L_{-6}\mathbf1\\
&+2L_{-2}^2\mathbf1+L_{-3}L_{-2}\mathbf1
+L_{-3}^2\mathbf1+L_{-4}L_{-2}\mathbf1
+L_{-5}L_{-2}\mathbf1.
\end{aligned}
\tag{1}
\]

Define \(F_G(s)=\sum_mF_{G,m}s^m\) by

\[
B((e^TG)_{2m+1},Tw_m)
=\kappa F_{G,m}+O(\kappa^2),
\qquad w_m=L_{-2}^m\mathbf1/m!.
\tag{2}
\]

The definition is coefficientwise finite. Let \(\mathcal C\) select the coefficients whose exponent is one modulo three.

### The linear stress jet

For \(f_s(z)=z(1-2sz^2)^{-1/2}\), the stress one-point function divided by \(\kappa\) is

\[
A_s(z)=\frac16\{f_s,z\}
=\frac{s(1-sz^2)}{(1-2sz^2)^2}.
\tag{3}
\]

The apparent six in the Schwarzian expression has canceled in the displayed integral formula. Pairing with \(Tw_m\) applies \(z^2\partial_z+4z\). In characteristic three,

\[
A_s(z)=\frac{s-s^3z^4}{1+s^3z^6},
\qquad
\mathcal C\bigl((z^2\partial_z+4z)A_s(z)\bigr)
=\frac{z}{1+sz^6}.
\tag{4}
\]

Shift \(z=1+u\). If \(Q(X)=1/(1+s(1+X)^2)\), then the last expression is \((1+u)Q(u^3)\). The three linear states in (1) select the jets of degrees zero, one and four, with coefficients \(1,1,2\). Their contribution is

\[
2Q(0)+2[X]Q(X)
=\frac{2+s}{(1+s)^2}.
\tag{5}
\]

### The quadratic stress jet

Use the connected two-stress kernel

\[
K_s(x,y)=\frac{f_s'(x)^2f_s'(y)^2}{(f_s(x)-f_s(y))^4},
\qquad
H_s=(x^2\partial_x+4x+y^2\partial_y+4y)K_s.
\]

The direct Cartier calculation in the weight-three pairing proof gives

\[
\mathcal C H_s
=\frac{(x-y)A^2B^2(xA+yB)}{x^3A-y^3B},
\qquad
A=(1+sx^6)^{-1/2},\quad B=(1+sy^6)^{-1/2}.
\tag{6}
\]

Shift \(x=1+u\), \(y=1+v\), and put \(X=u^3\), \(Y=v^3\). The numerator outside the cube-dependent factor is

\[
u(A+B)-v(A+B)+u^2A+uv(B-A)-v^2B.
\tag{7}
\]

The quadratic states in (1) select jet degrees
\((0,0),(1,0),(1,1),(2,0),(3,0)\). In (7), only the middle three pairs occur. Their sum gives the constant \((X,Y)\)-jet of

\[
\frac{(2B+A)A^2B^2}{f_s(1+X)-f_s(1+Y)}.
\tag{8}
\]

Take \(Y=0\), let \(q=(1+s)^{-1/2}\), \(A(X)=(1+s(1+X)^2)^{-1/2}\), and \(F(X)=(1+X)A(X)\). Then

\[
A(0)=q,\quad [X]A=-sq^3,
\qquad [X]F=q^3,\quad [X^2]F=0.
\]

The constant \(X\)-coefficient of (8) is therefore the linear coefficient of its numerator divided by \(q^3\). In characteristic three,

\[
[X]\bigl(q^2(2qA(X)^2+A(X)^3)\bigr)
=-sq^7.
\]

Thus the complete quadratic contribution is

\[
-sq^4=\frac{2s}{(1+s)^2}.
\tag{9}
\]

All pole expansions use the ordering \(|u|>|v|\); the specified nonnegative jets select the actual ordered Virasoro states. No singular or regular product is dropped from (1).

### The coefficient at every ternary tower grade

Adding (5) and (9) proves

\[
\boxed{\mathcal C F_G(s)=\frac2{(1+s)^2}.}
\tag{10}
\]

One further extraction gives

\[
\mathcal C^2F_G(s)=\frac2{1+s},
\qquad
\mathcal C((1+s)^{-1})=-(1+s)^{-1}.
\]

For \(m_r=(3^r-1)/2\), all \(r\) ternary digits are one. Consequently

\[
\boxed{F_{G,m_r}=(-1)^{r+1}\pmod3\qquad(r\ge2).}
\tag{11}
\]

The actual divided-translation normalizers are one modulo three. As in the preceding proof, changing a numerator by \(3A\) changes its pairing with \(Tw_m\in I\) by a multiple of nine; higher central-degree terms are also multiples of \(\kappa^2\). Thus (11) supplies the required nonzero linking detector whenever the actual smoothing endpoint has numerator (1) divided by three.

## A translation-compatible first stress repair with zero constant term

Let \(S_2\) be the actual constant endpoint in the first selected stress relation,

\[
S_2=\kappa^{-1}(L_{-6}+4L_{-5}+6L_{-4}+4L_{-3}+L_{-2})\omega.
\tag{1}
\]

The actual divided negative-flow states detect its transported class at every \(P=3^r\), \(r\ge2\):

\[
\boxed{
\langle\Xi_P(S_2),\nu Tw_{(P-1)/2}\rangle
=(-1)^r\nu\pmod S.
}
\tag{2}
\]

This gives a new positive construction: there is a full formal-translation invariant \(k\in\widehat K\), \(K=\nu I/A\), such that \(\langle S_2,k\rangle=-\nu\). Consequently \(h(Q)=Q^2k\) solves the accepted first selected stress complex modulo \(Q^3\), while \(h_0=h_1=0\). It is not asserted to solve the full global Ward system.

### The direct kernel coefficient

Set \(N_2=\kappa S_2\). Modulo three,

\[
N_2=(L_{-6}+L_{-5}+L_{-3}+L_{-2})L_{-2}\mathbf1.
\]

Define \(F_2(s)\) as the coefficient linear in \(\kappa\) of the generating pairing \(B(e^TN_2,T\exp(sL_{-2})\mathbf1)\), interpreted coefficientwise by conformal weight. The connected stress kernel and its Cartier transform are those in the two preceding proof sections:

\[
\mathcal C H_s(x,y)
=\frac{(x-y)A^2B^2(xA+yB)}{x^3A-y^3B},
\qquad A=(1+sx^6)^{-1/2},\ B=(1+sy^6)^{-1/2}.
\tag{3}
\]

After shifting \(x=1+u,y=1+v\), only the \((u,v)\)-jets \((4,0)\) and \((1,0)\) survive their residue classes modulo three. Put

\[
q=(1+s)^{-1/2},\quad
A(X)=(1+s(1+X)^2)^{-1/2},\quad F(X)=(1+X)A(X).
\]

The resulting finite jet is

\[
\mathcal C F_2(s)
=[X](1+X)\frac{(A(X)+q)A(X)^2q^2}{F(X)-q}.
\tag{4}
\]

This equals \(s/(1+s)^3\). Here is an explicit short expansion proving it. In characteristic three,

\[
A=q-sq^3X+sq^3X^2+O(X^3),
\]
\[
F=q+q^3X+\beta X^3+O(X^4),
\qquad \beta=sq^3-s^3q^7.
\]

The numerator in (4) is \(q^2F A(A+q)\). Its constant and quadratic coefficients are \(2q^5\) and \(s^2q^9\), respectively. Since the quadratic coefficient of \(F\) is zero, (4) is

\[
s^2q^6-2\beta/q
=sq^2+(s^2-s^3)q^6
=sq^6=\frac{s}{(1+s)^3}.
\tag{5}
\]

Therefore

\[
\mathcal C F_2=\frac{s}{(1+s)^3},\qquad
\mathcal C^2F_2=\frac1{1+s},
\qquad
\mathcal C((1+s)^{-1})=-(1+s)^{-1}.
\]

For \(m_r=(3^r-1)/2\), it follows that

\[
F_{2,m_r}=(-1)^r\pmod3\qquad(r\ge2).
\tag{6}
\]

The exact numerator differs from its displayed reduction by \(3A\), and the divided-translation normalizers are one modulo three. Their changes pair with \(Tw_m\in I\) in \(9S\). The terms quadratic in \(\kappa\) are also integral after multiplication by \(\nu/\kappa\). Thus (6) proves the actual linking identity (2).

### Passing from the probes to a compatible repair

For every stage \(P\ge9\), the probe in (2), multiplied by an appropriate unit, supplies a grade-\(P\) element of \(K_P\) whose reconstructed finite translation-invariant truncation evaluates to \(-\nu\) on \(S_2\). Every finite collection of tower compatibility equations together with this prescribed evaluation is therefore solvable by choosing one sufficiently high stage.

The product of the finite-length modules \(K_{3^r}\) is linearly compact. Its closed affine compatibility and evaluation conditions have the finite-intersection property, so they have a simultaneous solution. This gives

\[
k\in(\widehat K)^{\widehat{\mathbb G}_m},
\qquad \langle S_2,k\rangle=-\nu.
\tag{7}
\]

The selected stress boundary is \(S_2-Q^2G_2\), and the vacuum functional evaluates it to \(-Q^2\nu\). For \(h(Q)=Q^2k\), the correction evaluates to exactly the same quantity modulo \(Q^3\). The whole first selected two-term complex is generated by this current/input pair over \(S[Q]/Q^3\); thus this supplies its invariant correction.

The construction permits the full positive completion and uses only the smaller allowed kernel \(K\). It imposes all formal translation distributions, but no successor horizontality. Equations from other global currents and inputs remain additional constraints.

## Remaining full current condition

These completed corrections solve the specified finite current/input systems. Their construction does not assert compatibility with the remaining global Ward relations. The [nodal normalizer calculation](ternary-nodal-normalizer.md) separately identifies the actual integral relation \(X^3-X=3Z\) on nodal Ward coinvariants and retains its divided defect; it supplies no additional equation \(Z^\dagger s=0\) for an ordinary Ward lift. A full solution still requires the kernel condition in the [global relation criterion](global-ward-translation-relation.md#an-exact-finite-certificate), or an actual finite chain violating that condition. Generic holomorphic Zhu primitives alone do not specify such a chain with the required \(I\)-labels and \(U\)-inputs.
