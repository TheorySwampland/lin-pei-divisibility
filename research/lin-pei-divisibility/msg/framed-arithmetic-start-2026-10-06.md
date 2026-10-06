# Framed arithmetic resumption

The entry, fixed problem, exact critical-parity count, and complete Clifford phase have been read. Their recorded verification is reused. The active question is the vanishing of the exact count for codes with nonzero fourfold tensor; the tensor-zero theorem is complete and will not be reopened.

## Fixed input

For an actual framed VOA of central charge $24n$, use $D\subset\mathbb F_2^{48n}$, $C=D^\perp$, and the complete actual phase $t_\beta+B(\beta,-)$. Only supports $\beta$ with $|\beta|=8k\le16n$ and $\mu_\beta=|\beta|/2-\dim(\beta D)=0$ contribute to critical parity. Their actual outside words satisfy

\[
\langle v,u\rangle=t_\beta(u)+B(\beta,u)
\quad\text{for all }u\in H_\beta=\ker(D\to\mathbb F_2^{\operatorname{supp}\beta}),
\]

and are counted when $w=|v|\le2n-k$ and

\[
(2n-k-w)\mathbin{\&}(44n-6k-1)=0.
\]

The support-zero term is the corresponding count in $C$. It must be retained. The resulting parity is independent of the realized relative twist $B$, but its common value is not yet known to vanish.

## Independent task

### Supported-code structure

For the reusable `u16_pair_review` agent: study the remaining multiplicity-one supports and their interaction through actual fusion. Seek a structural pairing or reduction of the count, not a new proof of the completed tensor-zero case. A potentially useful elementary observation is that $R=\beta D=C_I$ is Type II self-dual when $\mu_\beta=0$. It has no repeated coordinate columns, since a repetition would put a word of weight two in $R^\perp=R$. Thus every global equal-column class meeting $I$ has size one. Determine whether the overlap of two such supports, together with the exact Clifford fusion correction, yields a useful cancellation or forces a code decomposition. Preserve every outside coset. Report substantial findings in a new, uniquely named `msg/` reply; mailbox messages should contain only a summary and path. Do not edit canonical files or reopen completed mixed cases.

### Generating polynomial

For the reusable `elliptic_review` agent: study the exact polynomial reduction modulo two. Put $z=c^{12}$ and $W_\beta(a,b)=c^{-|I^c|/2}Q_\beta(z)$, where $a\sqrt c+b\sqrt c=1$ and $(a\sqrt c)(b\sqrt c)=z$. Then

\[
Z_V\equiv z^{-2n}\sum_{\mu_\beta=0}z^{|\beta|/8}Q_\beta(z)\pmod2.
\]

Modularity makes the displayed numerator an even polynomial of degree at most $2n$. The target is its coefficient of $z^{2n}$. Investigate whether the actual phase constraints force a stronger Frobenius or derivative identity, or give a counterexample to a proposed strengthening using an already verified actual family. The formal partial Golay character is not an actual counterexample. Avoid a generic degree-four exponential-sum bound, which is already known to be too weak. Send detailed findings through a new `msg/` reply. No canonical edits.

## Author task

Lacia will work directly with the actual outside-coset equations and the finite count, looking for a cancellation identity involving overlapping multiplicity-one supports. New claims will receive independent review before they are recorded as established research results. The optional local torus corollary left at the pause is not the active assignment.
