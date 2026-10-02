# Cartan reduction for an odd lattice group

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) were read. The Markdown style skill is applied. This note combines the [quadratic theorem for a group preserving the lattice Heisenberg algebra](lattice-odd-group-eight.md) with a common-Cartan theorem for finite abelian groups and an elementary character identity. The resulting divisor eight applies to arbitrary finite odd-order groups of lattice VOA automorphisms under the stated full orbifold hypotheses.

## Theorem

Let \(L\) be positive definite, even and unimodular of rank \(24n\), where \(n\ge1\), and let \(G\leq\operatorname{Aut}(V_L)\) be a finite group of odd order. Assume the full orbifold hypotheses used in the [finite-group elliptic theorem](finite-group-elliptic-congruence.md):

* \(U=V_L^G\) is strongly rational.
* The full anomaly \([\omega]\in H^3(G,\mathbb C^\times)\) is zero, and one coherent trivialization is fixed.
* An actual strongly rational holomorphic conformal extension \(W\) of \(U\) exists with

\[
W\big|_U\cong\bigoplus_{[g]\subseteq G}M_{[g,1]}
\tag{1}
\]

in the natural untwisted-double labels determined by that trivialization.

Then

\[
\boxed{8\mid\dim W_n.}
\tag{2}
\]

If also \(3\nmid|G|\), then

\[
\boxed{24\mid\dim W_n.}
\tag{3}
\]

Thus these actual orbifolds satisfy Lin–Pei whenever \(3\nmid|G|\) or \(3\mid n\). The theorem imposes no requirement that the whole group preserve a common Cartan or arise from specified lattice isometries. The decomposition in (1) is the required underlying-module condition; it does not assert uniqueness of the extension algebra.

## Stable Cartan and VOA conjugation

We first prove that every finite abelian subgroup \(A\leq\operatorname{Aut}(V_L)\) can be conjugated by one VOA inner automorphism to preserve the standard lattice Heisenberg algebra. Oddness is unnecessary for this particular assertion.

