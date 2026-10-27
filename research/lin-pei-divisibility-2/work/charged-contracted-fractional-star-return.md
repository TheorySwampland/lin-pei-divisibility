# Charged contracted fractional star return

Author derivation, 2026-10-27, batch 45, continuing from `3e3b2d6`. The [entry](../ENTRY.md) and current next step were reread in full. The complete prescribed source \(\mathfrak S_h=F_h-X_h-Y_h\) has a finite return on every actual lower seed deck, with its two original top coevaluations contracted before any conductor estimate. A fractional higher-star kernel replaces the separate labelled-circle expansion. The neutral commutator coefficients of the full source combine explicitly, and its at-most-one charge-two path has a further finite four-top expansion.

The final return retains ordered quartic paths, actual neutral singular fields, two charged singular-state cross terms, a charged singular-state pair, and one combined neutral state. It does not assert their cancellation on a lower deck. All regular coefficients in the original stars contribute to the displayed kernels.

## Input and mode convention

Use the actual magnetic extension and original top duals
\[
A=\bigoplus_cP^c,\qquad P^0=U,\qquad
u_i\in P^+_h,\quad v^i\in P^-_h,\quad B(u_i,v^j)=\delta_{ij}.
\tag{1}
\]
Every nonzero magnetic charge has no weight below \(h\). The finite product \(*_h\), the neutral singular states \(K_{ij}\), and the literal states \(F_h,X_h,Y_h\) are those of [the primitive source](charged-primitive-state-source.md). In particular,
\[
\begin{aligned}
K_{ij}&=\sum_{a=0}^{h-1}\binom{h-1}{a}(u_i)_a v^j,\\
\theta_h&=(-1)^h\sum_i v^i*_h u_i,\qquad F_h=\theta_h*_h\theta_h,\\
X_h&=\sum_{i,j}v^i*_h(K_{ij}*_h u_j),\\
Y_h&=\sum_{i,j}(v^i*_h v^j)*_h(u_i*_h u_j).
\end{aligned}
\tag{2}
\]
Their complete associator and commutator source is the actual state \(\mathfrak S_h=F_h-X_h-Y_h\), at coefficient one. Thus evaluating (2) evaluates the entire prescribed source, including every labelled contribution of its integer witness.

For an actual homogeneous state \(a\) of weight \(d\), write
\[
\mathcal O_z(a)=a_{d-1+z}.
\tag{3}
\]
It lowers conformal weight by \(z\). Extend (3) to an inhomogeneous state by summing its actual homogeneous components. Its offset \(z\) must belong to the actual mode grid of the charge of \(a\). In particular, \(\mathcal O_0(a)=o(a)\) for a neutral state. No primary projection is made.

