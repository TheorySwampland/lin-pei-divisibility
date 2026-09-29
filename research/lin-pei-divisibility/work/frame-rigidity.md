# Octad removal and frame rigidity

The full entry, the preceding [frame-minimality argument](frame-minimality.md), and the Markdown skill were read on 2026-09-29. This note strengthens the actual octad reduction, then exhibits an actual holomorphic framed setting in which all frame changes confined to the code VOA are unavailable. It does not settle the parity of the remaining sectors.

## Result

Every weight-eight support of a holomorphic framed VOA admits a local Hamming-frame replacement lowering the support-code dimension by one. The maximal-rank hypothesis from the preceding note is unnecessary. In particular, a frame minimizing \(\dim D\) has no weight-eight word in \(D\).

The other Type II restriction of length 16 behaves differently. The code VOA \(V_{d_{16}^+}\) has exactly its 16 coordinate Ising vectors and therefore has a unique unordered frame. A local frame change inside that code VOA cannot eliminate its multiplicity-one full-support sector.

There is a stronger actual obstruction: a holomorphic framed VOA at central charge 24 can have a frame with \(\dim D=13\), minimum support weight 16, and a multiplicity-one sector whose restriction is \(d_{16}^+\), while its whole code VOA \(V_C\) has only the original 48 Ising vectors. No Hamming frame move, or simultaneous combination of such moves, can start inside this \(V_C\). Global minimality of that frame is not asserted.

## Removing every octad

