# TMF height-two character obstruction

Status: completed coefficient and Borel-construction result. The reference character comparison formerly left open here is proved in [the framed sigma comparison](framed-sigma-comparison.md), completing Lin–Pei divisibility for the framed subclass. The coefficient and construction derivations below were recorded on 2026-10-02 and are unchanged; these status references were updated on 2026-10-06 after the comparison's final review. The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The frozen [normalization audit](tmf-character-normalization.md) is unchanged.

This note concerns the prime $2$. It proves that height-two localization retains the required $2$-primary character obstruction, and constructs a class from a triply-even coordinate-sign representation with a chosen String structure. The separate comparison selects a String structure whose class has the character of the specified actual framed VOA. Neither this construction nor that comparison proves the universal conjecture for arbitrary unframed VOAs.

## Coefficient image

Let $R=L_{K(2)}\mathrm{TMF}$ at $2$, let $n\ge1$, and use the standard normalization $|c_4|=8$, $|c_6|=12$, $|\Delta|=24$, and $j=c_4^3/\Delta$. Put

\[
A_n=2^{\max(0,\,2-v_2(n))}.
\]

The edge map to completed modular forms has image

\[
\boxed{
\operatorname{im}\left(\phi_2:\pi_{-48n}R\longrightarrow
\Delta^{-2n}\mathbb Z_2[[j]]\right)
=\Delta^{-2n}\left(A_n\mathbb Z_2+j\mathbb Z_2[[j]]\right).}
\tag{1}
\]

