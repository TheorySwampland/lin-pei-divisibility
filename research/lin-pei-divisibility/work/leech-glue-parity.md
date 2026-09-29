# Leech glue parity

## Result and scope

The [current-orbit theorem](gaussian-current-orbit.md) now proves that the parity in (1) vanishes for every actual complement and glue in this note. The elementary coset calculation below remains an independent description of that cancellation.

Specialize the [Gaussian glue model](gaussian-glue-model.md) to rank \(72\), \(t=s=24\), and \(J=\Lambda\), the Leech lattice. Thus \(M\) is the actual rank-\(48\) Gaussian complement, \(\pi=1-\iota\), and

\[
f:\Lambda/2\Lambda\longrightarrow M/\pi M
\]

is the actual quadratic isometry defining the unimodular graph gluing. Let \(\mathcal T\) be the \(98\,280\) singular classes containing a Leech vector of norm four. Write \(a_r(M)=|M_{2r}|\) and

\[
\beta_b(r)=\frac14\#\{u\in b+\pi M:u^2=2r\}.
\]

The exact remaining parity becomes

\[
\boxed{
48\mid P_L(0)
\quad\Longleftrightarrow\quad
\frac{a_3(M)}8+\sum_{a\in\mathcal T}\beta_{f(a)}(4)
\equiv0\pmod2.
}
\tag{1}
\]

In particular, only the matching of the norm-eight Gaussian cosets with the norm-four Leech classes remains in the mixed contribution. The anisotropic matching drops out of this parity. Equation (1) is a reduction, not a proof that its right-hand side always vanishes. No rootlessness assumption on \(M\) is needed.

## Short coset count

For \(a\in\Lambda/2\Lambda\), put

\[
j_a(r)=\#\{x\in a+2\Lambda:x^2=2r\},
\qquad \alpha_a(r)=j_a(r)/2\quad(r>0).
\]

Let \(\mathcal A\) be the set of all anisotropic classes, and let \(\mathcal F\) be the nonzero singular classes outside \(\mathcal T\). The complete count needed here is

| Class | Number of classes | \(j_a(1)\) | \(j_a(2)\) | \(j_a(3)\) | \(j_a(4)\) | \(j_a(5)\) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| \(0\) | \(1\) | \(0\) | \(0\) | \(0\) | \(0\) | \(0\) |
| \(\mathcal T\) | \(98\,280\) | \(0\) | \(2\) | \(0\) | \(0\) | \(0\) |
| \(\mathcal A\) | \(8\,386\,560\) | \(0\) | \(0\) | \(2\) | \(0\) | \(552\) |
| \(\mathcal F\) | \(8\,292\,375\) | \(0\) | \(0\) | \(0\) | \(48\) | \(0\) |

Here is a derivation that does not require a classification of Conway-group orbits. The Leech theta series is \(E_4^3-720\Delta\), so its norm-four, norm-six, and norm-eight shell sizes are respectively

\[
196\,560,\qquad16\,773\,120,\qquad398\,034\,000.
\tag{2}
\]

If \(x,y\) occupy the same coset and \(x\ne\pm y\), then both \((x+y)/2\) and \((x-y)/2\) are nonzero Leech vectors. Hence

\[
x^2+y^2\ge16.
\tag{3}
\]

It follows that norm-four and norm-six vectors each occur as just one opposite pair in their occupied cosets. The quadratic space \(\Lambda/2\Lambda\) is of plus type and has \(2^{23}-2^{11}=8\,386\,560\) anisotropic vectors. Equation (2) therefore fills every anisotropic coset with exactly one norm-six pair. Norm-four vectors occupy the stated number of singular cosets.

A norm-eight vector cannot occupy the zero coset, whose positive minimum is sixteen, or a coset in \(\mathcal T\), by (3). For two norm-eight vectors in one coset, (3) is sharp and its two constituent inequalities force \((x,y)=0\) unless \(x=\pm y\). Thus each remaining singular coset contains at most \(24\) opposite pairs. There are exactly \(8\,292\,375\) such cosets, and

\[
398\,034\,000=48\cdot8\,292\,375.
\]

The bound is saturated in every coset, proving its entry in the table.

## Norm-ten count

For completeness, fix \(x\in\Lambda\) with \(x^2=6\). If \(y\in x+2\Lambda\) has \(y^2=10\), the two nonzero vectors \((y\pm x)/2\) have squared norms summing to eight, so both have norm four. Consequently \((x,y)=0\), and

\[
y\longleftrightarrow z=(y-x)/2
\]

is a bijection between the norm-ten vectors in this coset and norm-four vectors \(z\) satisfying \((x,z)=-3\).

The norm-four Leech shell is a spherical six-design. Antipodality handles the odd harmonic degrees. For the even degrees \(2,4,6\), the harmonic theta series have weights \(14,16,18\), and have no constant or \(q^1\) term. The first cusp space is zero, while the latter two cusp spaces are spanned by \(\Delta E_4\) and \(\Delta E_6\), each with nonzero \(q^1\) coefficient. Thus all three harmonic theta series vanish.

Every inner product \((x,z)\) in this shell is an integer in \([-3,3]\), since \((x\pm z)^2\ge4\). Let \(n_i\) count shell vectors with \((x,z)=i\), so \(n_i=n_{-i}\). The spherical moments give

\[
\begin{aligned}
2(n_1+4n_2+9n_3)&=196\,560,\\
2(n_1+16n_2+81n_3)&=544\,320,\\
2(n_1+64n_2+729n_3)&=2\,332\,800.
\end{aligned}
\]

Solving gives \((n_1,n_2,n_3)=(48\,600,11\,178,552)\). Thus every anisotropic coset has exactly \(552\) norm-ten vectors. These intersection numbers also agree with [Sun–Wang, Appendix B, the type-three intersection with \(O_2\)](https://arxiv.org/html/2111.10999v2#A2). The other cosets cannot contain norm-ten vectors by their quadratic value.

## Parity reduction

The table gives, modulo two,

\[
\alpha_a(1)=\alpha_a(4)=\alpha_a(5)=0,
\qquad
\alpha_a(2)=\mathbf1_{\mathcal T}(a),
\qquad
\alpha_a(3)=\mathbf1_{\mathcal A}(a).
\]

Consequently the mixed sum in the Gaussian glue model satisfies

\[
S_3(f)
\equiv
\sum_{a\in\mathcal T}\beta_{f(a)}(4)
+\sum_{a\in\mathcal A}\beta_{f(a)}(3)
\pmod2.
\]

All norm-six vectors of \(M\) occupy anisotropic classes. Since \(f\) bijects the anisotropic sets, the second sum is exactly \(a_3(M)/4\). The graph-glue model already proves \(8\mid a_3(M)\), using universal \(24\mid P_L(0)\), the rank-72 shell filter, and the free Gaussian unit action on the norm-two shell. This sum is therefore even. Substitution into the model's criterion \(a_3(M)/8+S_3(f)\equiv0\pmod2\) proves (1).

The norm-four Leech support \(\mathcal T\) is not the set of all nonzero singular classes. Replacing it by that larger set would erase precisely the matching information still left in (1).

The whole proof passed independent review, including separate checks of the short-coset table and harmonic-theta argument. Exact rational evaluation of the three displayed moment equations independently gives the stated solution.