Let \((C,D)\) be the structure codes of the given VOA, with \(C=D^\perp\), and let \(I\in D\) have weight eight. Put \(u=\dim(D|_I)\). The restriction \(D|_I\) is doubly even and contains the all-one word of length eight. By [Lam–Yamauchi, Theorem 5.3](https://arxiv.org/html/math/0605176), it extends to a doubly even self-dual code \(H\), necessarily the Hamming code. Self-duality gives

\[
D|_I\subset H=H^\perp\subset(D|_I)^\perp=C_I.
\tag{1}
\]

Thus the actual code subVOA contains \(V_H\) on these eight coordinates, regardless of \(u\). Put

\[
m=2^{4-u},\qquad E=\operatorname{proj}_{I^c}C.
\]

Then \(m\) is both the index \([C_I:H]\) and the complete Ising multiplicity of \(V^I\), and

\[
|C|=16m|E|.
\tag{2}
\]

Use the actual Hamming module families \(A,B_e,B_d,B_f\) from [Dong–Griess–Lam, Lemma 5.12 and Theorem 5.13](https://arxiv.org/html/math/0506321), as source-audited in the preceding note. Since \(I\in C^\perp\), every original codeword has even parity on \(I\). Over each outside label \(\gamma\in E\), the local part of \(V^0\) therefore consists of \(m\) integral Hamming coset modules from \(A\). Each supplies 16 constituents without spin labels under either alternative Hamming frame. The total contribution from \(V^0\) remains \(|C|\).

The outside labels of \(V^I\) form one odd coset \(\gamma_0+E\). For each such label, its old local decomposition consists of \(m\) copies of the eight-spin tensor module. Restriction to the rational Hamming code VOA decomposes these into full-spin Hamming modules, counted with total multiplicity \(m\). Each belongs to exactly one of \(B_d,B_f\). Let the resulting total counts be \(N_d,N_f\), including multiplicities. Then

\[
N_d+N_f=m|E|.
\tag{3}
\]

Only \(V^0,V^I\) have zero outside spin support, since no other nonzero triply even support fits inside \(I\). The two replacements are actual global frames: all their Ising vectors lie in \(V_H\), commute with the unchanged outside frame, and have the same local conformal-vector sum. Their code constituents have multiplicity one by the general framed-VOA theorem. This last fact justifies counting the branching constituents even when the restriction to \(V_H\) was initially written with multiplicities; no unproved multiplicity-free restriction is assumed. The even outside labels from \(V^0\) and odd outside labels from \(V^I\) cannot collide.

Consequently the new code sizes are

\[
|C_d|=|C|+16N_d,\qquad
|C_f|=|C|+16N_f.
\tag{4}
\]

Both are at least \(|C|\), their sum is \(3|C|\), and all are powers of two. Hence

\[
\boxed{\{|C_d|,|C_f|\}=\{|C|,2|C|\}.}
\tag{5}
\]

Exactly one replacement lowers \(\dim D\) by one. Iterating the lowering choice terminates with an octad-free support code. A globally minimal frame is necessarily octad-free.

### A Hamming block outside the support code

For comparison, suppose a supported Hamming subcode lies on an eight-element set \(K\), but \(K\notin D\). Then only \(V^0\) has spin support contained in \(K\). Parity on \(K\) is a nonzero linear functional on \(C\); it descends to the outside projection because \(C_K\) is even. Exactly half of the local Hamming cosets are integral modules in \(A\), and half belong to the original odd-coset family \(B_e\). Either alternative frame retains the former and discards the latter from the new code. Thus

\[
|C_d|=|C_f|=|C|/2.
\tag{6}
\]

Both changes increase \(\dim D\) by one. In particular, from an octad-free frame, a single nontrivial supported-Hamming replacement cannot preserve or reduce the code dimension. This assertion concerns one such replacement; the preceding note's simultaneous two-block moves can preserve dimension.

## Rigidity of the indecomposable length-16 code

Use adjacent coordinate pairs and write

\[
d(x_1,\ldots,x_r)=(x_1,x_1,\ldots,x_r,x_r),
\qquad a_r=(10)^r.
\]

The indecomposable Type II code of length 16 is

\[
B=d(\operatorname{Even}_8)+\langle a_8\rangle=d_{16}^+.
\tag{7}
\]

It has dimension eight, is self-dual and doubly even, and has minimum weight four. Every word in \(a_8+d(\operatorname{Even}_8)\) has weight eight. Its weight-four words are therefore exactly the unions of two complete coordinate pairs.

An eight-coordinate set contains at most four complete pairs and hence at most \(\binom42=6\) weight-four words of \(B\). A supported Hamming code would contain 14 such words. Therefore \(B\) contains no supported copy of \(H_8\).

The directly inspected [Lam–Sakuma–Yamauchi classification, Proposition 3.8 and Corollary 3.9](https://arxiv.org/html/math/0507371), says that, for a code of minimum weight greater than two, every noncoordinate Ising vector lies in a supported Hamming-code subVOA. This theorem applies to all Ising vectors, not only those of \(\sigma\)-type. The proposition is labelled `prop:3.7` in the source TeX, but its rendered number is 3.8.

It follows that

\[
\boxed{V_B\text{ has exactly 16 Ising vectors and one unordered frame}.}
\tag{8}
\]

This is stronger than failure of the two alternative Hamming frames: there is no alternative frame inside this local code VOA. The statement does not classify Ising vectors in a larger ambient commutant or extension containing \(V_B\).

## An actual frame where all code-VOA moves stop

Let \(G\subset\mathbb F_2^{24}\) be the extended binary Golay code, a doubly even self-dual \([24,12,8]\) code, and set

\[
D=d(G)+\langle a_{24}\rangle\subset\mathbb F_2^{48}.
\tag{9}
\]

The usual Golay construction appears in [Dong–Griess–Höhn, Section 5, Example II](https://arxiv.org/html/q-alg/9707008). The accompanying exact script independently verifies a generator and every numerical Golay property used here.

The code \(D\) has dimension 13, contains the all-one vector, and is triply even. Its diagonal words have weights \(2|g|\), and every word in \(a_{24}+d(G)\) has weight 24. In particular,

\[
\min\{|I|:0\ne I\in D\}=16.
\tag{10}
\]

Represent a pair of length-24 words by the interleaved word \((x_1,y_1,\ldots,x_{24},y_{24})\). Orthogonality to \(d(G)\) and \(a_{24}\) gives

\[
C=D^\perp
=\{(x,x+z):x\in\operatorname{Even}_{24},\ z\in G\},
\qquad \dim C=35.
\tag{11}
\]

If \(z\ne0\), each nonzero coordinate of \(z\) contributes one to the weight of its pair, so the total weight in (11) is at least \(|z|\ge8\). If \(z=0\), the word has weight \(2|x|\). Thus \(C\) has minimum weight four, and its weight-four words are precisely the unions of two complete coordinate pairs. As for (7), any eight-coordinate set contains at most six of these words, excluding every supported Hamming subcode.

The all-Ising classification now gives

\[
\boxed{V_C\text{ has exactly its 48 coordinate Ising vectors}.}
\tag{12}
\]

Its original frame is the only unordered frame contained in \(V_C\). There are no single Hamming replacements to begin a sequence, nor any simultaneous combination using other Ising vectors of this code VOA. In this example, equal-dimension Hamming moves cannot expose a reduction elsewhere because the required local Ising vectors are absent everywhere in \(V_C\).

Nevertheless, odd sector multiplicity remains. Choose a Golay octad \(O\). Minimum weight eight implies that shortening \(G\) onto \(O\) gives \(\{0,O\}\). Self-duality and projection-shortening duality then yield

\[
G|_O=\operatorname{Even}_8.
\]

For the doubled support \(I=d(O)\in D\), of weight 16, one consequently has

\[
D|_I=d(\operatorname{Even}_8)+\langle a_8\rangle=d_{16}^+,
\qquad u_I=8,
\qquad m_I=2^{8-u_I}=1.
\tag{13}
\]

This is an actual-VOA setting. The code (9) is triply even, contains the all-one vector, and has length divisible by 16, so [Lam–Yamauchi, Remark 5.13 and Theorem 5.17](https://arxiv.org/html/math/0605176), constructs a holomorphic framed VOA with structure codes \((C,D)\). These framed constructions are strongly rational and retain the indicated frame. Every such realization has the properties (10)–(13).

The conclusion is an obstruction to a specified mechanism: removing octads and then changing frames inside the remaining code VOA cannot universally eliminate odd Ising-sector multiplicities. The example does not assert that the original frame minimizes \(\dim D\), that its grade-\(n\) sector dimension is odd, or that Lin–Pei divisibility fails. A different global frame can use Ising vectors outside the current \(V_C\). A proposed proof through globally minimal frames still needs to control those vectors or provide an independent parity argument.

## Verification and review

The new [exact check](frame_rigidity_check.py), run with `uv run python`, constructs the extended Golay code from an explicit degree-11 cyclic generator and checks all 4096 words. It verifies self-duality and the weight distribution \(1+759z^8+2576z^{12}+759z^{16}+z^{24}\), the 8192-word support code (9), the dual generator rank and orthogonality, the doubled-octad restriction (13), and the six-tetrad bound on all eight-coordinate subsets of (7).

The focused reviewer independently checked the stronger octad-removal argument, including multiplicities when \(u<4\), and the increase in (6). It verified the all-Ising scope of the primary classification and the rigidity argument for \(d_{16}^+\). It also independently derived (9)–(13) and checked the actual realization theorem. These proofs passed review on 2026-09-29; no claim of global frame minimality or universal divisibility is made.
