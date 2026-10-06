# An external complex structure proves untwisted parity

This is a proof candidate for the all-parameter extension of the [character gate](root-extraspecial-sixteen-character-gate-2026-10-06.md). The Markdown style skill is applied. It uses no coherent twisted-sector normalization. The new actual extension and frame theorem remains subject to its own final saved reviews.

Let \(n>0\) be even. Write the real fermion space as \(R\otimes M\), where \(R\) is the real sixteen-dimensional irreducible of \(G=2_+^{1+8}\), and \(\dim M=3n\). Because \(3n\) is even, choose an orthogonal complex structure \(J\) on \(M\). Put \(T=I_R\otimes J\). This is a genuine orthogonal transformation commuting with \(G\), with

\[
T^2=-I_{R\otimes M}=\rho(t).
\tag{1}
\]

Its natural action on the Neveu–Schwarz exterior Fock space therefore has square equal to fermion parity. On the \(G\)-invariant part its square is one. Thus, at every finite grade,

\[
\dim \operatorname{Fer}(R\otimes M)^G_n
\equiv\operatorname{Tr}\bigl(T\mid\operatorname{Fer}(R\otimes M)^G_n\bigr)
\pmod2.
\tag{2}
\]

The relevant grade is entirely in this Fock space: the seed's added spinor summand begins at weight \(3n>n\). No lift of \(T\) over that additional summand, or extension of \(T\) to a magnetic orbifold, is needed.

## Exact invariant trace

For \(g=1,t\), the eigenvalues of \(\rho(g)T\) are \(i,-i\), each \(24n\) times. The same is true for the 270 lifts of nonzero singular classes, because their eigenvalues on \(R\) are equally \(1,-1\). For the 240 anisotropic lifts, the eigenvalues on \(R\) are equally \(i,-i\); multiplication with the two eigenvalues of \(J\) instead gives \(1,-1\), each \(24n\) times. Thus, with the products defined in the character gate,

\[
\operatorname{Tr}\bigl(T\mid\operatorname{Fer}(R\otimes M)^G_n\bigr)
=\frac1{512}[q^n]\left(272H_+(q)+240H_-(q)\right).
\tag{3}
\]

Every exponent entering \(H_\pm\) is odd, so \(H_-(q)=H_+(-q)\). Since \(n\) is even, their coefficients at degree \(n\) agree. Therefore (3) equals

\[
D_n=[q^n]\prod_{j\ge0}(1+q^{2j+1})^{24n}.
\tag{4}
\]

In fact \(24\mid D_n\). To see this without a modular theorem, set \(f(q)=\prod_{j\ge0}(1+q^{2j+1})\in1+q\mathbb Z[[q]]\). Its logarithmic derivative \(qf'/f\) has integral coefficients, and

\[
nD_n=[q^n]q(f^{24n})'
=24n[q^n](qf'/f)f^{24n}.
\tag{5}
\]

Division by the positive integer \(n\) proves the claim. Equations (2)–(5) prove

\[
\boxed{2\mid d_n^{\mathrm{untw}}
\quad\text{for every positive even }n.}
\tag{6}
\]

## Combination to be reviewed

Geometry's proposed all-parameter Fock/Gauss formula at \(n\equiv2\pmod4\) is

\[
d_v(n)=\frac{D_n+A_n}{64}\pm\frac{A_n}{8},
\qquad
A_n=[q^{n/2}]f(q)^{12n}
\tag{7}
\]

for each of the 120 anisotropic fluxes. The same derivative argument, with \(k=n/2\), gives \(A_n=[q^k]f^{24k}\in24\mathbb Z\). Thus \(A_n/8\) is integral. Actual integrality of (7) then makes \((D_n+A_n)/64\) integral, and the two signs differ by \(A_n/4\in6\mathbb Z\). Every anisotropic flux consequently has the same parity, independently of its coherent sign. There are 120 fluxes, so their total is even. Singular fluxes start at \(3n/2>n\) and contribute nothing.

If the actual all-parameter version of (7) passes complete review, (6) therefore proves critical evenness of every coherent magnetic extension whenever \(n\equiv2\pmod4\). Its actual level-sixteen current algebra already supplies the factor three for every even \(n\). The entire proposed family would then satisfy Lin–Pei, including the unframed range \(n\ge4\). This last conclusion depends on the full physical proof of (7); the independent untwisted argument (1)–(6) is complete as written.