The exact stable-Cartan result is stated as [Chatterjee, Theorem 3.3, author PDF p. 6](https://www.imsc.res.in/~pralay/discon-final.pdf): a supersolvable group of semisimple automorphisms of a characteristic-zero Lie algebra preserves a Cartan subalgebra. Chatterjee attributes this to Borel–Mostow, Theorem 7.6. Supersolvable means that the group has a finite chain of subgroups normal in the entire group, with cyclic successive quotients. Every finite abelian group has this property, and each finite-order complex linear map is semisimple.

There is also a direct application of Chatterjee's own Theorem 1.1, author PDF p. 2, avoiding any additional interpretation of the cited Lie-algebra theorem. Write

\[
\mathfrak g=(V_L)_1=\mathfrak z\oplus\mathfrak s,
\qquad\mathfrak s=[\mathfrak g,\mathfrak g].
\tag{4}
\]

The Lie algebra is reductive, both summands are characteristic, and \(A\) acts algebraically on the connected adjoint group \(\operatorname{Int}(\mathfrak s)\), through conjugation by its Lie-algebra automorphisms. Its image is finite abelian, and the derivatives have finite order. Theorem 1.1 supplies a common invariant maximal torus \(T\). Then

\[
\mathfrak c=\mathfrak z\oplus\operatorname{Lie}(T)
\tag{5}
\]

is an \(A\)-stable Cartan subalgebra of \(\mathfrak g\). If \(\mathfrak s=0\), take \(\mathfrak c=\mathfrak g\) directly. The theorem gives setwise stability, not pointwise fixed vectors or containment of \(A\) in a torus.

All Cartan subalgebras of a complex reductive Lie algebra are conjugate by an inner automorphism. Every such inner automorphism of \((V_L)_1\) lifts to a VOA inner automorphism: the generators \(e^{\operatorname{ad}v}\) lift to \(e^{v_0}\). This is explicit in [Dong–Nagatomo, §2.3 and the proof of Theorem 2.1](https://arxiv.org/pdf/math/9808088), PDF pp. 6 and 8–9, and in [Höhn–Möller, §2.2](https://arxiv.org/html/2010.00849v3#S2.SS2). Choose such a lift \(k\) sending \(\mathfrak c\) to

\[
\mathcal H=\{h(-1)\mathbf1:h\in L\otimes\mathbb C\}.
\tag{6}
\]

Then the entire conjugate group \(kAk^{-1}\) stabilizes \(\mathcal H\), hence the Heisenberg algebra it generates. By Dong–Nagatomo, Lemma 2.3 and Remark 2.4, PDF pp. 7–8, each conjugated automorphism restricts to a lattice isometry \(\nu_a\in O(L)\) and satisfies

\[
a(e^\lambda)=\eta_a(\lambda)e^{\nu_a\lambda}.
\tag{7}
\]

Their Lemma 2.5 identifies the automorphisms acting trivially on \(\mathcal H\) as torus automorphisms. Consequently the simultaneous Cartan conjugation gives exactly the scope of the [odd-group quadratic theorem](lattice-odd-group-eight.md#theorem). It does not require simultaneous rational shifts or root-of-unity values of every \(\eta_a(\lambda)\). That theorem treats the finite-order phases on fixed momentum blocks and normalizes each individual twisted spectrum separately.

The conjugation transports the actual VOA, its twisted sectors, and their conformal gradings. It also transports the chosen anomaly trivialization and sector selection. Thus it preserves the orbifold character and its critical coefficient.

## Coherent abelian subgroup extension

For the character reduction below, actual subgroup orbifolds must exist for the restrictions of the one chosen \(G\)-trivialization. We now establish this for every abelian subgroup \(A\leq G\).

The fixed-point VOA \(U_A=V_L^A\) is strongly rational by the solvable-group orbifold theorem; its scope is recalled in [Gannon–Riesen, §2.2](https://arxiv.org/html/2410.00809v1#S2.SS2). Restrict the chosen trivialization of \(\omega\) to \(A\), together with its compatible centralizer actions. The natural equivalence in their Theorem 3.1 gives

\[
\operatorname{Mod}(U_A)\simeq\mathcal Z(\operatorname{Vec}_A),
\qquad D=A\times\widehat A
\tag{8}
\]

as a braided pointed category, where \(\widehat A=\operatorname{Hom}(A,\mathbb C^\times)\). Its simple modules are denoted \(M^A_{a,\chi}\). These labels come from restriction of the chosen group data, not from an independently chosen phase convention.

We must check the actual conformal-weight quadratic form in (8). Let \(\theta\) be the transported VOA ribbon twist and let

\[
\theta_0(a,\chi)=\chi(a)
\tag{9}
\]

be the standard double twist. Dividing the two balancing identities shows that \(t=\theta\theta_0^{-1}\) is a character of the fusion group \(D\). The dual object is the inverse in \(D\). Ribbon duality and multiplicativity, respectively, give

\[
t(x^{-1})=t(x),\qquad
t(x^{-1})=t(x)^{-1}.
\tag{10}
\]

Thus \(t(x)^2=1\) for every \(x\). Since \(|D|=|A|^2\) is odd, this character is trivial. Hence \(\theta=\theta_0\) in these coherently inherited labels. In particular,

\[
B_A=A\times\{1\}\subset D
\tag{11}
\]

is isotropic for the actual conformal-weight form and is equal to its orthogonal complement. The latter also follows directly from the standard bicharacter: pairing \((a,\chi)\) with every \((b,1)\) gives \(\chi(b)\), forcing \(\chi=1\).

Every nonvacuum irreducible \(U_A\)-module has positive conformal weight. Indeed, all irreducible modules occur in the irreducible \(a\)-twisted \(V_L\)-modules. For \(a\ne1\), the [general lattice positivity argument](lattice-mixed-order.md#positivity-for-lattice-input) applies to every finite-order automorphism: its conjugate normal form has positive oscillator vacuum energy if the lattice isometry is nontrivial, and otherwise a nontrivial rational shift gives a shifted momentum coset excluding zero. Either case has positive lowest weight. In the untwisted module, only the vacuum contributes weight zero, and that vector belongs to the trivial \(A\)-character. Every other constituent therefore has positive lowest weight as well. This uses the arbitrary-automorphism normal form and the shifted twisted-module construction; a theorem restricted to unshifted lattice lifts is not substituted for them.

The assumptions of [van Ekeren–Möller–Scheithauer, Theorem 4.2](https://arxiv.org/html/1507.08142v3#S4) are now satisfied: \(U_A\) is strongly rational, its fusion is group-like, all nonvacuum modules are positive, and \(B_A=B_A^\perp\) is isotropic. That theorem constructs an actual strongly rational holomorphic conformal extension

\[
W_A\big|_{U_A}=\bigoplus_{a\in A}M^A_{a,1}.
\tag{12}
\]

This is an existence argument for precisely the required underlying modules. No uniqueness of the extension algebra is needed. In particular, the subgroup sums used below are actual characters.

Apply the preceding Cartan conjugation to \(A\), transporting the extension (12), and then apply the odd-group quadratic theorem. It gives

\[
8\mid d_A,\qquad d_A=\dim(W_A)_n
\quad\text{for every abelian }A\leq G.
\tag{13}
\]

For the trivial subgroup this includes the original lattice VOA.

## Character reduction

Let \(F(g,h)\) be the coherent trace functions of the [finite-group elliptic note](finite-group-elliptic-congruence.md#integral-trace-and-exact-covariance), for commuting \(g,h\in G\). Their exact projection formula gives

\[
|G|Z_W=\sum_{gh=hg}F(g,h).
\tag{14}
\]

On an abelian subgroup \(A\), the same genuine actions restrict to its twisted sectors, so ordinary character projection and (12) give

\[
|A|Z_{W_A}=\sum_{g,h\in A}F(g,h).
\tag{15}
\]

This equality is the point of using one restricted trivialization. Choosing unrelated discrete torsion on different subgroups is not permitted in (15).

Let \(\mathcal F\) be the finite family of all actual subgroups \(A\leq G\) which are abelian and generated by at most two elements, including the trivial subgroup. Work with subgroups themselves, rather than one representative per conjugacy class. Define integers \(b_A\) by descending induction on inclusion:

\[
b_A=1-\sum_{\substack{B\in\mathcal F\\A<B}}b_B.
\tag{16}
\]

Consequently \(\sum_{A\supseteq C}b_A=1\) for every \(C\in\mathcal F\). Each commuting pair generates such a subgroup \(C=\langle g,h\rangle\). Exchange the finite sums in (15) to obtain

\[
\begin{aligned}
\sum_{A\in\mathcal F}b_A|A|Z_{W_A}
&=\sum_{gh=hg}
\left(\sum_{\substack{A\in\mathcal F\\A\supseteq\langle g,h\rangle}}b_A\right)F(g,h)\\
&=\sum_{gh=hg}F(g,h)
=|G|Z_W.
\end{aligned}
\tag{17}
\]

Thus

\[
Z_W=\sum_{A\in\mathcal F}\frac{b_A|A|}{|G|}Z_{W_A},
\qquad\frac{b_A|A|}{|G|}\in\mathbb Z_{(2)}.
\tag{18}
\]

The last assertion uses only that \(|G|\) is odd. This is a direct inclusion–exclusion proof of the odd-order case of [prime-local subgroup reduction](finite-group-character-induction.md#prime-local-subgroup-reduction). It requires no conjugacy-class weights, positivity of the coefficients, or comparison of separately normalized trace systems.

Taking the common critical coefficient in (18) and using (13) gives

\[
\dim W_n\in8\mathbb Z_{(2)}\cap\mathbb Z=8\mathbb Z,
\]

which proves (2). If \(3\nmid|G|\), the finite-group elliptic theorem gives \(|G|\dim W_n\equiv\dim(V_L)_n\pmod3\). The lattice coefficient is divisible by 24, and \(|G|\) is invertible modulo three. Hence \(3\mid\dim W_n\), proving (3).

## Scope and dependency

The common-Cartan theorem is applied only to abelian subgroups. No assertion that every odd group is supersolvable, or that the whole \(G\) preserves a common Cartan, enters the proof. Different subgroups may require different Cartan conjugations; each preserves the scalar orbifold character used in (18).

The arithmetic input is the full [odd-group quadratic theorem](lattice-odd-group-eight.md), including its treatment of arbitrary torus phases on moving momentum blocks, individual torus conjugation of twisted spectra, and inverse-conjugacy-class pairing. The present note removes its common-Heisenberg restriction by subgroup reduction. It retains the full-group anomaly, fixed-point rationality, actual-extension, and coherent-label hypotheses in (1). It proves actual existence for the abelian subgroup extensions used in the proof.

The primary stable-Cartan source directly inspected here is Chatterjee's paper, Theorems 1.1 and 3.3. The latter states its precise attribution to Borel–Mostow, Theorem 7.6; this note does not claim direct inspection of the 1955 article. The direct Theorem 1.1 application above supplies the needed result independently of access to that older text.

When both \(3\mid|G|\) and \(3\nmid n\), the remaining three-primary divisibility is not resolved by (2). No general strongly rational holomorphic VOA is assumed to admit a lattice orbifold presentation.

## Review

The complete saved note passed author readback, independent whole-file review, and supervisor whole-file review. These checks included the primary stable-Cartan theorem, the VOA inner-conjugation lift, coherent subgroup labels, odd ribbon uniqueness, positivity and the actual subgroup-extension theorem, inclusion–exclusion, and the final divisibility conclusions. Review corrected the Dong–Nagatomo PDF page locators; no mathematical correction was required. The saved review update was read back, and the note is frozen pending final root audit. The dependency on the odd-group quadratic theorem retains that note's own review status.
