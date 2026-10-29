# Divided translation and the selected period

For a genuine character of the finite torsion sphere carrier, a compatible full endpoint Hasse action and physical \(L_0\)-grading force the canonical weighted period to have value zero. The proof uses every divided translation relation, an exact cancellation of all higher endpoint trace contacts, and a finite higher-distribution argument. It divides neither the residue prime nor the original \(\alpha\).

The additional endpoint action is the unresolved premise. The original state Hasse relation does not supply it. Its covariance defect has the explicit integral current representative (3), whose \(j!\)-multiple has the finite boundary (6) with every translation contact retained. Higher endpoint states such as \(t_2\) need not vanish; the physical full-covariance identities instead cancel their actual trace returns.

The unit [ENTRY.md](../ENTRY.md) was reread in full. The Markdown style skill is applied. These are author derivations awaiting independent review. The accepted sphere extension comparison, state Hasse identity, and first-order trace relation are inputs from [the period trace source](theta-period-trace-source.md). No child agent was spawned.

## The actual extension and its state Hasse identity

Let
\[
0\longrightarrow S\otimes_R N\longrightarrow E
\longrightarrow S\longrightarrow0
\]
be an actual graded module extension corresponding to a character of the complete sphere \(H_1\). The coefficient module \(N\) may have torsion. Choose the vacuum lift \(e\in E_0\), and use the creation-normalized section
\[
s(v)=v_{-1}e.
\]
Write
\[
X_r(v)=v_{r-1}e,\qquad r\ge1,\qquad
t_1=Te\in S_1\otimes_RN.
\]

The state Hasse identity is already valid in this module:
\[
\boxed{
X_{r+j}T^{[j]}
=(-1)^j\binom{r+j-1}{j}X_r.
}
\tag{1}
\]
Indeed,
\[
(T^{[j]}v)_{r+j-1}
=(-1)^j\binom{r+j-1}{j}v_{r-1}.
\]
This uses the divided translation of the state \(v\in S\). It does not construct an operator \(T_E^{[j]}\) on \(E\).

The first endpoint translation operator is already part of the conformal module:
\[
T_Es(v)=s(Tv)+v_{-1}t_1.
\tag{2}
\]
Thus \(t_1=0\) makes the actual \(T_E\) block diagonal in the normalized splitting. It does not prove higher divided covariance.

## A literal finite current obstruction

For homogeneous \(a\in S_h\), \(r\ge1\), and an original functional
\(\eta\in S_{h-r}^{\vee}\), define the cycle
\[
\boxed{
\begin{aligned}
\mathcal D_{r,j}(a;\eta)
={}&Q(a,r+j-1;\eta T^{[j]})\\
&-(-1)^j\binom{r+j-1}{j}
Q(a,r-1;\eta).
\end{aligned}
}
\tag{3}
\]
A functional on a negative grade is zero. Every term in (3) is in the original total-degree-zero sphere source. Under a genuine period character \(\chi\),
\[
\chi(\mathcal D_{r,j}(a;\eta))
=\eta\!\left(
T^{[j]}X_{r+j}(a)
-(-1)^j\binom{r+j-1}{j}X_r(a)
\right).
\tag{4}
\]
The order of the actual endpoint operator in (4) is the opposite of the state composition in (1).

There is an unconditional finite boundary for \(j!\) times (3). Put, for \(0\le\ell<j\),
\[
\begin{aligned}
R_\ell&=Q(a,r+\ell-1;\eta T^\ell),\\
K_\ell&=z_2^{r+\ell}\,
\omega\otimes a\otimes(\eta T^\ell)\otimes\mathbf1,\\
C_\ell&=Q(\omega,0;\eta T^\ell a_{r+\ell}),\\
c_\ell&=(-1)^{j-\ell-1}(r+\ell+1)_{j-\ell-1},
\end{aligned}
\]
where \((x)_m=x(x+1)\cdots(x+m-1)\), and \((x)_0=1\). The full five-residue formula gives
\[
d_2K_\ell=(r+\ell)R_\ell+R_{\ell+1}-C_\ell.
\tag{5}
\]
The \(C_\ell\) term is the actual opposite translation endpoint; it has not been removed by a vacuum-mode matching argument.

