# Two-primary wreath detection

Status: proved; the complete author readback and the sole independent complete root review both passed without correction. The note is frozen. This is an ordinary group-cohomology theorem for the unitary monomial envelope and its actual determinant Spin preimage. It does not construct an anomaly class or assume an anomaly comparison.

## Result

Let \(m=2^a\ge2\), let

\[
\Gamma_N=C_m\wr S_N=C_m^N\rtimes S_N\le U(N),
\qquad
\widetilde\Gamma_N
=\{(\gamma,u)\in\Gamma_N\times U(1):u^2=\det\gamma\},
\tag{1}
\]

and use componentwise multiplication in the second group. This is the preimage of \(\Gamma_N\) in \(\operatorname{Spin}(2N)\) under realification \(U(N)\to SO(2N)\). It is the determinant pullback, not a Schur double cover of the permutation group.

For every \(N\), the two-primary parts of \(H^3(B\Gamma_N;\mathbb Z)\) and \(H^4(B\Gamma_N;\mathbb Z)\) are detected by abelian subgroups. For \(N\ge7\),

\[
\boxed{
H^4(B\widetilde\Gamma_N;\mathbb Z)_{(2)}
\longrightarrow
\prod_{A\le\widetilde\Gamma_N\;\mathrm{abelian}}
H^4(BA;\mathbb Z)_{(2)}
\quad\text{is injective}.}
\tag{2}
\]

In (2), it suffices to use abelian subgroups of the standard first-seven-coordinate subgroup \(\widetilde\Gamma_7\). All these abelian subgroups lie in maximal tori of \(\operatorname{Spin}(2N)\). Thus equality on these toral subgroups detects equality of ordinary two-primary degree-four classes on the ambient group.

The fixed application has \(N=24n\ge24\), so it is within this range. The theorem is bounded to (1). An arbitrary real representation of a finite two-group need not admit an invariant complex polarization, so no assertion for arbitrary finite Spin subgroups follows from this note. Neither inverse-inertia data nor marked cyclic rotation is substituted for degree-four class detection.

## Character condition and product

Write \(R=\mathbb Z_{(2)}\) and \(h^j(H)=H^j(BH;R)\). For a finite group, \(h^1(H)=0\), while every positive-degree \(h^j(H)\) is a finite two-group. In particular, \(h^2(H)\) is the group of characters of \(H\) with two-power image.

Say that \(H\) has an exact-order character system if there are elements \(h_i\in H\) of orders \(m_i\ge2\), with each \(m_i\) a power of two, and generators \(x_i\) of a decomposition

\[
h^2(H)=\bigoplus_i C_{m_i}x_i,
\qquad
x_i|_{\langle h_j\rangle}=\delta_{ij}u_j,
\tag{3}
\]

where \(u_j\) is a chosen generator of \(h^2(C_{m_j})\). Thus restriction to these cyclic subgroups is an isomorphism from \(h^2(H)\) to the direct sum of their degree-two cohomology groups. Requiring the actual order of \(h_i\) to equal \(m_i\) is part of the condition.

We use the following product lemma: if finite groups \(X,Y\) have (3), and their \(h^3\) and \(h^4\) are detected by abelian subgroups, then the same is true for \(X\times Y\), which also has (3).

Here is the full low-degree argument. The natural cohomological Künneth sequences over the PID \(R\) are

\[
0\longrightarrow h^3(X)\oplus h^3(Y)
\longrightarrow h^3(X\times Y)
\longrightarrow
\operatorname{Tor}_R(h^2(X),h^2(Y))
\longrightarrow0
\tag{4}
\]

and

\[
\begin{aligned}
0\longrightarrow{}&h^4(X)\oplus h^4(Y)
\oplus\bigl(h^2(X)\otimes_R h^2(Y)\bigr)\\
\longrightarrow{}&h^4(X\times Y)\\
\longrightarrow{}&
\operatorname{Tor}_R(h^2(X),h^3(Y))
\oplus\operatorname{Tor}_R(h^3(X),h^2(Y))
\longrightarrow0.
\end{aligned}
\tag{5}
\]

