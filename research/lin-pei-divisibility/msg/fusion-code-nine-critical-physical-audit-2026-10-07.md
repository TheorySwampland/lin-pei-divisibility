# Physical projection at central charge 144

**PASS.** The proposed quarter-sector and untwisted projections, and the pure-sector divisibility by $2^{10}$, hold for the actual canonical real-thirty-two action with the length-nine code. The mixed quarter flux requires the shifted self-insertion trace in (3) below. No numerical coherent ground phase or new classification of phase families is needed.

The full [entry](../ENTRY.md), the entire [joint code gate](modular-current-free-code-gate-2026-10-07.md), and the entire frozen [real-thirty-two character theorem](../work/extraspecial-thirty-two-character-divisibility.md) were read for this bounded audit. Set $n=6$, $D=32$, $k=9$, $A=C_2^{10}$, and $B=C_9/\langle\mathbf1\rangle=C_2^4$, so $E=A\oplus B$ has order $2^{14}$. The canonical joint action, anomaly trivialization, and positive extension theorem are supplied by the joint gate and the independently derived [stage construction](fusion-second-orbifold-stage-feasibility-2026-10-07.md).

## Mixed quarter flux

Fix $x=(v,b_0)$ with $q(v)=1$. Its real complex structure is $J_x=\operatorname{diag}((-1)^{(b_0)_j})M_v$. The actual twisted module has two unique ground lines, both at weight $9/2$. With respect to the $J_x$ current their charges are $\pm36$. Its two even quarter-twisted Fock branches each have nine blocks of sixteen complex creation directions. At weight six the excess is six quarter-units; occupation parity is automatically even.

Put $H_v=v^\perp\subset A$. The actual ordinary coherent operators on $E$ preserve both ground lines on $H_v\oplus B$, and every Pauli label outside $H_v$ exchanges the lines. Commutation forces their ground characters to agree. Write this common character as $\lambda_x$, and let $\chi_x$ be the character selected by the coherent magnetic extension. Define

\[
\eta=\lambda_x\chi_x^{-1},\qquad
\eta_A=\eta|_{H_v},\qquad \alpha=\eta|_B.
\tag{1}
\]

No values of these actual characters are chosen. Self-insertion gives $\eta(v,b_0)=-1$, because the ground weight is $9/2$ and $\chi_x(x)=1$.

Let $F(b)$ be the trace of code sign $b$ on the degree-six excitation space of one Fock branch, and let $m_\alpha$ be its honest $\alpha$-multiplicity. Since total occupation parity is even, changing a mask by $\mathbf1$ does not change this action. In each complex block a code insertion acts by its real sign, independently of $v$ and $b_0$. Thus

\[
m_\alpha=\frac1{16}\sum_{b\in B}\alpha(b)F(b),\qquad
A_6=[t^3]\prod_{j\ge0}(1+t^{2j+1})^{72}
=\binom{72}{3}+72=59712.
\tag{2}
\]

For the insertion $(v,b)$, the Pauli matrix acts on a degree-one creation direction in block $j$ by $i(-1)^{(b_0)_j+b_j}$, up to the harmless simultaneous inverse convention. Its dual degree-three direction has the corresponding phase $i^3$. Degree six therefore supplies $i^6=-1$, so the two distinguished excitation traces and the ground relation are

\[
F_{0,b}=F(b),\qquad
F_{v,b}=-F(b+b_0),\qquad
\eta_A(v)\alpha(b_0)=-1.
\tag{3}
\]

Consequently the $w=0$ and $w=v$ terms together contribute $4\cdot16\,m_\alpha$ to the full character-projector numerator. Replacing $F(b+b_0)$ by $F(b)$ before applying the last relation would lose the mixed-flux normalization.

For $w\in H_v\setminus\{0,v\}$, both relevant real traces vanish in each individual Pauli block. Hence its sixteen-dimensional complex action in every block has eight eigenvalues of each sign, either $\pm1$ or $\pm i$. Code signs and the choice of $b_0$ preserve this balance. The excitation trace at degree six is $-(-1)^{q(w)}A_6$, independent of $b$. The $B$ average of these terms vanishes unless $\alpha=1$.

For $w\notin H_v$, the insertion reverses the $J_x$ current. There are at most six creation operators at this excess, so the two charge intervals are $[30,42]$ and $[-42,-30]$. Neither contains zero; every such insertion has trace zero, for every code insertion.