Finite iteration of (5) gives
\[
R_j-(-1)^j(r)_jR_0
=\sum_{\ell=0}^{j-1}c_\ell(d_2K_\ell+C_\ell).
\]
Since \(T^j=j!T^{[j]}\) on the original seed and
\((r)_j=j!\binom{r+j-1}{j}\), this is
\[
\boxed{
j!\,\mathcal D_{r,j}(a;\eta)
=d_2\!\left(\sum_{\ell=0}^{j-1}c_\ell K_\ell\right)
+\sum_{\ell=0}^{j-1}c_\ell C_\ell.
}
\tag{6}
\]

If \(S_1=0\), every \(C_\ell\) is zero as a source row. For a general extension with \(t_1=0\), its genuine period character kills those rows because
\[
\chi(C_\ell)=\eta T^\ell a_{r+\ell}t_1.
\]
Neither assertion divides \(j!\). At residue characteristic \(p\), the first possible new divided defect is \(j=p\); (6) only annihilates its value by \(p\) up to a unit when the translation contacts vanish.

This is a specified source obstruction, not a claim that all these defect cycles are nonzero for a holomorphic target. Additional full-state relations may fill a particular combination. The state Hasse quotient and the first-order translation boundary alone give (6), with its displayed coefficient.

## What an endpoint divided action adds

Suppose an actual completed additive Hasse action is given on \(E\):
\[
D(z)=\sum_{j\ge0}D_jz^j,\qquad
D_iD_j=\binom{i+j}{i}D_{i+j},\qquad D_0=I.
\]
The series is understood in the graded completion. Require
\[
D_1=T_E,\qquad D_j|_{S\otimes N}=T^{[j]},
\]
and full field covariance
\[
D(z)Y_E(a,x)=Y_E(a,x+z)D(z).
\tag{7}
\]
The restrictions to the quotient \(S\) are the original state divided translations. Physical grading, when imposed, is retained: \(D_j\) has degree \(j\), and \(L_0|_{E_m}=mI\).

Let
\[
t_j=D_je\in S_j\otimes_RN\qquad(j\ge1).
\]
The coefficient of (7) on the actual vacuum lift gives the stronger endpoint relation
\[
\boxed{
\begin{aligned}
T^{[j]}X_{r+j}
={}&(-1)^j\binom{r+j-1}{j}X_r\\
&+\sum_{h=1}^j(-1)^{j-h}
\binom{r+j-1}{j-h}W_{r+h-1}(t_h),
\end{aligned}
}
\tag{8}
\]
where \(W_m(t_h)(v)=v_mt_h\). Thus (3) evaluates to the specified sum of higher endpoint contacts, rather than automatically to zero.

The coaction law itself gives
\[
\boxed{
T^{[i]}t_j=\binom{i+j}{i}t_{i+j}.
}
\tag{9}
\]
In particular,
\[
j\,t_j=T^{[j-1]}t_1.
\tag{10}
\]
Even if \(t_1=0\), the coefficient \(t_p\) can therefore remain \(p\)-torsion. Differentiating the additive action or requiring its derivative to be the actual \(L_{-1}\) does not discard that channel. Physical \(\mathbb G_m\)-grading fixes the degree of \(t_p\), not its value.

There is also a concrete distinction between existence and covariance. When \(t_1=0\), the normalized underlying \(R\)-module splitting defines block-diagonal operators
\[
D_j^0(x+s(v))=T^{[j]}x+s(T^{[j]}v).
\]
They satisfy the Hasse group law and have derivative \(T_E\). Equation (4) is a vacuum coefficient of their failure to satisfy (7). A different compatible action could have nonzero \(t_j\); the block-diagonal action is not silently promoted to a compatible vertex-module action.

## The all-Hasse trace relation retains the endpoint