For a nonzero lower seed block \(V_s\), use the [actual deck convention](charged-fractional-circle-return.md#exact-bottom-of-each-physical-deck)
\[
\begin{gathered}
h=n_0m,\qquad 0\leq s<n_0,\qquad
t=n_0-s,\quad \beta=t/m,\quad b=-t\pmod m,\\
\lambda_s=h-\beta,\qquad
\alpha_c=\{c\beta\},\qquad m>\max(2n_0,3).
\end{gathered}
\tag{4}
\]
Retain the actual bottom parameters \(\kappa\in\{1,2\}\), \(\varepsilon_2\in\{0,1\}\), and \(\varepsilon_3\in\{0,1,2\}\) from that note. Thus
\[
\mu_{0,b}=\kappa,\qquad
\mu_{2,b}=h-2\beta+\varepsilon_2,\qquad
\mu_{3,b}=h-3\beta+\varepsilon_3.
\tag{5}
\]
The possibility \(V_1=0\) is retained in these parameters. No bottom for a missing seed block is inserted.

## Fractional higher-star kernel

Let \(a,b\) have weights \(d,e\), opposite charges, and actual mode phases \(\alpha,-\alpha\), with \(0\leq\alpha<1\). Put
\[
\begin{aligned}
R&=d+e+2h,\qquad a_q=(-1)^q\binom{h+q}{q},\\
L_r^\alpha(a,b)
&=a_{d-h-1+r+\alpha}\,b_{e+h-1-r-\alpha},\\
\Phi_{h,r}^{d+e}(\alpha)
&=\sum_{q=0}^h a_q
\sum_{i=0}^{R-r}
\binom{2h-r}{i}\binom{-\alpha}{i+r+q-h},
\qquad 0\leq r\leq R.
\end{aligned}
\tag{6}
\]
A binomial coefficient with negative lower index is zero. Integer negative upper indices use the ordinary generalized binomial convention. The exact finite action on the full nonnegative cutoff \(E_h=\bigoplus_{0\leq\lambda\leq h}M_\lambda\) is
\[
\boxed{
o(a*_h b)|_{E_h}
=\sum_{r=0}^{R}\Phi_{h,r}^{d+e}(\alpha)
L_r^\alpha(a,b)|_{E_h}.}
\tag{7}
\]

To derive it, take the first Borcherds parameter to be \(p=d+h+\alpha\), and expand
\((1+z)^{d+h}=(1+z)^p\sum_{k\geq0}\binom{-\alpha}{k}z^k\).
For the \(q\)-th star summand, the iterate parameter is \(k-h-q-1\). The reverse ordering has a rightmost \(a_{p+i}\), which lowers weight by \(h+\alpha+i+1>h\), and is zero on the cutoff. In the forward ordering set \(r=h-q+k-i\). Its two mode indices are exactly (6), and
\[
(-1)^i\binom{k-h-q-1}{i}=\binom{2h-r}{i}.
\tag{8}
\]
The nonnegative grading truncation gives \(0\leq r\leq R\), while the actual state truncation gives \(i\leq R-r\). This proves (7). In particular, its regular-mode terms have been summed, not dropped.

Define the even polynomial
\[
\boxed{W_h(x)=\binom{h+x}{h}\binom{h-x}{h}.}
\tag{9}
\]
For every \(0\leq r\leq2h\), Vandermonde and the finite alternating binomial identity give
\[
\begin{aligned}
\Phi_{h,r}^{d+e}(\alpha)
&=\sum_{q=0}^h(-1)^q\binom{h+q}{q}
\binom{2h-r-\alpha}{h+q}\\
&=\boxed{W_h(r+\alpha-h).}
\end{aligned}
\tag{10}
\]
This coefficient is independent of \(d,e\). At the untwisted grid, the complete finite kernel, including its high tail, is
\[
\boxed{\Phi_{h,r}^{d+e}(0)=\delta_{r,h}.}
\tag{11}
\]
Thus (7) contains the ordinary higher-star action as an actual cancellation of its full coefficient sum.

For a reverse-path cutoff \(B<2h\), define the literal singular-state tail
\[
\begin{aligned}
\Sigma_{h,\alpha,B}(a,b)
={}&\sum_{j=0}^{d+e-1}
\left[
\sum_{r=B+1}^{d+e+2h}
\Phi_{h,r}^{d+e}(\alpha)
\binom{d-h-1+r+\alpha}{j}
\right]a_jb.
\end{aligned}
\tag{12}
\]
Whenever the reversed mode product is zero for \(r>B\), the actual commutator replaces that tail in (7) by \(o(\Sigma)\). The other original paths below their actual forward bottom are zero maps. Formula (12) retains every singular output, including the vacuum and all nonprimary states. It does not infer a state equality from a zero trace.

## Original contracted input

Use the integer coefficient already appearing in the opposite-state reduction,
\[
\eta_h(a;p)=\sum_{q=0}^h(-1)^q\binom{h+q}{q}
\binom{a+h}{p+h+q+1}.
\tag{13}
\]
The full raised positive input in \(X_h\), already contracted in its second original index, is
\[
\boxed{
\begin{aligned}
T_{i,e}
={}&\sum_j\sum_{a=0}^{h-1}\binom{h-1}{a}
\eta_h(2h-a-1;3h-a-e-2)\\
&\quad\cdot
\bigl((u_i)_a v^j\bigr)_{3h-a-e-2}u_j,
\qquad h\leq e\leq5h-1.
\end{aligned}}
\tag{14}
\]
It is exactly the weight-\(e\) component of \(\sum_jK_{ij}*_h u_j\). For the two same-charge inputs of \(Y_h\), put
\[
\begin{aligned}
A_{ij,d}&=\eta_h(h;2h-d-1)(v^i)_{2h-d-1}v^j,\\
B_{ij,e}&=\eta_h(h;2h-e-1)(u_i)_{2h-e-1}u_j,
\qquad h\leq d,e\leq4h,\\
A_{ij}&=\sum_dA_{ij,d}=v^i*_h v^j,\qquad
B_{ij}=\sum_eB_{ij,e}=u_i*_h u_j.
\end{aligned}
\tag{15}
\]
Equations (14)–(15) display the coefficient tensors after the original top contraction. They introduce no new dual basis in a raised charged sector.

On the fixed deck, set
\[
\mathcal I_s=\{\varepsilon_2,\ldots,h-\kappa\},\qquad
x_k=k-\beta,\quad w_k=W_h(x_k),\quad w_0=W_h(\beta).
\tag{16}
\]
An inverted index interval is empty. Define the complete original top path and its neutral singular state by
\[
\boxed{
\begin{aligned}
P_s&=\sum_{k\in\mathcal I_s}w_k
\sum_i\mathcal O_{x_k}(v^i)\mathcal O_{-x_k}(u_i),\\
Z_s&=\sum_i\Sigma_{h,1-\beta,2h-\kappa-1}(v^i,u_i).
\end{aligned}}
\tag{17}
\]
The intermediate grade in a path of \(P_s\) is exactly \(h+k-2\beta\) in \(U_{2,b}\). The full coefficient in (10), with the actual deck bounds, proves
\[
o(\theta_h)|_{V_s}=(-1)^h(P_s+o(Z_s))|_{V_s}.
\tag{18}
\]

The two corresponding outer singular states are
\[
\boxed{
\begin{aligned}
Z_{X,s}
&=\sum_i\sum_{e=h}^{5h-1}
\Sigma_{h,1-\beta,2h-\kappa-1}(v^i,T_{i,e}),\\
Z_{Y,s}
&=\sum_{i,j}\sum_{d,e=h}^{4h}
\Sigma_{h,1-2\beta,h-1}(A_{ij,d},B_{ij,e}).
\end{aligned}}
\tag{19}
\]
These are actual neutral states. Their regular input coefficients are precisely (14)–(15); no termwise reduction to a top product is made in (19).

The common first-weight kernel in [the complete vacuum source](charged-vacuum-complete-source.md) gives a shorter form for both opposite tails. Put
\[
\boxed{
\sigma_j(h,\kappa,\beta)
=\sum_{\ell=0}^j
\binom{2h-\kappa-\beta}{j-\ell}
\sum_{q=0}^h(-1)^q\binom{h+q}{q}
\binom{\kappa+\beta}{h+q+1+\ell}.}
\tag{19a}
\]
The coefficient in (12), with first weight \(h\), phase \(1-\beta\), and cutoff \(2h-\kappa-1\), is exactly \(\sigma_j\), independently of the second weight. Consequently
\[
\boxed{
\begin{aligned}
Z_s&=\sum_i\sum_{j=0}^{2h-1}\sigma_j(v^i)_j u_i,\\
Z_{X,s}&=\sum_i\sum_{e=h}^{5h-1}\sum_{j=0}^{h+e-1}
\sigma_j(v^i)_jT_{i,e}.
\end{aligned}}
\tag{19b}
\]
The shared scalar kernel therefore contracts the complete original \(\theta_h\) and \(X_h\) singular returns with the same coefficients. Its derivation chooses the first Borcherds index \(2h-\kappa-\beta\), whose reverse path lands below the actual electric bottom \(\kappa\), and separates the finite negative Laurent part from the nonnegative singular part. This applies to every lower deck (4), not only the vacuum. All singular inputs and their actual weight truncations remain in (19b).

## Surviving nested path

The complete path part of \(X_h\) simplifies before taking any trace:
\[
\boxed{
P_{X,s}=\sum_{k\in\mathcal I_s}w_k
\sum_{i,j}\mathcal O_{x_k}(v^i)\,o(K_{ij})\,
\mathcal O_{-x_k}(u_j).}
\tag{20}
\]
Consequently,
\[
o(X_h)|_{V_s}=(P_{X,s}+o(Z_{X,s}))|_{V_s}.
\tag{21}
\]
The simplification (20) is stronger than applying a zero-mode product formula at an unjustified intermediate weight.

Indeed, for homogeneous neutral \(K\), the same Borcherds expansion at output offset \(z\) gives, on the initial cutoff,
\[
\begin{aligned}
\mathcal O_z(K*_h u)
&=\sum_{r\geq0}\tau_h(r)
\mathcal O_{-r}(K)\mathcal O_{z+r}(u),\\
\tau_h(r)
&=\sum_{q=0}^{\min(h,r)}(-1)^q
\binom{h+q}{q}\binom{h+r}{r-q}\\
&=
\begin{cases}
1,&r=0,\\
0,&1\leq r\leq h,\\
(-1)^h\binom{h+r}{r}\binom{r-1}{h},&r>h.
\end{cases}
\end{aligned}
\tag{22}
\]
The displayed mode sum is finite on each input. For \(z=-x_k=\beta-k\) on \(V_s\), its rightmost charged mode lands at weight \(h+k-2\beta-r\) in \(U_{2,b}\). The actual bottom (5) forces
\[
0\leq r\leq k-\varepsilon_2\leq h-\kappa-\varepsilon_2<h.
\tag{23}
\]
Only \(r=0\) remains in (22). This proves (20), retaining the full raised state in the singular tail (19). The middle neutral zero mode in (20) acts on its actual grade \(h+k-2\beta\), which may exceed \(h\).

The path part of \(Y_h\) is
\[
\boxed{
P_{Y,s}=
\begin{cases}
W_h(2\beta)\displaystyle\sum_{i,j}
\mathcal O_{-2\beta}(A_{ij})\mathcal O_{2\beta}(B_{ij}),
&\varepsilon_3=0,\\
0,&\varepsilon_3>0.
\end{cases}}
\tag{24}
\]
Its intermediate grade is \(h-3\beta\) in \(U_{3,b}\). Thus
\[
o(Y_h)|_{V_s}=(P_{Y,s}+o(Z_{Y,s}))|_{V_s}.
\tag{25}
\]
When the path is absent, the full state \(Z_{Y,s}\) remains.

## Combined neutral residual

Put
\[
\boxed{R_s=Z_s*_h Z_s-Z_{X,s}-Z_{Y,s}.}
\tag{26}
\]
Its actual homogeneous weights are at most \(8h-1\): \(Z_s\) has weights at most \(2h-1\), \(Z_{X,s}\) at most \(6h-2\), and \(Z_{Y,s}\) at most \(8h-1\). Vacuum components are retained.

Because the two inputs of \(F_h\) are neutral, (11) applies to their product on the entire twisted cutoff. Combining (18), (21), and (25), with the two signs \((-1)^h\) in the square cancelling, gives the exact full-source tuple
\[
\boxed{
\begin{aligned}
o(\mathfrak S_h)|_{V_s}
={}&P_s^2+P_so(Z_s)+o(Z_s)P_s
-P_{X,s}-P_{Y,s}+o(R_s)
\quad\text{on }V_s.
\end{aligned}}
\tag{27}
\]
All source contributions have been combined before this formula is estimated. In particular, the pure neutral singular-state part is the single literal state (26), rather than separate estimates for every circle label of the associator witness.

At the actual vacuum deck \(s=0\), one has \(\varepsilon_2=1\) and \(\varepsilon_3>0\). Hence
\[
\boxed{
o(\mathfrak S_h)|_{V_0}
=P_0^2+P_0o(Z_0)+o(Z_0)P_0-P_{X,0}+o(R_0),
\quad \mathcal I_0=\{1,\ldots,h-\kappa\}.}
\tag{28}
\]
This is an actual original-dual vacuum return. No value or nonvanishing of its complete scalar is asserted.

## Contracted neutral commutator

There is a further explicit combination of \(P_s^2-P_{X,s}\). Define the actual contracted ordered quartet
\[
Q_{k\ell}
=\sum_{i,j}
\mathcal O_{x_k}(v^i)\mathcal O_{x_\ell}(v^j)
\mathcal O_{-x_k}(u_i)\mathcal O_{-x_\ell}(u_j),
\tag{29}
\]
and the contracted neutral return
\[
N_{k\ell,a}
=\sum_{i,j}\mathcal O_{x_k}(v^i)
\mathcal O_{x_\ell-x_k}\bigl((u_i)_a v^j\bigr)
\mathcal O_{-x_\ell}(u_j),
\qquad 0\leq a<2h.
\tag{30}
\]
These are the actual modes, at the indicated intermediate grades. The neutral state in (30) is not replaced by its vacuum pairing. The twisted mode commutator gives
\[
\boxed{
P_s^2-P_{X,s}
=\sum_{k,\ell\in\mathcal I_s}w_kw_\ell Q_{k\ell}
+\sum_{k,\ell\in\mathcal I_s}\sum_{a=0}^{2h-1}
\Gamma_{k\ell,a}\,N_{k\ell,a},}
\tag{31}
\]
where the complete coefficient tensor is
\[
\boxed{
\Gamma_{k\ell,a}
=w_kw_\ell\binom{h-1-k+\beta}{a}
-\delta_{k\ell}w_k\binom{h-1}{a}.}
\tag{32}
\]
Indeed, commuting the two middle charged modes of \(P_s^2\) gives the first binomial coefficient and the neutral offset \(x_\ell-x_k\). The original \(K_{ij}\) contribution (20) supplies exactly the second term, including its diagonal coefficient. This combines the full neutral return of the prescribed four-top source; it is not an identity for one independently chosen pair of circle inputs.

The quartet in (29) passes, from right to left, through
\[
h+\ell-2\beta\quad(U_{2,b}),\qquad
h+k+\ell-3\beta\quad(U_{3,b}),\qquad
h+k-2\beta\quad(U_{2,b}).
\tag{33}
\]
Thus
\[
Q_{k\ell}|_{V_s}=0\qquad(k+\ell<\varepsilon_3).
\tag{34}
\]
Only this actual bottom test removes those paths. Equation (31) is a useful algebraic combination; for lattice estimates it does not imply separate bounds for the new intermediate \(U_{3,b}\) path from a bound for the original composition \(P_s^2\).

## Remaining charge-two path

Suppose \(\varepsilon_3=0\), so (24) is present. Set \(\delta_2=1\) if \(\varepsilon_2=0\), and \(\delta_2=0\) otherwise. The complete singular states of its two inner stars are
\[
\boxed{
\begin{aligned}
D^+_{ij}
&=\sum_{a=0}^{h-1}
\left[\sum_{r=h+1-\varepsilon_2}^{4h}
\Phi_{h,r}^{2h}(\beta)\binom{r+\beta-1}{a}\right]
(u_i)_a u_j,\\
D^-_{ij}
&=\sum_{a=0}^{h-1}
\left[\sum_{r=h-\varepsilon_2}^{4h}
\Phi_{h,r}^{2h}(1-\beta)\binom{r-\beta}{a}\right]
(v^i)_a v^j.
\end{aligned}}
\tag{35}
\]
Their weights lie between \(h\) and \(2h-1\). In particular, neither is replaced by a scalar pairing.

The fractional-star Borcherds calculation also applies at a nonzero output offset. For \(B_{ij}\) at offset \(+2\beta\), its forward path has first offset \(r+\beta-h\) and second offset \(h+\beta-r\). On \(V_s\), the actual \(U_{2,b}\) bottom permits the original path only for \(r\geq h+\varepsilon_2\), while its reversal is zero for \(r>h-\varepsilon_2\). Thus only \(r=h\), and only when \(\varepsilon_2=0\), survives as a two-mode path. The other original paths become the first singular state in (35).

For \(A_{ij}\) at offset \(-2\beta\), applied next on weight \(h-3\beta\), the corresponding forward and reverse bounds are \(r\geq h+\varepsilon_2-1\) and \(r\leq h-\varepsilon_2-1\). The only possible overlap is \(r=h-1\). These actual bounds prove
\[
\boxed{
\begin{aligned}
\mathcal O_{2\beta}(B_{ij})|_{V_s}
={}&\delta_2w_0\mathcal O_{\beta}(u_i)\mathcal O_{\beta}(u_j)
+\mathcal O_{2\beta}(D^+_{ij}),\\
\mathcal O_{-2\beta}(A_{ij})|_{(U_{3,b})_{h-3\beta}}
={}&\delta_2w_0\mathcal O_{-\beta}(v^i)\mathcal O_{-\beta}(v^j)
+\mathcal O_{-2\beta}(D^-_{ij}).
\end{aligned}}
\tag{36}
\]
The coefficient \(w_0\) is \(W_h(\beta)=W_h(-\beta)\). When \(\varepsilon_2=1\), the commutator in the missing overlap is retained in (35); its action is zero by both actual bottom tests, but its state is not silently deleted.

Define the fully contracted remainder
\[
\begin{aligned}
C_s=\sum_{i,j}\Big[&
\delta_2w_0\mathcal O_{-\beta}(v^i)\mathcal O_{-\beta}(v^j)
\mathcal O_{2\beta}(D^+_{ij})\\
&+\delta_2w_0\mathcal O_{-2\beta}(D^-_{ij})
\mathcal O_{\beta}(u_i)\mathcal O_{\beta}(u_j)\\
&+\mathcal O_{-2\beta}(D^-_{ij})
\mathcal O_{2\beta}(D^+_{ij})\Big].
\end{aligned}
\tag{37}
\]
It includes both cross terms and the singular-state pair. Equations (24) and (36) give
\[
\boxed{P_{Y,s}=W_h(2\beta)\bigl(\delta_2w_0^2Q_{00}+C_s\bigr),
\qquad \varepsilon_3=0.}
\tag{38}
\]
Here \(Q_{00}\) is used only when \(0\in\mathcal I_s\). If \(\varepsilon_3>0\), set the entire right contribution of (38) to zero; there is no need to construct (35) on an absent path.

Combining (27), (31), (34), and (38) gives the requested explicit four-top and singular-state tuple:
\[
\boxed{
\begin{aligned}
o(\mathfrak S_h)|_{V_s}
={}&\sum_{\substack{k,\ell\in\mathcal I_s\\k+\ell\geq\varepsilon_3}}
\left(w_kw_\ell-\mathbf1_{\varepsilon_3=0}
\delta_{k0}\delta_{\ell0}W_h(2\beta)w_0^2\right)Q_{k\ell}\\
&+\sum_{k,\ell\in\mathcal I_s}\sum_{a=0}^{2h-1}
\Gamma_{k\ell,a}N_{k\ell,a}\\
&+P_so(Z_s)+o(Z_s)P_s
-\mathbf1_{\varepsilon_3=0}W_h(2\beta)C_s
+o(R_s).
\end{aligned}}
\tag{39}
\]
Every symbol on the right is a finite explicit contraction defined in (6), (12), (14)–(17), (19), (26), (29)–(30), (32), and (35)–(37). There is no independent sum over unspecified associator-circle labels. All singular states and every original regular coefficient remain.

At the selected seed grade \(s=n_0\), use the actual untwisted grid (11), rather than assigning the lower-deck parameters (5) to the electric-zero sector. Every higher star factors on the cutoff, and the original four charged zero-mode commutator then gives \(o(\mathfrak S_h)=0\). Equation (39) supplies the additional data on every genuine lower deck; that selected cancellation is not used to erase it.

## Conductor and source scope

For \(\beta=t/m\), all coefficients in (6), (9), (12), (22), (32), and (35) lie in \(\mathbb Z[1/m]\). The apparent factorials in generalized binomial notation introduce no nonunit scalar at two or three. This is a scalar statement; it does not supply a lattice bound for a fractional field.

Each term of (27) or (39) contains exactly the two original dual insertions. Specifically, \(P_s,Z_s\) contain one each; \(T_{i,e}\) contains its original \(v^j\); \(A_{ij},D^-_{ij}\) contain \(v^i,v^j\); and their positive counterparts contain no additional dual. A supplied full magnetic state order therefore constructs the displayed neutral states at the original two-dual clearing scalar, with no charged Gram inverse. It does not by itself bound the fractional mode paths on the actual electric deck modules.

The state \(Z_{Y,s}\) can also be converted term by term into genuine opposite-state operations by the exact identity (10) in [the four-top opposite reduction](charged-four-top-opposite-reduction.md#four-top-state), applied to its explicit nonnegative outer indices in (12). That supplies a finite three-sector state construction if those actual maps are supplied. Integrality of the original whole opposite-state source alone is not used as a bound for each new singular tail or each charged term of (35)–(39). In particular, the singular tail can have output weight below \(h\), so the smaller outer-mode range established for the original \(Y_h\) cannot be silently substituted for its own range.

The compact formula (27) preserves the original mode placement and is often preferable for a lattice estimate. Reordering it into (39) creates the actual intermediate grades (33), and these must be controlled if its individual terms are estimated. A degree-preserving external mark can remain in its original position throughout either operator identity. No trace cycling, internal projector, or scalar trace factorization is used.

These formulas compute the full prescribed magnetic source on all retained seed decks. They do not place it in the physical tensor-circle module, identify it with the full charged defect, or remove any positive-level, exterior, secondary, or stress-square term of that defect. A complete lower-deck cancellation or a detector value still requires the whole tuple (27) or (39), including \(R_s\).

Author check: 535 new exact rational coefficient comparisons verified the fractional-star Borcherds reindexing, the polynomial collapse (10), the complete untwisted cancellation (11), and the shifted neutral-first coefficient (22). The displayed source, mode phases, actual bottom bounds, original contractions, and conductor distinctions were checked in the author readback. No unchanged certificate or VOA-family divisibility scan was rerun.

The companion derivation separately checked the common kernel (19a) against 700 finite-tail coefficients. Those checks are distinct from the 535 author comparisons above.
