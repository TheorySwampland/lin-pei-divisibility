# Reverse framed orbifold and its arithmetic barrier

This note studies the actual reverse eigenspace in the [framed involution reduction](framed-orbifold.md). The full entry, fixed problem, and Markdown skill were read on 2026-09-29. Every module below belongs to the given holomorphic framed VOA or to its explicitly constructed orbifold. The argument does not substitute another VOA with the same structure codes.

## Exact reverse congruence

Let the frame length be \(N=48n\), let its structure codes be \((C,D)\) with \(C=D^\perp\), and put \(s=\dim D\) and \(d=\dim V_n\). For an even word \(\delta\notin C\), use the actual reduction

\[
g=\tau_\delta,\qquad
D_0=D\cap\delta^\perp,\qquad
A=\bigoplus_{\alpha\in D_0}V^\alpha,\qquad
W=A\oplus B_{\delta,0},
\]

where

\[
B_{\delta,0}
=\bigoplus_{\alpha\in D_0}J_\delta\boxtimes_{V_C}V^\alpha,
\qquad J_\delta=M_C(0,\delta).
\]

The negative eigenspace of the reverse involution of \(W\) is exactly \(B_{\delta,0}\). Set

\[
e_\delta=\dim(V_n)^{-g},\qquad
b_\delta=\dim(B_{\delta,0})_n,\qquad
d_\delta'=\dim W_n=d-e_\delta+b_\delta.
\]

The other half of the \(g\)-twisted module has half-integral weights, so its grade \(n\) is zero. The [two-cusp involution congruence](involution-route.md) therefore gives

\[
b_\delta\equiv\operatorname{Tr}_{V_n}g
=d-2e_\delta\pmod{24}.
\tag{1}
\]

The [individual Ising trace identity](framed-arithmetic.md) gives

\[
e_\delta\equiv\operatorname{wt}(\delta)\,d/3\pmod2.
\]

Here \(3\mid d\), and every allowed \(\delta\) is even. Thus

\[
\boxed{b_\delta\equiv d\pmod4
\quad\text{for every allowed reduction }\delta.}
\tag{2}
\]

For \(a=1\) or \(2\), equation (2) implies

\[
2^a\mid b_\delta\quad\Longleftrightarrow\quad2^a\mid d.
\tag{3}
\]

In particular the reverse condition needed for Lin–Pei, with \(a=\max(0,2-v_2(n))\), cannot be improved by choosing a different even word: all choices have the same residue relevant to that condition. Proving the condition directly from the actual reverse modules would still prove the desired theorem. Equation (3) identifies the missing fact; it does not prove that fact or exclude an independent structural proof.

There is a sharp loss of information in the forward direction. Equations (1) and the dimension formula give

\[
d_\delta'\equiv2d-3e_\delta\pmod{24},
\qquad 2\mid d_\delta'.
\tag{4}
\]

Thus every first reduction already produces an even distinguished coefficient, regardless of the original parity. The lattice endpoint alone does not recover the lost parity. The same applies to division by two in a congruence modulo four; such division must retain the weakened modulus.

## Sum over every reduction

There is an exact aggregate identity, including all actual choices simultaneously. Let

\[
Q=\operatorname{Even}_N/C,\qquad |Q|=2^{s-1}.
\]

For \(\delta\in Q\), define \(B_{\delta,0}\) by the preceding formula, including \(B_{0,0}=V\). The definition is independent of the representative of \(\delta\). Let \(x,y,z\) denote the Ising characters with highest weights \(0,1/2,1/16\), respectively, and set

\[
E_\varepsilon^L(x,y)
=\sum_{\substack{0\le j\le L\\j\equiv\varepsilon\ (2)}}
\binom Lj x^{L-j}y^j,
\qquad E_0^0=1,\quad E_1^0=0.
\]

Then

\[
\boxed{
\sum_{\delta\in Q}\operatorname{ch}B_{\delta,0}
=E_0^N(x,y)
+\sum_{\substack{\alpha\in D\\\alpha\ne0}}
2^{|\alpha|/2-1}z^{|\alpha|}
E_{\,|\alpha|/8\bmod2}^{N-|\alpha|}(x,y).
}
\tag{5}
\]

All characters here use the common normalization \(q^{L_0-n}\). In particular (5) concerns actual modules, although the aggregate has no asserted VOA multiplication.

To prove (5), first fix a proper nonzero support \(I=\operatorname{supp}\alpha\), and put \(t=|I|\), \(L=N-t\), and \(u=\operatorname{rank}(D\to\mathbb F_2^I)\). The [exact sector multiplicity](framed-route.md) gives

\[
\operatorname{ch}V^\alpha
=2^{t/2-u}z^t\sum_{v\in v_0+P}x^{L-|v|}y^{|v|},
\qquad P=\operatorname{proj}_{I^c}C,
\qquad \dim P=L-s+u.
\tag{6}
\]

Every vector of \(P\) is even, because both \(C\) and its restriction to \(I\) have even weights. Integrality of the weights in \(V^\alpha\) fixes the parity of \(v_0\) to \(\varepsilon=t/8\pmod2\).

Fusion with \(J_\delta\) shifts the outside labels by \(\delta|_{I^c}\); it does not change their multiplicity. The allowed classes for this support form

\[
Q_I=\{\delta\in Q:\langle\delta,\alpha\rangle=0\},
\qquad |Q_I|=2^{s-2}.
\]

Because \(\delta\) is even and its restriction to \(I\) is even, its outside restriction is even too. The restriction map

\[
Q_I\longrightarrow\operatorname{Even}_L/P
\]

is surjective: every even outside word can be lifted by setting the inside coordinates to zero. Its target has size \(2^{s-u-1}\), so every fiber has size \(2^{u-1}\). Consequently, summing (6) over \(Q_I\) replaces the outside coset enumerator by \(2^{u-1}E_\varepsilon^L\). The total multiplicity becomes \(2^{t/2-1}\), as in (5).