Assume the additional action (7), and write
\[
E_r(q)=\operatorname{Tr}_S(L_{-r}X_rq^{L_0}),\qquad r\ge2.
\]
All traces contract the actual finite free grades with their original duals. They take values in \(N\), not necessarily in \(R\).

The integral Virasoro identity on \(S\) is
\[
T^{[j]}L_{-r}
=\sum_{\ell=0}^j
\binom{r+\ell-2}{\ell}
L_{-r-\ell}T^{[j-\ell]}.
\tag{11}
\]
Move the outer \(T^{[j]}\) around the rectangular trace and use (1). Then use (8) on the right side of (11). The result is
\[
\boxed{
\begin{aligned}
&(-1)^j\binom{r+j-1}{j}q^jE_r\\
&\quad=\sum_{\ell=0}^j
(-1)^{j-\ell}
\binom{r+\ell-2}{\ell}
\binom{r+j-1}{j-\ell}
E_{r+\ell}
+\mathcal C_{r,j}(q),
\end{aligned}
}
\tag{12}
\]
where every endpoint term is specified by
\[
\begin{aligned}
\mathcal C_{r,j}(q)
=\sum_{\ell=0}^{j-1}\sum_{h=1}^{j-\ell}
&(-1)^{j-\ell-h}
\binom{r+\ell-2}{\ell}
\binom{r+j-1}{j-\ell-h}\\
&\times
\operatorname{Tr}_S
\left(L_{-r-\ell}
W_{r+\ell+h-1}(t_h)q^{L_0}\right).
\end{aligned}
\tag{13}
\]
The \(h=1\) summands vanish by the accepted integral current trace lemma, since \(t_1\in S_1\otimes N\). Higher \(h\) are actual different state channels.

For \(j=2\), (12) becomes the concrete new identity
\[
\boxed{
\begin{aligned}
\binom{r+1}{2}q^2E_r
={}&\binom{r+1}{2}E_r
-(r^2-1)E_{r+1}
+\binom r2E_{r+2}\\
&+\operatorname{Tr}_S
\left(L_{-r}W_{r+1}(t_2)q^{L_0}\right).
\end{aligned}
}
\tag{14}
\]
In particular,
\[
\boxed{
3q^2E_2
=3E_2-3E_3+E_4
+\operatorname{Tr}_S
\left(L_{-2}W_3(t_2)q^{L_0}\right).
}
\tag{15}
\]
At this stage the first dyadic bad-index trace retains the actual weight-two endpoint defect \(t_2\). Neither \(2t_2=Tt_1\) nor the current-free hypothesis allows two to be canceled. The full physical covariance supplies the separate trace cancellation proved next.

## A translation-invariant lift would suffice

There is a precise positive criterion stronger than \(Te=0\). If the compatible action (7) admits a vacuum lift with
\[
D_je=0\qquad\text{for every }j\ge1,
\tag{16}
\]
then every \(X_r\) vanishes.

To prove this, take \(a\in S_h\), fix \(r\ge1\), and choose \(j=p^s\) larger than both \(h-r\) and \(r-1\). The source grade of \(X_{r+j}(a)\) is negative, so it is zero. Equation (8) reduces to
\[
0=(-1)^j\binom{r+j-1}{j}X_r(a).
\]
The binomial coefficient is congruent to one modulo \(p\), by the base-\(p\) digit formula, and is therefore a unit in the original DVR. Hence \(X_r(a)=0\). This uses a unit binomial coefficient, not division by \(p\), two, or the holomorphic clearing coefficient.

The normalized section is then a module splitting: all nonnegative modes kill \(e\), and the full iterate identity gives the standard vacuum-like-vector map \(v\mapsto v_{-1}e\). Consequently every genuine sphere period character coming from such an extension vanishes.

The original sphere construction has not supplied (16), and a compatible additive action without (16) still retains (8)–(10). This criterion is therefore not a new integral projectivity theorem for the holomorphic seed.

## Physical covariance cancels every higher trace contact

The full physical hypothesis in (7) is stronger than the first-order relation. It supplies a cancellation for every \(t_h\), including \(h=2^a\), without setting these states to zero.

