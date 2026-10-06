# An actual barrier to stronger framed generating parity

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this result. The Markdown style skill is applied. This note preserves an actual framed family disproving a stronger generating-polynomial congruence. It uses the passed [Clifford realization theorem](framed-clifford-phase.md#explicit-singular-section) and the exact [critical parity reduction](framed-critical-parity-count.md); it does not assume independently chosen sector signs.

## Result

There is an actual strongly rational holomorphic framed VOA $U$ of central charge $32$ such that

\[
\boxed{
\dim U_1=1,
\qquad
\operatorname{ch}U=\frac{E_4}{\eta^8}(j-991).}
\tag{1}
\]

Consequently, for every $n\ge2$, the actual framed VOA

\[
W^{(n)}=U\otimes V_{E_8}^{\otimes(3n-4)}
\]

has central charge $24n$ and character

\[
\boxed{P_n(j)=j^{n-1}(j-991).}
\tag{2}
\]

Let $c$ denote the Ising character of highest weight $1/16$, put $z=c^{12}$, and reduce coefficients modulo two. The critical parity reduction gives $j=z^{-2}$. Hence the numerator of this family is exactly

\[
\boxed{R_n(z)=z^{2n}\overline{P_n}(z^{-2})=1+z^2.}
\tag{3}
\]

Thus neither $R_n=1$ nor $R_n\in\mathbb F_2[z^4]$ is a universal consequence of actual framed fusion, even for odd $n\ge3$. Membership in $\mathbb F_2[z^{2^a}]$ fails for every $a\ge2$. Equivalently, the stronger character congruence $\operatorname{ch}W\equiv\eta^{-24n}\pmod2$ fails in this family. The polynomial square root has nonzero derivative, $(\sqrt{R_n})'=1$, and the second Hasse derivative is $D_z^{(2)}R_n=1$.

These VOAs satisfy critical divisibility. For $n\ge2$, equation (2) gives $P_n(0)=0$. The proved [constant-term congruence](modular-route.md#constant-term-lemma) therefore gives $24\mid\dim W^{(n)}_n$. For example, at charge $48$ that dimension is

\[
947304-991\cdot744=210000.
\]

The failure concerns intermediate numerator coefficients, not the conjectured vanishing of its coefficient at $z^{2n}$.

## Graph code

Let $G$ be the extended binary Golay code of length $24$, and let $d$ repeat each coordinate twice. Use the already verified triply even code

\[
D_0=d(G)+\langle a\rangle\subset\mathbb F_2^{48},
\qquad a=\sum_{i=0}^{23}e_{2i}.
\tag{4}
\]

It has dimension thirteen and contains the all-one word. Its exact generator convention is `golay_section()` in the [Clifford checker](framed_clifford_phase_check.py). For completeness, the binary cyclic generator before parity extension is

\[
g(t)=1+t+t^5+t^6+t^7+t^9+t^{11}.
\]

Take the twelve rows $t^ig(t)$ for $0\le i\le11$ and extend each by its parity in coordinate $23$. To obtain the ordered basis of $D_0$, start with the all-one word, then append the doubled rows in that order, then $a$, retaining a row exactly when it increases the rank. The length-$48$ block occupies bits $0$ through $47$.

Let $E=\operatorname{RM}(1,4)$ on the sixteen points of $\mathbb F_2^4$, with ordered basis the constant one followed by its four coordinate functions. Both $D_0$ and $E$ are triply even. Use their complete actual reference sections $t^0,t^E$ from the Clifford construction.

For a coefficient mask $m\in\mathbb F_2^{13}$ in the displayed $D_0$ basis, define the five coordinates of a linear map $\phi:D_0\to E$ by pairing with

\[
(\ell_0,\ell_1,\ell_2,\ell_3,\ell_4)
=(\mathtt{1fab},\mathtt{534},\mathtt{1256},\mathtt{1278},\mathtt{c9c}).
\tag{5}
\]

The masks are hexadecimal integers, with the first basis coordinate in the least significant bit. The first bit of $\ell_0$ is one and the first bits of the other four masks are zero, so $\phi(\mathbf1)=\mathbf1$. Define

\[
D=\{(\beta,\phi\beta):\beta\in D_0\}\subset\mathbb F_2^{64},
\qquad C=D^\perp.
\tag{6}
\]

The graph has dimension thirteen, is triply even, and contains the all-one word. The sixteen new coordinate columns are the affine space $\ell_0+\langle\ell_1,\ldots,\ell_4\rangle$. They are distinct from one another and from the forty-eight original columns, as the exact checker verifies. Thus all sixty-four columns are distinct, and $C$ has no word of weight two.

## Compatible actual phase

The section used for the graph is

\[
\boxed{
t_{(\beta,\phi\beta)}(u,\phi u)
=t^0_\beta(u)+t^E_{\phi\beta}(\phi u).}
\tag{7}
\]

This formula satisfies the complete Clifford identities, including overlaps. Indeed, the ordered-coordinate cocycle on two concatenated blocks satisfies

\[
\mathcal E(a_0\oplus a_1,b_0\oplus b_1)
=\mathcal E(a_0,b_0)+\mathcal E(a_1,b_1)+|a_1||b_0|
\pmod2.
\]

In every row-polarization or fusion application, the block words are intersections of two words in a triply even code. Their weights are divisible by four, so the cross term vanishes. The half triple-intersection correction adds as an integer over the two blocks. The complete polarization and fusion laws therefore add. The singularity identity adds too, because $\phi$ sends the all-one word to the all-one word. Thus (7) is a maximal singular fusion section of the actual graph-code module space. The [actual realization theorem](framed-clifford-phase.md#explicit-singular-section) gives a strongly rational holomorphic framed extension $U$ with codes $(C,D)$.

There is also a finite global certificate. The [companion checker](framed_generating_parity_barrier_check.py) compares (7) with the canonical length-$64$ Clifford section on all $8192$ supports. Their difference is the bilinear twist whose thirteen row masks are

\[
\begin{gathered}
\mathtt{0},\ \mathtt{1778},\ \mathtt{1278},\ \mathtt{1ed6},\ \mathtt{136e},\ \mathtt{1ad6},\ \mathtt{173e},\\
\mathtt{1b28},\ \mathtt{4d2},\ \mathtt{14fe},\ \mathtt{b4a},\ \mathtt{14a8},\ \mathtt{afe}.
\end{gathered}
\tag{8}
\]

The comparison checks linearity in the support variable, symmetry, and $B(\beta,\beta)=B(\beta,\mathbf1)$. Since the two rows have the same polarization, comparison on a code basis checks their complete difference. This identifies (7) explicitly with a member of the proved realized relative family.

## Full weight-one count

The graph weight distribution is

\[
1+24y^{16}+912y^{24}+6318y^{32}+912y^{40}+24y^{48}+y^{64}.
\tag{9}
\]

The ordinary code sector contributes no weight-one vector: $C$ has no weight-two word, and the tensor of vacuum Ising modules has no weight-one vector. A nonzero support of weight greater than sixteen has Ising ground weight greater than one. Thus only the twenty-four supports of weight sixteen remain.

Each such support has $\phi(\beta)=0$. Its restriction rank is eight, so its exact multiplicity is $2^{16/2-8}=1$. Its outside kernel has dimension five. Equation (7) makes its outside row precisely $t^0_\beta$, because the second support is zero. The outside-vacuum word occurs exactly when this row vanishes on the kernel.

For all twenty-four supports, the checker computes a kernel basis and tests the full condition. Exactly one support passes: its original Golay coefficient mask is $\mathtt{aee}$, with first-block support mask $\mathtt{c0c03030fc3}$. It contributes one ground vector. The other twenty-three sectors contribute none at weight one. Therefore $\dim U_1=1$, including every sector and every possible oscillator contribution. An independent full-kernel enumeration checked all thirty-two kernel elements for each candidate, reproducing this unique ground; every other kernel row had sixteen zeros and sixteen ones.

## Character and tensor family

Multiplying the character by $\eta^{32}$ cancels its scalar multiplier and its vacuum pole. The result is a holomorphic modular form of weight sixteen with constant coefficient one. The basis $E_4^4,E_4\Delta$ of $M_{16}(\operatorname{SL}_2(\mathbb Z))$ gives

\[
\eta^{32}\operatorname{ch}U=E_4^4+aE_4\Delta.
\]

Put $f=E_4/\eta^8$. Then $f^3=j$ and $f=q^{-1/3}(1+248q+\cdots)$, so

\[
\operatorname{ch}U=f^4+af=f(j+a).
\]

Its weight-one coefficient is $992+a$. The exact dimension one forces $a=-991$, proving (1). Tensoring with $3n-4$ copies of the actual framed $E_8$ lattice VOA preserves all required hypotheses, gives central charge $24n$, and has character

\[
f^{3n-3}(j-991)=j^{n-1}(j-991).
\]

This proves (2). The established Ising reduction gives $z^2=\Delta$ and $E_4=1$ modulo two, hence $j=z^{-2}$. Substitution proves (3) for every $n\ge2$ without extrapolating a finite coefficient computation.

## First derivative and critical coefficient

The ordinary first-derivative identity is already forced sector by sector. In the [critical-count notation](framed-critical-parity-count.md#ising-reduction-modulo-two), write $U_\beta(z)=z^kQ_\beta(z)$ for a multiplicity-one sector and let $L=48n-8k$. Substituting $z=x(1+x)$ gives

\[
U_\beta(x(1+x))
=\sum_{v\in\mathcal C_\beta}
x^{k+|v|}(1+x)^{k+L-|v|}.
\tag{10}
\]

Integral grading implies $|v|\equiv k\pmod2$, so both exponents of every summand are even. Define

\[
H_\beta(x)=\sum_{v\in\mathcal C_\beta}
x^{(k+|v|)/2}(1+x)^{(k+L-|v|)/2}.
\tag{11}
\]

Complement closure gives $H_\beta(x)=H_\beta(1+x)$. Since the invariant ring is $\mathbb F_2[x^2+x]$, there is a unique $S_\beta$ such that $H_\beta(x)=S_\beta(x(1+x))$. Injectivity of the substitution proves

\[
U_\beta=S_\beta^2,
\qquad
\sqrt{R_n}=\sum_{\mu_\beta=0}S_\beta.
\tag{12}
\]

Thus $R_n'=0$ supplies no additional coupling among the actual sector phases. The missing critical parity is precisely

\[
[z^n]\sum_{\mu_\beta=0}S_\beta=0.
\]

The actual family above has $\sum S_\beta=1+z$, so its derivative is one while the required coefficient vanishes for every $n\ge2$. A uniform derivative or higher Frobenius identity would therefore be stronger than the needed statement and is false.

The [actual odd-sector example](code-triangle-sector-counterexample.md) separately excludes imposing fourth-power membership on individual sectors: for every odd $n$, a genuine multiplicity-one sector has coefficient one at $z^{2n}$, where $2n$ is not divisible by four. The critical argument must retain cancellation among the actual sectors.

## Verification and review

The companion command is

```console
uv run python research/lin-pei-divisibility/work/framed_generating_parity_barrier_check.py
```

The completed exact computation checked the graph code, all $8192$ phase rows, every potentially contributing weight-one support, the realized relative twist, and the resulting character coefficient. The [independent derivation review](../msg/framed-generating-polynomial-family-review-2026-10-06.md) reran that computation and independently enumerated every element of the twenty-four outside kernels. All checks passed.

The canonical checker has the same executable content as the passed message-stage checker; only its documented command path changed. A focused readback verifies this equality and resolves its imports from the canonical location, without rerunning the completed enumeration. The [independent complete saved-file review](../msg/framed-generating-barrier-saved-family-review-2026-10-06.md) passed the actual realization, phase, complete count, central-charge scope, character, and precise parity boundary. It independently confirmed the checker readback and executable AST equality without repeating the enumeration. All local file links and heading anchors were checked. No assertion of universal critical evenness is made.