The precise completion theorem is [Behrens, arXiv:1901.07990v2, Proposition 1.6.14, p.31](https://arxiv.org/pdf/1901.07990v2#page=31):

\[
\pi_*R\cong(\pi_*\mathrm{TMF})^{\wedge}_{(2,c_4)}.
\tag{2}
\]

Proposition 1.6.12 on the same page identifies $R$ with $E_2^{hG_{48}}$, including the Galois action. Thus a class only in Morava $E_2$ would not suffice for (1).

[Hopkins, Proposition 4.6, printed p.292/PDF p.10](https://abel.math.harvard.edu/~dafr/M392C-2012/Readings/Hopkins.pdf#page=10), gives the integral edge-image basis $a_{i,\epsilon,k}c_4^ic_6^\epsilon\Delta^k$, with $i\ge0$, $\epsilon\in\{0,1\}$, and multipliers

\[
a_{i,\epsilon,k}=
\begin{cases}
24/\gcd(24,k),&i=\epsilon=0,\\
2,&\epsilon=1,\\
1,&i>0,\ \epsilon=0.
\end{cases}
\]

Periodicity extends this description to $k\in\mathbb Z$, as detailed in the predecessor normalization audit. Independently, [Bauer, Section 8.2, p.32](https://arxiv.org/pdf/math/0311328#page=32), gives the minimal surviving $2$-primary multiples

\[
\Delta^{8a},\qquad2\Delta^{8a+4},\qquad
4\Delta^{4a+2},\qquad8\Delta^{2a+1}.
\tag{3}
\]

Here is the completion argument, including the constant coefficient. In degree $-48n$, the normal-form degree equation

\[
8i+12\epsilon+24k=-48n
\]

forces $\epsilon=0$, $i=3s$ for $s\ge0$, and $k=-2n-s$. Hence the uncompleted target is $\Delta^{-2n}\mathbb Z_{(2)}[j]$, whose $(2,c_4)$-completion is $\Delta^{-2n}\mathbb Z_2[[j]]$. Globally its edge image is

\[
\Delta^{-2n}\left(A_n\mathbb Z_{(2)}+j\mathbb Z_{(2)}[j]\right).
\]

Define $C_n(\Delta^{-2n}F(j))=F(0)$. Every positive $c_4$-divisible homogeneous term has zero $C_n$. Therefore elements of $(2,c_4)^m$ have constant coefficient in $2^m\mathbb Z_{(2)}$, and $C_n$ extends continuously after completion. Equation (2) approximates each local class by global classes. Their constant coefficients lie in the closed subgroup $A_n\mathbb Z_2$, proving the necessary inclusion in (1).

For the reverse inclusion, $A_n\Delta^{-2n}$ already lifts globally. For each $s>0$, first lift $c_4\Delta^{-2n-s}$, whose multiplier is one, and multiply by the chosen lift of $c_4^{3s-1}$. This produces a lift of $\Delta^{-2n}j^s$ divisible by $c_4^{3s-1}$. Arbitrary $2$-adic linear combinations of these lifts converge in (2), proving sufficiency. This proof does not specialize $c_4=0$ in an integral Weierstrass chart and does not require a torsion-sensitive identity between arbitrarily chosen homotopy lifts of modular-form identities.

If $Z_V=\sum b_pj^p$ is the character of a VOA in the specified class, the predecessor audit establishes $b_0\equiv\dim V_n\pmod{24}$. Consequently a class with edge image $\Delta^{-2n}Z_V$ would imply precisely the required $2$-primary divisibility $A_n\mid\dim V_n$. This implication is conditional on the character identification, not merely on the existence of some class in $\pi_{-48n}R$.

## String lift

Let $D\subset\mathbb F_2^r$ be a triply-even binary linear code, and let

\[
\rho_D=\bigoplus_{a=1}^{r}\operatorname{sign}(p_a)
\]

be its real coordinate-sign representation. Its bundle over $BD$ admits a String lift. This assertion does not require $r=48n$ or $\mathbf1\in D$.

Choose a basis $d_1,\ldots,d_k$ of $D$ and dual classes $x_i\in H^1(BD;\mathbb F_2)$. Write $W_i=|d_i|$ and $I_{ij}=|\operatorname{supp}(d_i)\cap\operatorname{supp}(d_j)|$. Weight polarization gives $8\mid W_i$ and $4\mid I_{ij}$. The formulas

\[
w_1(\rho_D)=\sum_iW_ix_i,
\qquad
w_2(\rho_D)=\sum_i\binom{W_i}{2}x_i^2+
\sum_{i<j}(W_iW_j-I_{ij})x_ix_j
\]

therefore vanish, so a Spin lift exists.

The mixed degree-four classes must be included. Positive-degree integral cohomology of $B(C_2)^k$ has exponent $2$, by the split integral Künneth calculation. Reduction modulo $2$ is consequently injective in degree four. If $\beta$ is the integral Bockstein and $u_i=\beta(x_i)$, a basis of $H^4(BD;\mathbb Z)$ over $\mathbb F_2$ is

\[
u_i^2,\qquad u_iu_j\ (i<j),\qquad
\beta(x_ix_jx_\ell)\ (i<j<\ell).
\tag{4}
\]

Indeed, its reduction is $\operatorname{Sq}^1H^3(BD;\mathbb F_2)$, with basis

\[
x_i^4,\qquad x_i^2x_j^2,\qquad
x_i^2x_jx_\ell+x_ix_j^2x_\ell+x_ix_jx_\ell^2.
\]

Restriction to the cyclic subgroup generated by $v=(v_i)$ evaluates these basis elements with coefficients $v_i$, $v_iv_j$, and $v_iv_jv_\ell$, respectively. These squarefree Boolean monomials are independent functions of $v$. Thus cyclic restriction detects all of $H^4$ in this case, including the triple classes in (4).

For any Spin lift, the spin characteristic class satisfies $\lambda=p_1/2$ and $\lambda\bmod2=w_4$; see [Čadek–Vanžura, printed p.391](https://mat.uab.cat/pubmat/fitxers/download/FileType%3Apdf/FolderName%3Av41%282%29/FileName%3A41297_05.pdf). On the cyclic subgroup generated by a codeword $v$,

\[
w_4(\rho_D)|_{\langle v\rangle}
=\binom{|v|}{4}t^4=0,
\]

because $8\mid|v|$. Injective reduction and cyclic detection imply $\lambda(\rho_D)=0$. The same argument shows independence from the chosen Spin lift on $BD$. Since $B\mathrm{String}$ is the homotopy fibre of $\lambda:B\mathrm{Spin}\to K(\mathbb Z,4)$, a String lift exists. For a fixed Spin lift, its choices form an $H^3(BD;\mathbb Z)$-torsor. No preferred choice is supplied by this existence argument.

## Euler class and trace

Now take $r=48n$ and choose a String structure $\ell$ on $\rho_D$. [Ando–Hopkins–Rezk, Theorem 12.3, PDF p.38](https://rezk.web.illinois.edu/koandtmf.pdf#page=38), supplies an $E_\infty$ String orientation of $\mathrm{tmf}$ refining the sigma orientation. Pulling its Thom class back along the zero section gives

\[
e_\sigma(\rho_D,\ell)\in\mathrm{tmf}^{r}(BD)
\longrightarrow R^{r}(BD).
\tag{5}
\]

This is ordinary cohomology of the Borel bundle. It requires no genuine finite-$D$ Thom isomorphism.

[Strickland, Proposition 8.3 and Definition 8.4, PDF pp.25–26](https://arxiv.org/pdf/math/0011109#page=25), constructs the $K(2)$-local duality and transpose maps for finite groupoids. Applied to $D\to1$, these give

\[
\eta_D:L_{K(2)}S\longrightarrow L_{K(2)}\Sigma^\infty BD_+,
\qquad
x_\ell:=\eta_D^*e_\sigma(\rho_D,\ell)\in\pi_{-48n}R.
\tag{6}
\]

Thus the construction lands in $R$ itself, not only in Morava $E_2$.

After mapping to Morava $E_2$ and extending to its HKR character coefficient ring, [Ganter, Theorem 7.6, p.21, Proposition 7.9 and Corollaries 7.10–7.11, p.23](https://arxiv.org/pdf/math/0407021#page=23), identifies this trace with

\[
\operatorname{ch}(x_\ell)
=\frac1{|D|}\sum_{g,h\in D}\Xi_{g,h}
\bigl(e_\sigma(\rho_D,\ell)\bigr).
\tag{7}
\]

All pairs occur because $D$ is an elementary abelian $2$-group. The rational character formula represents the integral Morava-$E$ augmentation. Ganter supplies the factor $1/|D|$; the older Ando–French orbifold definition is unnormalized.

Two elementary normalization facts are useful. If some coordinate has $(g_a,h_a)=(0,0)$, the restriction of $\rho_D$ to $\langle g,h\rangle$ has a trivial summand, and its Euler class vanishes. If $\mathbf1\in D$, shifting both holonomies by $\mathbf1$ converts this into the support-overlap exclusion $(g_a,h_a)=(1,1)$. This reindexing is a bijection and changes no averaging factor.

Also, $\rho_D$ does not descend to $\bar D=D/\langle\mathbf1\rangle$, since $\mathbf1$ acts as $-I$. Relative phases may descend, but the trace in (7) remains over $D$. If $\delta$ is inflated from $\bar D$ and $F$ denotes an Euler-character summand, grouping the four lifts gives

\[
\frac1{|D|}\sum_{D^2}\delta F
=\frac1{2|\bar D|}\sum_{\bar D^2}\bar\delta(\bar g,\bar h)
\sum_{a,b\in\mathbb F_2}F(g+a\mathbf1,h+b\mathbf1).
\tag{8}
\]

In particular, quotient phases alone do not justify replacing the denominator by $|\bar D|$.

## Character boundary

[Ando–French, Theorem 9.1, PDF p.16](https://arxiv.org/pdf/math/0308068#page=16), proves that changing a $BU\langle6\rangle$ lift by $u\in H^3(BD;\mathbb Z)$ multiplies the sigma-orientation character by a discrete-torsion factor $\delta_u(g,h)$. Lemma 8.6 identifies the basic multiplier with the Weil pairing; Remark 10.2, p.17, describes cocycle antisymmetrization. For elementary abelian $2$-groups the resulting factors are alternating bicharacters valued in $\{\pm1\}$.

The real String-change comparison used here is a deduction, not the literal statement of that complex theorem. Realification satisfies $\lambda(W_{\mathbb R})=-c_2(W)$ for an $SU$ bundle, hence induces degree $-1$ between the $K(\mathbb Z,3)$ lifting fibres. Together with the AHR refinement, this identifies the same change-of-lift multiplier for real String Euler classes; inversion does not change the $2$-torsion signs. It controls variation after a reference lift is fixed. It supplies neither a preferred reference lift nor its VOA character.

The reference requirement, now proved by [the framed sigma comparison](framed-sigma-comparison.md), is to find, for the actual framed VOA under consideration, a String lift $\ell$ for which

\[
\boxed{\phi_2(x_\ell)=\Delta^{-2n}Z_V.}
\tag{9}
\]

The completed proof identifies the coherent torsion-point sigma-Euler phases with the actual Clifford phases in [the framed phase note](framed-clifford-phase.md), including vacuum normalization and compatibility at vanishing Euler factors. Its additional ingredient is the intrinsic partial Thom pullback in a fixed real coordinate frame, computed through matched complex restrictions. The scalar theta factors, zero locus, averaging denominator, and relative discrete-torsion freedom alone would not prove this reference equality. Arbitrary String choices must still not be declared to have the normalized VOA vacuum.

The separate [phase handoff](framed-sigma-phase-gap.md) records a normalization warning from [Berwick-Evans, arXiv:1410.5500, Example 8.14](https://arxiv.org/pdf/1410.5500): for the auxiliary rank-$16$ Klein-four representation $8\operatorname{sign}\oplus8\operatorname{sign}$, the product String choice gives zero after gauging, whereas another choice gives the $E_8$ theta series divided by $\Delta$. That branch checked this complex analytic example against the primary calculation. It reinforces the need to select the reference String lift and is not used in the proof of (1)–(8). The same handoff records an integral virtual-representation generation calculation by weighted affine-flat indicators, but no positivity or coherent phase-cancellation theorem. That calculation is not assumed here.

With (9) now proved in the separate comparison, (1) supplies the required $2$-primary divisibility directly, without global TMF descent. Combining it with the established framed factor three proves the full target for every framed VOA in the specified class. The universal unframed case remains open.

## Review

Before this note was written, separate readers checked the coefficient completion and image, the String-obstruction calculation including mixed classes, and the Borel orientation and normalized trace against the cited sources. The author read the complete saved note and the separate phase handoff and returned PASS on the stated scope and derivations. The supervising literature reader independently reviewed the complete saved note and returned PASS on (1)–(8), including completion continuity, convergent lifts, mixed degree-four classes, Spin/String dependence, Euler degree, normalized trace, the quotient identity, and the scoped realification deduction. Those derivations remain frozen. The later proof of (9) passed the independent and supervising whole-file reviews recorded in [the completed comparison](framed-sigma-comparison.md#review); the research lead authorized these status-link updates after that final gate.