For \(\alpha=0\), the modules \(J_\delta\) sum to the code VOA of \(\operatorname{Even}_N\), giving the first term. For \(\alpha=\mathbf1\), every \(\delta\in Q\) is allowed; each sector consists of the all-\(1/16\) constituent with multiplicity \(2^{N/2-s}\). Summation gives \(2^{N/2-1}z^N\), exactly the corresponding term of (5). This also verifies the endpoint cases without using the formula for \(|Q_I|\) outside its proper-support range.

## Aggregate divisibility and its limit

The nonzero support sizes are multiples of eight. If \(t\ge16\), the corresponding coefficient \(2^{t/2-1}\) in (5) is divisible by 128. If \(t=8\), the outside parity is odd and \(L=48n-8\) is divisible by eight. For odd \(j\),

\[
j\binom Lj=L\binom{L-1}{j-1}
\]

shows that every coefficient of \(E_1^L\) is divisible by eight. Multiplication by \(2^{8/2-1}=8\) supplies a factor of 64. Therefore (5) implies a congruence of polynomials in the three Ising characters with integral coefficients:

\[
\sum_{\delta\in Q}\operatorname{ch}B_{\delta,0}
\equiv E_0^N(x,y)\pmod{64}.
\tag{7}
\]

Every term has integral total grading, so the same congruence holds coefficientwise in its normalized \(q\)-series. At grade \(n\), the even-code VOA agrees with \(V_{D_{24n}^+}\): the omitted spinor begins at weight \(3n>n\). If \(d_{\mathrm{lat}}=\dim(V_{D_{24n}^+})_n\), then

\[
\boxed{\sum_{\delta\in Q}b_\delta\equiv d_{\mathrm{lat}}\pmod{64}.}
\tag{8}
\]

The [lattice theorem](voa-route.md) gives \(24\mid d_{\mathrm{lat}}\), hence the sum in (8) is divisible by eight. Combining this with (2) gives only

\[
2^{s-1}d\equiv0\pmod4,
\]

which supplies no constraint for \(s\ge3\). Dividing the aggregate by \(|Q|\) cannot preserve the original modulus. The exact identity (5) retains information which might support a further argument, but this uniform sum does not settle the general reverse condition.

As a concrete consistency check, use the frame on \(V_{E_8}^{\otimes3}\) obtained from the three \(D_8^+\) lattice presentations. Here \(n=1\), \(s=3\), \(d=744\), and the three nonzero classes have \(b_\delta=256\). Thus the sum is \(1512\). The even-code coefficient is \(\dim(V_{D_{24}})_1=1128\), and the three support-16 contributions in (5) each give 128: \(1512=1128+3\cdot128\).

## Pointwise frame group obstruction

Let \(h\) be the reverse involution of \(W\), and let \(K\) be the subgroup of \(\operatorname{Aut}(W)\) fixing each Ising frame vector. The code subalgebra of \(W\) is \(V_E\), with \(E=C+\langle\delta\rangle\). Restriction to this subalgebra gives a homomorphism from \(K\) into an abelian group of sign characters of \(E\). This follows directly from [Lam–Yamauchi, Lemma 6.2(1)](https://arxiv.org/abs/math/0605176v3): an automorphism of a code VOA fixing the frame acts by a character on its code summands.

The reverse involution restricts to \(+1\) on \(V_C\) and \(-1\) on \(J_\delta\subset V_E\). Its restriction is therefore nontrivial. Every commutator in \(K\) has trivial restriction, so

\[
\boxed{h\notin[K,K].}
\tag{9}
\]

This prevents an argument that writes this particular \(h\) as a commutator inside the pointwise frame group and uses triviality of determinants on commutators to force \(b_\delta\) even. It also prevents realizing \(h\) as the central commutator of an extraspecial subgroup contained in \(K\). It does not exclude a larger group moving the frame, a different frame, or a direct constraint on the actual code-coset sector. The missing reverse divisibility must use further information beyond these particular fixed-frame mechanisms.

## Extended doubling source check

A potentially stronger route uses a different frame or recognizes the given VOA directly. Lam–Shimakura, [arXiv:1010.5303v2, Theorem 2.19](https://arxiv.org/abs/1010.5303v2), restates Lam's Theorem 3.9 as follows: a given holomorphic framed VOA whose support code embeds in an extended doubling \(\mathcal D(E)\), with \(E\) doubly even, is isomorphic to an even unimodular lattice VOA or its inversion orbifold. The displayed theorem has no central-charge or length hypothesis. This is a statement about the given VOA, rather than existence of some VOA with that code.

There is a provenance issue for applying that statement uniformly in \(n\). It appears in a subsection titled “Triply even codes of length 48”; the original [Lam article](https://doi.org/10.1007/s00220-011-1212-2) was not accessible in full during this check. The author's earlier [2010 RIMS report](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1687-02.pdf), Section 3, verifies the construction from lattices and their inversion orbifolds but does not contain the converse theorem. Thus the length-free restatement has been checked directly, while the original proof and its ambient scope have not. This note does not promote that unresolved scope check to an independently audited family theorem. If the unrestricted scope is confirmed, the already proved lattice and inversion-orbifold results immediately give full Lin–Pei divisibility for that family.

## Independent review

The `framed_chain_review` agent independently checked the actual reverse congruence, every case of the aggregate identity, the coefficientwise modulus 64, the lattice comparison, the pointwise-group obstruction, and the \(E_8^3\) example on 2026-09-29. It found no error and approved the stated scope. The extended-doubling paragraph records a separate incomplete source check. No full framed 2-primary theorem is claimed.