Since \(L_me=0\) for \(m\ge0\), integral conjugation by the actual Hasse action gives
\[
L_mD(z)e
=D(z)\sum_{\ell=0}^{m+1}
\binom{m+1}{\ell}z^\ell L_{m-\ell}e
=z^{m+1}D(z)t_1.
\]
Consequently
\[
\boxed{
L_mt_h=T^{[h-m-1]}t_1\qquad(m\ge0),
}
\tag{17}
\]
with a negative divided index interpreted as zero. In particular,
\[
h\,t_h=T^{[h-1]}t_1,\qquad
L_1t_2=t_1,\qquad L_2t_2=0.
\]
The last equality uses physical \(L_0e=0\). It is not an assertion for the unphysical Jordan stress extension.

For a homogeneous state \(a\in S_h\otimes N\), write
\[
Z(a;q)=\operatorname{Tr}_S(a_{h-1}q^{L_0}),\qquad
A_\ell(a;q)=
\operatorname{Tr}_S(T^{[\ell]}a_{h+\ell-1}q^{L_0}).
\]
Rectangular cyclicity and the integral mode commutator give
\[
(1-q^\ell)A_\ell
=q^\ell\sum_{d=1}^{\ell}
\binom{h+\ell-1}{d}A_{\ell-d}.
\]
The unique formal-series solution, with \(A_0=Z(a;q)\), is
\[
\boxed{
A_\ell(a;q)
=\binom{h+\ell-1}{\ell}
\left(\frac q{1-q}\right)^\ell Z(a;q).
}
\tag{18}
\]
One verifies the solution by the ordinary integral binomial identity; only formal-series units \(1-q^\ell\) are inverted.

The current trace lemma and the state Hasse identity imply
\[
Z(T^{[j]}t_1;q)=0.
\]
Thus (17) gives
\[
\boxed{
h\,Z(t_h;q)=0,\qquad
Z(L_mt_h;q)=0\quad(m\ge1).
}
\tag{19}
\]

Now put
\[
F_{r,h,\ell}(q)
=\operatorname{Tr}_S
\left(L_{-r}T^{[\ell]}
(t_h)_{r+h+\ell-1}q^{L_0}\right),
\qquad r\ge1.
\]
The full Virasoro commutator with \(a=t_h\) has leading coefficient \(rh+\ell\). Every other term is a balanced trace of a positive Virasoro descendant of \(t_h\), hence zero by (18)–(19). Moving the positive mode around the original rectangular trace therefore gives
\[
\begin{aligned}
(1-q^{r+\ell})F_{r,h,\ell}
={}&q^{r+\ell}
\sum_{d=1}^{\ell}
\binom{r+h+\ell-1}{d}F_{r,h,\ell-d}\\
&+q^r(rh+\ell)A_\ell(t_h;q).
\end{aligned}
\tag{20}
\]
The last term is zero. Indeed,
\[
\boxed{
(rh+\ell)\binom{h+\ell-1}{\ell}
=h\left[
r\binom{h+\ell-1}{\ell}
+\binom{h+\ell-1}{\ell-1}
\right],
}
\tag{21}
\]
where the last binomial is zero for \(\ell=0\). Equation (19) applies. Induction on \(\ell\), beginning with \(\ell=0\), gives
\[
F_{r,h,\ell}=0.
\]

Finally, full integral skew symmetry expresses the complete endpoint return as
\[
W_{r+h-1}(t_h)(v)
=\sum_{\ell\ge0}(-1)^{r+h+\ell}
T^{[\ell]}(t_h)_{r+h+\ell-1}v.
\]
The sum is finite in each trace coefficient. Therefore
\[
\boxed{
\operatorname{Tr}_S
\left(L_{-r}W_{r+h-1}(t_h)q^{L_0}\right)=0
\qquad(r,h\ge1).
}
\tag{22}
\]
This is the trace cancellation of the full higher endpoint, not a deletion of that endpoint as a state or current chain. It proves \(\mathcal C_{r,j}=0\) in (12) for every \(r,j\).