Only the natural exact sequences are used; no natural splitting is claimed.

Let a degree-three class restrict to zero on every abelian subgroup of \(X\times Y\). Restricting to all pairs of the chosen cyclic subgroups in (3) detects its image in the Tor quotient of (4): the two degree-two restriction maps are isomorphisms, and Tor commutes with finite direct sums. Its Tor image is therefore zero. The class now lies in the left-hand submodule of (4), where restrictions to abelian subgroups of \(X\times1\) and \(1\times Y\) detect the two summands.

For degree four, first restrict to \(\langle h_i\rangle\times B\), with \(B\le Y\) abelian. On the quotient of (5), the second Tor summand maps to zero because \(h^3(C_{m_i})=0\). These restrictions jointly detect the first Tor summand. Indeed, (3) decomposes its first argument into the chosen cyclic factors, and

\[
\operatorname{Tor}_R(R/(m_i),M)\cong M[m_i]
\tag{6}
\]

is natural in \(M\) and preserves injections. Apply (6) to the injective restriction map from \(h^3(Y)\) into the product of the \(h^3(B)\). There are finitely many subgroups, so this is a finite product. Restrictions to \(A\times\langle h_j\rangle\), with \(A\le X\) abelian, detect the second Tor summand in the same way and annihilate the first one.

If all abelian restrictions of the original class vanish, both Tor components are therefore zero. In the left-hand submodule of (5), factor restrictions detect the \(h^4(X)\) and \(h^4(Y)\) components. The remaining tensor component is detected by pairs of chosen cyclic subgroups, again using the two isomorphisms in (3). This proves the product lemma. The union of the two character systems, embedded in the separate factors, gives the required system for \(X\times Y\). This argument retains the Tor terms, including those arising from degree-three cohomology.

## Wreath step

Suppose \(H\) is a finite two-group with (3) and abelian detection in degrees three and four. Put \(W=H\wr C_2\), and write \(\tau\) for the factor interchange.

