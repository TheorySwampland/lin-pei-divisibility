# Independent audit of the cyclic-four spectral comparison

Status: passed. This review reconstructs [the cyclic-four candidate](modular-c4-sigma-candidate-2026-10-06.md), especially its equations (6)–(11), from the universal cubical sigma recipe and the theta transition law. It also checks [the subsequent pointwise comparison](modular-c4-pointwise-comparison-2026-10-06.md). An independent subreader separately reconstructed the Fourier projection, eta normalization, parity restriction, and rank-twenty-four root count. The actual quotient-action gate has its separate physical review; the frozen framed theorem was not re-audited or used to establish the parity theta identity below.

## Representation and specified lift

Write $N=8m$ and $R(C_4)=\mathbb Z[\chi]/(\chi^4-1)$. Direct expansion gives

\[
A=1-3\chi+3\chi^2-\chi^3,\qquad
B=2\chi^3-2\chi,\qquad
C=2-2\chi^2.
\]

Consequently $2A+B+3C=8(1-\chi)$, and the two decompositions in candidate equation (5) are exact integral representation-ring identities. The difference between them is exactly $B$.

Both complex bundles have the stated integral vanishing over $BC_4$. For $W_0$, the first Chern coefficient is $N$ and the second is $N(N-1)/2=4m(8m-1)$. For $W_1$, using weights $1^{N-2},(-1)^2$, they are

\[
c_1:(N-4),\qquad
c_2:\frac{(N-4)^2-N}{2}=4(8m^2-9m+2).
\]

All are divisible by four. Reversing two complex planes preserves the real orientation. The specified cubical presentations therefore supply the required complex lifts, and $H^3(BC_4;\mathbb Z)=0$ eliminates any difference between their equivalence classes and another lift over the same underlying complex bundle.

