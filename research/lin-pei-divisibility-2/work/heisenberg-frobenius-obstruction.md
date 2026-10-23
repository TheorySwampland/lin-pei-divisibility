# Heisenberg block and the divided cubic stress state

Research date: 2026-10-23. This is an author calculation for the [simultaneous Virasoro correction problem](virasoro-torsion-correction.md) above three. The [entry](../ENTRY.md) was reread in full. The actual divided state below also becomes the conformal vector of the [Frobenius quotient](saturated-virasoro-invariant.md). The calculation excludes one auxiliary characteristic-zero block, including its scalar renormalizations; it does not exclude arbitrary intrinsic torsion corrections.

Let \(c=24n\), \(3\nmid n\), \(\kappa=c/2=12n\), and \(\nu=n/12\). The accepted coordinate hull contains

\[
U_3=\frac{L_{-2}^3\mathbf1}{6}.
\]

Indeed, the negative flow \(z(1+2tz^{-2})^{1/2}\) has coefficients in \(\mathbb Z[1/2]\), and its coordinate action supplies this divided coefficient. No auxiliary integral projection is needed for the test below.

Consider the normalized genus-one Virasoro block obtained from the rank-\(c\) Heisenberg vacuum representation. Write

\[
f_H(Q)=\prod_{m\ge1}(1-Q^m)^{-c},
\qquad S_j(Q)=\sum_{m\ge1}\frac{m^jQ^m}{1-Q^m},
\]

and let \(F_H(a)=f_H^{-1}\operatorname{Tr}_{H}o(a)Q^{L_0}\). Its generic representing vector \(\psi_H\) has vacuum component one and \(B(a,\psi_H)=F_H(a)\). The low stress expectation is integral:

\[
F_H(\omega)=cS_1,
\qquad (\psi_H)_2=2S_1\omega.
\]

This removes the ordinary weight-two obstruction of the target trace and the Verma trace. Nevertheless the actual divided cubic state detects a nonintegral correction at sewing degree three.

## Oscillator expression

Choose orthonormal Heisenberg generators and put \(p_{rs}=\sum_{i=1}^c a^i_{-r}a^i_{-s}\mathbf1\). The Sugawara formula gives

\[
L_{-2}=\frac12\sum_i(a^i_{-1})^2+
\sum_{i,m\ge1}m a^i_{-(m+2)}\frac{\partial}{\partial a^i_{-m}}
\]

on the oscillator polynomial space. Applying it three times to the vacuum yields

\[
L_{-2}^3\mathbf1
=p_{33}+3p_{15}+\frac32p_{11}p_{13}+\frac18p_{11}^3.
\tag{1}
\]

The normalized thermal Wick contractions of the ordinary derivative fields are

\[
\begin{aligned}
C_{11}&=2S_1,\\
C_{13}&=S_3+2S_1,\\
C_{15}&=\frac{S_5+35S_3+24S_1}{12},\\
C_{33}&=\frac{S_5-5S_3+4S_1}{2}.
\end{aligned}
\tag{2}
\]

For clarity, these follow from the explicit integral coefficient sum

\[
C_{rs}=\sum_{m\ge1}\frac{mQ^m}{1-Q^m}
\left[
\binom{-m-1}{r-1}\binom{m-1}{s-1}
+\binom{m-1}{r-1}\binom{-m-1}{s-1}
\right].
\tag{3}
\]

Thus (2) does not assert division by twelve in the coefficient ring: (3) is the integral series. It is convenient to display its rational polynomial expression during the characteristic-zero Wick calculation.

Color contraction gives

\[
F_H(p_{33})=cC_{33},\quad
F_H(p_{15})=cC_{15},\quad
F_H(p_{11}p_{13})=c(c+2)C_{11}C_{13},
\]

\[
F_H(p_{11}^3)=c(c+2)(c+4)C_{11}^3.
\tag{4}
\]

Combining (1)–(4), including the division by six defining \(U_3\), gives the exact identity

\[
\boxed{
\begin{aligned}
F_H(U_3)={}&\frac{c}{24}(3S_5+25S_3+32S_1)\\
&+\frac{c(c+2)}2S_1S_3
+c(c+2)S_1^2
+\frac{c(c+2)(c+4)}6S_1^3.
\end{aligned}}
\tag{5}
\]

Every coefficient displayed in (5) is integral at \(c=24n\).

## Exact Frobenius obstruction

Since \(S_3\equiv S_1\pmod3\), equation (5) reduces to

\[
\boxed{F_H(U_3)\equiv2nS_1^3\pmod{3S[[Q]]}.}
\tag{6}
\]

In particular its sewing-degree-three coefficient is a unit modulo three. The exact coefficient is

\[
[Q^3]F_H(U_3)
=\frac c6(c^2+78c+542)
=4n(576n^2+1872n+542).
\tag{7}
\]

Consequently

\[
\boxed{
[Q^3]\nu F_H(U_3)
=\frac{n^2}{3}(576n^2+1872n+542)\notin S.
}
\tag{8}
\]

Its class modulo \(S\) has exact annihilator \(3S\), including after the permitted ramification.

The desired correction \(h=\nu(\mathbf1-\psi_H)+A\) would belong to \(H_I\subseteq U/A\). Every representative of an element of \(U/A\) pairs integrally with \(A\). Because \(U_3\in A\) has positive conformal weight,

\[
B(U_3,h)=-\nu F_H(U_3)\pmod S.
\]

Equation (8) is therefore an actual obstruction to that membership. It applies even if the separate generic Virasoro projection of \(\psi_H\) could be shown to belong to the coordinate hull. Adding an \(A\)-valued representative cannot change this nonintegral pairing.

The rank-\(24n\) Heisenberg block thus fails the original-row correction problem in state weight six and sewing degree three. This is a source-specific obstruction using an actual divided coordinate state; it does not prove that every intrinsic torsion correction fails.

Scalar renormalization preserving the torsion vacuum does not change this conclusion. Such a scalar multiple has vacuum component \(\nu+g(Q)\), with \(g\in S[[Q]]\). Its pairing with \(U_3\) is \((\nu+g)F_H(U_3)\). Formula (5) is an integral series, so the entire additional summand \(gF_H(U_3)\) is integral. The nonintegral class (8) therefore persists for every such scalar modification.

## Low-weight projection check

The candidate does pass its first two ordinary Virasoro state weights. At weight four, put \(u=L_{-4}\mathbf1\), \(v=L_{-2}^2\mathbf1\). Their Gram matrix is

\[
\kappa
\begin{pmatrix}10&6\\6&2\kappa+8\end{pmatrix}.
\]

The trace identities are

\[
F_H(u)=3cS_1,\qquad
F_H(v)=c(c+2)S_1^2+2cS_1+cS_3.
\]

Hence \((\psi_H)_4=A u+B v\), where

\[
B=\frac{10(\kappa+1)S_1^2+S_1+5S_3}{5\kappa+11},
\qquad A=\frac{3(S_1-B)}5.
\]

Both denominators are units above three. This finite positive result is consistent with (8): the first displayed failure uses the genuinely divided cubic coordinate state, rather than the ordinary weight-two or weight-four stress states.