[Leary, Corollary 6.1, printed p. 24](https://arxiv.org/pdf/0711.5017#page=24), applied to \(X=BH\), describes the actual integral kernel of restriction to \(H\times H\) and \(\Delta H\times\langle\tau\rangle\). In degree three the kernel is zero. In degree four it is

\[
\ker\!\left[
h^4(W)\longrightarrow h^4(H\times H)
\oplus h^4(\Delta H\times C_2)
\right]
=\bigoplus_i C_2\,k_i,
\qquad
k_i=m_i(x_i\wr1).
\tag{7}
\]

There is one summand for each cyclic summand in (3). This is a kernel statement about cohomology itself, so (7) has no unresolved additive-extension qualification.

The operation in (7) is the natural cohomology power defined in [Leary, §3, printed p. 10](https://arxiv.org/pdf/0711.5017#page=10). On the base \(H\times H\), \(x\wr1\) restricts to \(\operatorname{pr}_1^*x\,\operatorname{pr}_2^*x\), and \(0\wr1=0\). We do not need an identification with a Chern class.

By the product lemma, both target groups in (7) have abelian detection in degrees three and four. Thus any class of \(W\) invisible on its abelian subgroups is zero in degree three and belongs to the displayed kernel in degree four. To detect that kernel, define

\[
r_i=(h_i,1)\tau,
\qquad
E_i=\langle r_i\rangle\cong C_{2m_i},
\qquad
r_i^2=(h_i,h_i).
\tag{8}
\]

The square subgroup of \(E_i\) is \(\Delta\langle h_i\rangle\cong C_{m_i}\). Choose \(u_i\in h^2(E_i)\) restricting to the chosen generator \(v_i\) on this square subgroup. Naturality and the base restriction of the power operation give

\[
\begin{aligned}
\operatorname{res}_{\Delta\langle h_i\rangle}(x_i\wr1)&=v_i^2,\\
\operatorname{res}_{E_i}(x_i\wr1)&=c_i u_i^2,
\qquad c_i\equiv1\pmod{m_i},\\
\operatorname{res}_{E_i}(k_i)&=m_i u_i^2\ne0.
\end{aligned}
\tag{9}
\]

The last equality uses that \(m_i\) is even. For \(j\ne i\), (3) gives \(x_j|_{\langle h_i\rangle}=0\). Naturality through \(\langle h_i\rangle\wr C_2\) then gives \(\operatorname{res}_{E_i}(x_j\wr1)=0\), hence \(\operatorname{res}_{E_i}(k_j)=0\). The cyclic subgroups (8) therefore detect the independent summands of (7).

Finally,

\[
(H\wr C_2)_{\mathrm{ab}}\cong H_{\mathrm{ab}}\times C_2.
\tag{10}
\]

The two copies of \(H\) become equal in the abelianization, and the interchange supplies the independent final factor. The old characters extend by multiplying their values on the two copies of \(H\), while the new character is the interchange sign. Exact-order representatives are \((h_i,1)\) and \(\tau\), respectively. Thus (3) is preserved. The wreath step is proved.

## Ordinary monomial group

Start with \(P_0=C_m\), which has an exact-order character system and is itself abelian. Recursively put

\[
P_{r+1}=P_r\wr C_2.
\tag{11}
\]

The preceding step proves abelian detection in degrees three and four for every \(P_r\), while preserving (3). If \(N=\sum_r\epsilon_r2^r\) is the binary expansion, a Sylow two-subgroup of \(\Gamma_N\) is

\[
P_N^{\mathrm{Syl}}\cong\prod_{r:\epsilon_r=1}P_r.
\tag{12}
\]

This is the usual binary-block Sylow subgroup of \(S_N\), together with all \(C_m\)-labels. The product lemma proves detection on (12). Restriction from \(\Gamma_N\) to this Sylow subgroup is injective with \(R\)-coefficients, because restriction followed by transfer is multiplication by its odd index. Consequently \(h^3(\Gamma_N)\) and \(h^4(\Gamma_N)\) are detected by abelian subgroups, as asserted.

The proof gives finite detecting families: at each wreath step use products of previous abelian detectors, diagonal detectors times the interchange, and the cyclic groups (8); take their products across the binary blocks. It does not discard mixed terms of a Lyndon–Hochschild–Serre spectral sequence.

## Stability of the determinant cover

Let \(E_b=\widetilde\Gamma_b\), allowing \(b=0\), where \(E_0=C_2\). Standard inclusion adds an identity coordinate and retains \(u\). We prove

\[
H_j(E_{b-1};\mathbb Z)\longrightarrow H_j(E_b;\mathbb Z)
\quad\text{is an isomorphism when }b>2j.
\tag{13}
\]

For the ordinary wreath group this is [Gan, Corollary 6](https://arxiv.org/html/1608.04496#S3). Here is the explicit adaptation of its proof to the determinant cover.

Use the augmented complex of injective words on \(b\) coordinates colored by \(C_m\), putting a word of length \(r\) in degree \(r\), and taking the alternating sum of deletions as differential. Its degree-zero term is \(\mathbb Z\). [Gan, Theorem 3](https://arxiv.org/html/1608.04496#S2) gives zero homology below degree \(b\). The cover acts through its projection to \(\Gamma_b\), with the standard monomial action on the colored coordinates.

This action is transitive on words of each length. The stabilizer of the word consisting of the last \(r\) coordinates, each with identity color, is exactly \(E_{b-r}\). It includes the central kernel, which acts trivially on the entire complex. The permutation taking a deleted standard word to the next standard word is supported on those last coordinates. Choose either of its lifts \((\sigma,u)\in E_b\). It centralizes \(E_{b-r}\): the monomial matrices have disjoint supports, and the second components commute in \(U(1)\). Thus the face-conjugation identity used in Gan's Lemma 7 remains an actual group identity for these stabilizers. The central kernel causes no change to Shapiro's lemma.

Apply a free \(\mathbb ZE_b\)-resolution to the word complex. One filtration shows that the total complex has zero homology in degrees below \(b\). The other gives

\[
E^1_{r,s}=H_s(E_{b-r};\mathbb Z),
\qquad
d^1_{r,s}=
\begin{cases}
\text{the standard inclusion map},&r\text{ odd},\\
0,&r\text{ even}.
\end{cases}
\tag{14}
\]

For completeness, induct on \(j\) in (13). The case \(j=0\) holds for every group. Fix \(j\ge1\) and \(b>2j\). The induction hypothesis applied to (14) gives

\[
E^2_{r,s}=0\quad\text{if }s<j\text{ and }r+2s\le2j+1.
\tag{15}
\]

For odd \(r\), the outgoing inclusion is an isomorphism because \(b-r+1>2s\). For even \(r\), the incoming inclusion is an isomorphism because \(b-r>2s\); parity strengthens the required inequality in this case. The terms \(E^2_{0,j}\) and \(E^2_{1,j}\) are the cokernel and kernel of the map in (13). Any higher differential entering them starts, respectively, at \((k,j-k+1)\) or \((k+1,j-k+1)\), with \(k\ge2\), and these terms vanish by (15). No higher differential leaves columns zero or one. Both terms survive to the abutment, where they vanish because \(j+1\le b-1\). This proves (13), including the case of the nontrivial \(E_0\).

For a finite group \(F\), the integral universal coefficient theorem gives the natural identification

\[
H^4(BF;\mathbb Z)\cong
\operatorname{Hom}(H_3(BF;\mathbb Z),\mathbb Q/\mathbb Z).
\tag{16}
\]

Indeed, positive-degree integral homology is finite, so the Hom term into \(\mathbb Z\) vanishes and the Ext term has this form. Applying (13) with \(j=3\), restriction from \(E_N\) to \(E_7\) is an isomorphism in degree-four integral cohomology for every \(N\ge7\). Restriction to \(E_6\) is also an isomorphism, but odd rank seven is useful for the next step.

## Odd-rank splitting

Put \(\Gamma=\Gamma_7\) and \(K=\ker(\det:\Gamma\to C_m)\). The determinant takes values in \(C_m\) because \(m\) is even. A scalar \(zI\), with \(z\in C_m\), has determinant \(z^7\). Since seven is invertible modulo \(m\), this scalar subgroup maps isomorphically to the determinant image, intersects \(K\) trivially, and is central. Hence

\[
\Gamma_7\cong K\times C_m,
\qquad
E_7\cong K\times C_{2m}.
\tag{17}
\]

The second isomorphism is explicit:

\[
(k,t)\longmapsto(t^2k,t^7),\qquad t\in C_{2m}.
\tag{18}
\]

It is a homomorphism into (1), since \(\det(t^2k)=t^{14}\). If its image is the identity, then \(t^7=1\), and \(t=1\) because \(\gcd(7,2m)=1\); also \(k=1\). The two groups have equal finite order, so it is an isomorphism.

Let \(r:\Gamma_7\to K\) be the retraction in (17). If a class of \(h^3(K)\) or \(h^4(K)\) vanishes on every abelian subgroup of \(K\), its inflation under \(r\) vanishes on every abelian subgroup \(B\le\Gamma_7\), because \(r(B)\) is abelian. Ordinary wreath detection therefore makes this inflated class zero. Restricting back to \(K\) shows that the original class is zero. Thus \(K\) inherits both required detection properties.

It remains to check (3) for \(K\), rather than assuming that this condition passes to direct factors. The color product and permutation sign give

\[
(\Gamma_7)_{\mathrm{ab}}\cong C_m\times C_2.
\tag{19}
\]

All coordinate colors become equal in the abelianization, and these two independent characters show that there is no further relation. The scalar subgroup has image \((z^7,1)\), hence accounts for the entire \(C_m\) factor. Since it is a central direct factor in (17), it follows that \(K_{\mathrm{ab}}\cong C_2\). A representative of its nontrivial element is

\[
s=(12)\operatorname{diag}(1,1,-1,1,1,1,1).
\tag{20}
\]

Its two factors commute, so \(s\) has order two. Its determinant is one and its permutation sign is nontrivial. Therefore \(s\in K\), and restriction \(h^2(K)\to h^2(\langle s\rangle)\) is an isomorphism. This proves (3) for \(K\).

The product lemma now applies to \(K\times C_{2m}\). To display the last possible obstruction explicitly, with \(q=2m\) its degree-four sequence is

\[
0\longrightarrow
h^4(K)\oplus\bigl(h^2(K)\otimes_R R/(q)\bigr)\oplus R/(q)
\longrightarrow h^4(K\times C_q)
\longrightarrow\operatorname{Tor}_R(h^3(K),R/(q))
\longrightarrow0.
\tag{21}
\]

Restrictions to \(A\times C_q\), with \(A\le K\) abelian, detect the final Tor term by (6) and detection in \(h^3(K)\). After this term vanishes, factor restrictions detect the outer tensor summands, and \(\langle s\rangle\times C_q\) detects the mixed summand. Thus \(h^4(E_7)\) is detected by abelian subgroups. The degree-four restriction isomorphism from (13)–(16) proves (2) for every \(N\ge7\).

One may obtain a finite family at rank seven by projecting the ordinary detecting family through \(r\), adjoining \(\langle s\rangle\), taking products with \(C_{2m}\), and using (18). This explains why seven coordinates suffice without computing the full cohomology group.

## Torality and scope

Let \(A\le\widetilde\Gamma_N\) be abelian. Its projected matrices in \(U(N)\) commute and are unitary, so they can be simultaneously diagonalized. A unitary change of basis has a lift to the preimage of \(U(N)\) in \(\operatorname{Spin}(2N)\). After conjugating by such a lift, \(A\) lies in

\[
\left\{(z_1,\ldots,z_N,u)\in U(1)^{N+1}:
u^2=z_1\cdots z_N\right\}.
\tag{22}
\]

This group is a connected \(N\)-torus: the coordinates \(z_1,\ldots,z_{N-1},u\) determine \(z_N=u^2/(z_1\cdots z_{N-1})\). It is the Spin preimage of the standard rotation torus, hence a maximal torus of \(\operatorname{Spin}(2N)\). This also retains the central kernel of (1); no faithful-action assumption is needed for the subgroup statement.

Accordingly, the abelian detection theorem proved here uses subgroups on which an actual toral comparison may be applied. It does not assert that arbitrary abelian Spin subgroups are toral, and it makes no anomaly equality claim before the compared ordinary classes and their toral restrictions have been supplied. Enlarging a unitary monomial envelope to include \(-1\) permits \(m\ge2\); the separate case \(m=1\) is not needed or claimed here.

## Review

The proof uses Leary's exact integral detection kernel and Gan's injective-word complex, with the determinant-cover stabilizer and face identities proved above. The author read the complete saved note and all twenty-two displays, and checked the two source inputs, the exact-order character condition, cyclic power restriction, degree-three induction, natural Künneth Tor detection, determinant-cover stability, odd-rank splitting, and torality. This readback passed. The sole independent complete root review also passed without correction, covering the entire saved proof and all twenty-two displays, with direct checks of Leary's kernel and power construction and Gan's spectral-sequence argument. The note is frozen. No canonical index or result file was changed.