In particular the actual physically graded, fully covariant extension satisfies
\[
3q^2E_2=3E_2-3E_3+E_4.
\tag{23}
\]
No factor two has been divided, and the analogous higher \(2^a\)-distribution relations are all available.

## A finite higher-distribution argument kills the selected character

Assume the genuine sphere character has image killed by the integer \(p^k\). This holds for a character of the accepted finite torsion sphere carrier over the local DVR: a sufficiently large integer power of the residue prime annihilates that carrier, including in the ramified case.

Fix a trace coefficient \(q^m\), with \(m\ge2\), and an index \(2\le r\le m\). Choose
\[
j=p^s>m,\qquad
s\ge k+v_p((m-1)!).
\tag{24}
\]
Only \(\ell\le m-r\) on the right side of (12) can contribute. For those indices,
\[
\begin{aligned}
\binom{r+j-1}{j}
&=\binom{j+r-1}{r-1}\equiv1\pmod{p^k},\\
\binom{r+j-1}{j-\ell}
&=\binom{j+r-1}{r+\ell-1}\equiv0\pmod{p^k}
\quad(1\le\ell\le m-r).
\end{aligned}
\tag{25}
\]
To see this integrally, regard each binomial as its polynomial numerator divided by the indicated factorial. At \(j=0\), the first has value one and the others zero. The difference numerator is divisible by \(j\), while every denominator has \(p\)-valuation at most \(v_p((m-1)!)\). This proves (25), without inverting \(p\).

The left side of (12) has no \(q^m\) coefficient because \(j>m\). All higher-\(\ell\) terms vanish in the \(p^k\)-torsion image by (25); the endpoint term is zero by (22). The remaining coefficient is a unit multiple of \([q^m]E_r\). Hence
\[
\boxed{E_r(q)=0\qquad(r\ge2).}
\tag{26}
\]
This uses the actual additional divided action at one finite index (24) for each finite grade. It does not rescale the original selected primitive or change its \(\alpha\).

Physical grading also gives \(s_\omega=L_0e=0\). The accepted full normal-product trace identity then gives
\[
\boxed{\theta_{\chi,\omega}(q)=0.}
\tag{27}
\]
Consequently the canonical weighted period has the genuine character value
\[
\boxed{\chi(W_n)=0.}
\tag{28}
\]

For the coefficient needed by \(W_n\), only \(m\le n-2\) is used. A single \(j=p^s\) satisfying the corresponding maximum in (24) suffices for that finite window. Its state and endpoint operations are still actual higher Hasse operations; a bounded output span is not assumed to provide them.

Equations (26)–(28) hold for a genuine sphere character whose extension admits the full compatible endpoint action (7) and physical grading. The original source only supplied state Hasse identities and the factorial-cleared comparison (6). No uniform endpoint lift into the physical selected span has been constructed here.


## Scope for the canonical selected sum

The canonical incoming aggregate is
\[
W_n=\frac D6\sum_{r=0}^{n-2}(n-r-1)\Theta_{r,\omega},
\]
with its actual reflected source and lower original dual conductors retained in [the selected-period comparison](selected-single-factor-period.md#the-complete-trace-adjoint-fixes-the-canonical-weights). For a genuine character \(\chi\),
\[
\chi(W_n)=\frac D6[q^{n-2}]
\frac{\theta_{\chi,\omega}(q)}{(1-q)^2}.
\]

Equations (6) and (12) do not turn this character into an ordinary zero-mode trace or into the selected physical quadratic cap. They identify the extra endpoint covariance and higher vacuum-defect channels that a proposed divided-translation evaluation must carry. The opposite vacuum value, original \(\alpha\), mixed exchange field and selected exterior block remain unchanged.

A holomorphic relation or a physical comparison must still supply the compatible endpoint action on the actual selected character. The strict physical output span does not automatically provide a uniform Hasse lift of its original dual extension. The established result is the actual finite covariance-defect boundary (6), the full conditional Hasse trace law (12), and the selected-character vanishing (28) under that explicitly additional endpoint-action hypothesis. No unscaled boundary in the original sphere source or complete physical quadratic comparison is asserted.