Only the universal formula in [the spectral Euler recipe](../work/complex-sigma-clifford-comparison.md#spectral-euler-evaluation) is needed: multiply the canonical cube sections according to the virtual representation identity, then apply the actual ideal inclusions. That formula works for these order-four character points without an elementary-abelian assumption. No sign-character augmentation theorem is being extended to $C_4$; the displayed integral identities provide the lift directly.

## Reconstruction of the quarter-period carry

Use the transition law

\[
\theta_1(w+M+L\tau)
=(-1)^{M+L}e^{-\pi iL^2\tau-2\pi iLw}\theta_1(w).
\]

For a cube with singleton exponents $(r_1,r_2,r_3)$ and pair $(a,b)$, reduce each singleton to residues $a_j=r_ja\bmod4$, $b_j=r_jb\bmod4$. For a subset $S$, write the sums as $4M_S+\bar a_S$ and $4L_S+\bar b_S$. Substitution of $w=(\bar a_S+\bar b_S\tau)/4$ gives the exact transition

\[
\exp\left(\pi i\left[M_S+L_S-\frac{L_S\bar a_S}{2}
+\tau\left(-L_S^2-\frac{L_S\bar b_S}{2}\right)\right]\right).
\tag{1}
\]

The three pair contributions occur with positive sign and the triple contribution with negative sign, as dictated by $\Theta^3J$. The singleton frames are already reduced. This proves the candidate carry rule directly. It is a transition of invertible-line frames, including when an ideal inclusion vanishes, and never a quotient of numerical zero values.

Let $(\alpha_A,\beta_A)$, $(\alpha_B,\beta_B)$, and $(\alpha_C,\beta_C)$ be the constant and $\tau$ coefficients from (1), for exponent triples $(1,1,1)$, $(1,1,2)$, and $(1,2,3)$. Define

\[
\alpha_0=-2\alpha_A-\alpha_B-3\alpha_C,
\qquad
\beta_0=-2\beta_A-\beta_B-3\beta_C.
\]

Independent exact evaluation gives $\beta_0=b^2/2$. The following table records the integer $H=(\alpha_0-ab/2)/2$, with rows indexed by $a$ and columns by $b$:

| $a\backslash b$ | $0$ | $1$ | $2$ | $3$ |
| --- | ---: | ---: | ---: | ---: |
| $0$ | $0$ | $-1$ | $-2$ | $-3$ |
| $1$ | $-1$ | $-3$ | $-3$ | $-2$ |
| $2$ | $-2$ | $-2$ | $-6$ | $-6$ |
| $3$ | $-3$ | $-4$ | $-5$ | $-6$ |

Thus the combined cubical multiplier for $W_0$ is

\[
e^{\pi im(\alpha_0+\beta_0\tau)}
=i^{mab}q^{mb^2/4}.
\]

The actual Euler factors are $(i\theta_1((a+b\tau)/4)/\eta^3)^N$, and $i^N=1$. Therefore the independently reconstructed value is exactly

\[
E_0(a,b)=\eta^{-3N}i^{mab}q^{mb^2/4}
\theta_1((a+b\tau)/4)^N.
\tag{2}
\]

## Second complex description

For the extra cube $B$, the constant coefficient is the following table:

| $a\backslash b$ | $0$ | $1$ | $2$ | $3$ |
| --- | ---: | ---: | ---: | ---: |
| $0$ | $0$ | $-1$ | $0$ | $1$ |
| $1$ | $-1$ | $-2$ | $-2$ | $-4$ |
| $2$ | $0$ | $-1$ | $0$ | $-1$ |
| $3$ | $1$ | $0$ | $0$ | $0$ |

Its $\tau$ coefficient is independent of $a$ and equals $(0,1,0,-1)$ as $b$ ranges from zero to three. Put $L=\mathbf1_{b\ne0}$. Equivalently,

\[
\beta_B=(2-b)L,\qquad
\alpha_B+aL\equiv a+b+ab\pmod2.
\tag{3}
\]

Let $z=(a+b\tau)/4$. The reduced inverse point is $-z+M+L\tau$, where $M=\mathbf1_{a\ne0}$. Oddness and the same transition law give

\[
\frac{\theta_1(-z+M+L\tau)^2}{\theta_1(z)^2}
=e^{\pi i[aL+(b-2)L\tau]}.
\tag{4}
\]

All signs from $M+L$ and theta oddness disappear on squaring. Multiplying (4) by the extra cube factor (3) cancels its entire $\tau$ exponent and leaves

\[
\boxed{E_1(a,b)=(-1)^{a+b+ab}E_0(a,b).}
\tag{5}
\]

The ratio computation is valid at every nonzero character pair, since a faithful character of $C_4$ has zero elliptic point only at $(0,0)$. At that remaining pair, both actual Euler inclusions vanish, proving the same equality without a ratio. Equations (2) and (5) are therefore valid on all sixteen pairs.

The two carry tables and both exact $\tau$ identities were separately reconstructed using rational arithmetic in a short Python computation executed with `uv run --no-project python`. Every check used (1), not the candidate outputs as input.

## Fourier projection and eta power

Write $\mathbf1=(1,\ldots,1)$, use $k\in\mathbb Z^N$ for the theta Fourier index, and put $S=\sum k_i$. The given theta series yields

\[
\theta_1((a+b\tau)/4)^N
=\sum_k(-1)^S i^{aS}
q^{\|k+\mathbf1/2\|^2/2+b(S+N/2)/4}.
\]

Here $(-i)^N=1$ and $i^{aN/2}=1$. Multiplying by (2) and (5), and using $Nb^2/32=mb^2/4$, completes the square exactly:

\[
E_\delta(a,b)
=\eta^{-3N}\sum_k
(-1)^{S+\delta b}
i^{a[S+mb+2\delta(1+b)]}
q^{\|k+(b+2)\mathbf1/4\|^2/2}.
\tag{6}
\]

The normalized trace is $\frac14\sum_{a,b=0}^3E_\delta(a,b)$. Summing over $a$ imposes

\[
S\equiv-mb-2\delta(1+b)\pmod4.
\]

On the surviving residue class, $(-1)^S=(-1)^{mb}$. Thus equation (6) proves candidate equation (8), with prefactor $\eta^{-N}$ after multiplication by $\eta^{2N}$. No extra factor of four remains.

For $\delta\equiv m\pmod2$, all residual signs are positive, and

\[
[-mb-2\delta(1+b)]-m(b+2)
=-2(m+\delta)(b+1)\equiv0\pmod4.
\]

Reducing $b+2$ to $c\in\{0,1,2,3\}$ translates $k$ by an integral all-one vector. Its coordinate sum is $N\equiv0\pmod4$, so the residue condition is unchanged. The surviving vectors are exactly

\[
k+c\mathbf1/4\in c(a+me_1)+K.
\]

The four sums therefore form $\Theta_{L_m}$. Consequently

\[
\boxed{\tau_GE_{m\bmod2}
=\eta^{-3N}\Theta_{L_m}
=\eta^{-2N}Z_{V_{L_m}}.}
\tag{7}
\]

This is the asserted equation (9), including its eta exponent.

## Parity restriction and the rank-twenty-four edge

The multiplier in (5) is positive exactly when both $a$ and $b$ are even. Therefore

\[
\tau_GE_0+\tau_GE_1
=\frac12\sum_{u,v=0}^1 E_0(2u,2v).
\]

A direct half-period evaluation, using (2), gives

\[
\frac12\sum_{u,v}E_0(2u,2v)
=\frac{\theta_2^N+\theta_3^N+\theta_4^N}{2\eta^{3N}}
=\eta^{-2N}Z_{V_{D_N^+}}.
\tag{8}
\]

In particular, the factors from $\theta_1(\tau/2)=iq^{-1/8}\theta_4$ and $\theta_1((1+\tau)/2)=q^{-1/8}\theta_3$ cancel the Gaussian factors because $N=8m$. This proves candidate equation (10) directly, without invoking the frozen framed theorem.

At $N=24$, $L_3=K+\mathbb Z(a-e_1)$. The integer coset contributes the $552$ roots $e_i-e_j$. The half-integral coset has squared norm at least six. In the first quarter-integral coset, the nearest-coordinate vector has squared norm $3/2$, and reaching norm two requires exactly one coordinate to change from $1/4$ to $-3/4$. This gives the twenty-four vectors $a-e_i$; the opposite coset contributes their negatives. Hence there are $600$ roots, and $\dim(V_{L_3})_1=624$. The character is $j-120$. The parity lattice has weight-one dimension $1128$ and character $j+384$.

Since $m=3$ selects $\delta=1$ and $\eta^{-48}=\Delta^{-2}$, equations (7)–(8) prove both stated edges:

\[
\phi_2(x_{s_1})=\Delta^{-2}(j-120),\qquad
\phi_2(x_{s_0})=504\Delta^{-2}.
\]

## Pointwise comparison

The additional pointwise derivation also passes. Put $v=\mathbf1/4$ and $c=v+me_1$. For momentum $p=z+jv$ with $S=\sum z_i$, direct pairing gives

\[
e^{2\pi i(c,p)}=i^{S+3mj}.
\tag{9}
\]

This agrees with the explicit physical centralizer system at $m=3$. More generally it acts by the original fermion automorphism on vertex operators, since $c-v$ pairs integrally with the integer momentum lattice. Its fourth power is one and its phases are multiplicative under addition of momenta. On the parity sector $j=2$, its phase is $(-1)^m i^S$, which selects precisely the Spin choice $s_{m\bmod2}$ relative to the canonical $SU$ action $i^S$.

Rewriting (6) with $(-1)^S=i^{2S}$ gives the single-pair spectral phase

\[
i^{(a+2)S+mab+2\delta(a+b+ab)}.
\]

The physical phase for the common shifts $j=b+2$, $k=a+2$ is

\[
i^{(a+2)S+3m(a+2)(b+2)}.
\]

Their constant-exponent difference is, modulo four,

\[
2(\delta-m)(a+b+ab).
\]

It vanishes for the selected Spin choice. Reduction of $j$ by four shifts the Fourier index by $\mathbf1$, changing $S$ by $N=8m$ and hence leaving the phase unchanged. Both expressions have prefactor $\eta^{-N}$ after multiplying the spectral Euler value by $\eta^{2N}$. This proves the claimed pointwise equality, including zero terms, rather than merely an equality after averaging.

Finally the theta-characteristic expression is consistent: $\vartheta[j/4;k/4]^N$ contributes $i^{kS}(-1)^{mjk}$ termwise, so the physical trace is $i^{mjk}\eta^{-N}\vartheta[j/4;k/4]^N$. For $m=3$ this is the stated $i^{3jk}$ multiplier.

## Scope

No missing carry, sign, projection denominator, or eta factor was found. The spectral reconstruction and pointwise phase calculation pass for all $m\ge1$. Together with the separately established actual-action gate, they prove the proposed comparison for this cyclic-four family. The two parity-normalized Spin choices produce different traces, and the physical type-zero choice is essential. The calculation does not assert the corresponding normalization theorem for an arbitrary finite two-group, and it does not enlarge the framed class of resulting lattice VOAs.

## Assembled saved-file verdict

**PASS.** The entire saved [quartic fermion sigma comparison](../work/quartic-fermion-sigma-comparison.md) was read after assembly, including the general normalized bosonic twisted projection, pointwise comparison, source links, quotient-anomaly explanation, and final scope. The assembled statement preserves the hypotheses and normalization verified above, and its references point to the relevant spectral recipe and explicit physical construction.

The added bosonic projection calculation is correct. With $\beta=v+\delta e_1$, $\delta=m\pmod2$, and $c_m=v+me_1$, the difference $(m-\delta)e_1$ pairs integrally with $D_N^+$ because $m-\delta$ is even. For $p=x-\beta$ one therefore has

\[
e^{2\pi i(c_m,p)}
=e^{2\pi i(\beta,x)}e^{-2\pi i(c_m,\beta)}.
\]

The exact values

\[
(c_m,\beta)=\frac{3m+\delta}{4}+m\delta,
\qquad
\frac{\beta^2}{2}=\frac{m+3\delta}{4}
\]

sum to the integer $m+\delta+m\delta$. Also $2\beta\in D_N^+$, so $2(\beta,x)\in\mathbb Z$. The displayed scalar is consequently $e^{2\pi i(- (\beta,x)+\beta^2/2)}=e^{2\pi iL_0^{\rm tw}}$, since the original lattice energy and the oscillator increments are integral. This proves that the explicit physical centralizer system selects exactly the integral-weight bosonic twisted summand for every $m\ge1$.

The general shifted-set residue calculation agrees with this projection: on $v+D_\delta$, integral weight requires $S\equiv-m-2\delta\equiv m\pmod4$, and the negative half gives $S\equiv-m\pmod4$. The quotient-anomaly statement also has the claimed integral direction: inflation sends the degree-two generator of $BC_2$ to twice that of $BC_4$, whose square vanishes in $H^4(BC_4;\mathbb Z)$.

No new mathematical concern arose in the whole-file read, so no fresh numerical test was needed. This completes the final spectral saved-file gate; the note is ready to freeze within its explicitly stated cyclic-four scope.