If $\alpha=1$, equation (3) gives $\eta_A(v)=-1$. Write $\eta_A=(-1)^\ell$. The quadratic Gauss sum $G=\sum_{w\in H_v}(-1)^{q(w)}\eta_A(w)$ is $\pm32$, since $q+\ell$ descends to the nonsingular eight-dimensional quotient. The two removed terms $w=0,v$ both equal one. Dividing the complete numerator by $|E|=16384$ gives exactly

\[
d_x=
\begin{cases}
m_\alpha/256,&\alpha\ne1,\\
(m_1+A_6)/256-A_6G/512
=(m_1+A_6)/256\pm A_6/16,&\alpha=1.
\end{cases}
\tag{4}
\]

The notation $m_1$ here is the trivial-character multiplicity, denoted $m_0$ in additive character notation. Equation (4) makes no claim that its two Gauss signs or its characters can be selected independently across fluxes.

## Pure code ground

There are six nonzero code classes with complementary weights three and six. Each has minimum six. Use its weight-three representative: the twisted fermions have ninety-six real Ramond directions and one hundred ninety-two real NS directions. At weight six the entire ground is one half-spin representation of $\operatorname{Spin}(96)$ of dimension $2^{47}$; the other old lattice coset has minimum twelve. There are no positive-energy excitations at this weight.

For an insertion, restrict its actual orthogonal matrix to the ninety-six Ramond directions. The half-spin character is one half of the sum or difference of the products of $2\cos(\theta_j/2)$ and $2i\sin(\theta_j/2)$ over forty-eight planes.

If its Pauli label is zero, the insertion negates zero, one, two, or three complete thirty-two-dimensional Ramond blocks. Both products vanish for mixed signs; otherwise the trace has magnitude $2^{47}$. A nonzero singular Pauli insertion has forty-eight positive and forty-eight negative real directions, independently of the code signs, so both products vanish. An anisotropic insertion has forty-eight angles $\pm\pi/2$; both products have magnitude $2^{24}$, so their half-sum or half-difference is zero or has magnitude $2^{24}$.

The actual coherent ground operator may multiply this Spin implementation by a unit scalar. It is an involution in an ordinary representation of $E$, so its trace is an integer; the nonzero scalar cannot change the magnitudes just found. Every actual insertion trace therefore lies in $\{0,\pm2^{24},\pm2^{47}\}$. For every coherent selected character,

\[
\dim\bigl(M_{(0,b),\chi}\bigr)_6
=\frac1{2^{14}}\sum_{y\in E}\chi(y)^{-1}
\operatorname{Tr}_{M_{(0,b),6}}\phi_{(0,b)}(y)
\ \in\ 2^{10}\mathbb Z.
\tag{5}
\]

The remaining nine pure code classes have minimum eight and do not contribute at weight six. Nonzero singular Pauli fluxes have minimum nine and likewise do not contribute.

## Untwisted projection

The seed spinor begins at weight eighteen, so weight six lies entirely in the NS exterior Fock space. It has degree twelve in half-energy units, hence automatically even fermion parity. Let $T(b)$ be the degree-twelve NS trace of a pure code sign, and let $m_{\mathrm{NS}}$ be the dimension of its $B$-invariant space. Then

\[
m_{\mathrm{NS}}=\frac1{16}\sum_{b\in B}T(b),\qquad
D_6=[t^6]\prod_{j\ge0}(1+t^{2j+1})^{144}.
\tag{6}
\]

Every nonzero Pauli insertion is balanced inside each real thirty-two-dimensional block. Multiplication by any code sign preserves that balance. The singular and anisotropic products have the same degree-twelve coefficient $D_6$, because the corresponding reduced degree six is even. Averaging over $A$ and $B$ therefore gives

\[
d_{\mathrm{untw}}
=\frac{m_{\mathrm{NS}}+1023D_6}{1024}.
\tag{7}
\]

There is no additional GSO factor in (2), (4), or (7). Exact evaluation of the multiplicities and their arithmetic consequences is a separate calculation; this audit certifies the physical trace model and projection normalization only.

## Review

The author read the entire saved audit back and checked all seven displays. The coordinating agent independently derived the mixed self shift, the half-spin trace alternatives, and the untwisted average and agreed with all three physical conclusions before this note was saved. The coordinating agent then read this entire saved seven-display audit and passed it without correction, including the finite-order ground scalar and all projection normalizations.
