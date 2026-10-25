# Continuous stress-moment obstruction

Author derivation, 2026-10-25, continuing from clean commit 6eb1618. The [entry](../ENTRY.md) was reread in full. The earlier [pole obstruction](stress-pole-cancellation.md) excludes a universal rational three-moment recipe. The obstruction is stronger: even arbitrary continuous \(3\)-adic coefficient functions cannot supply that recipe on all positive \(3\)-unit central parameters.

The new input is an exact discontinuity theorem for the singular-vector evaluation ratio. Its proof counts roots in finite residue intervals; it does not use a numerical family scan, a real asymptotic expansion, or an assumption about normality of \(3\)-adic digits. The result concerns the same three-moment ansatz as the earlier theorem. The larger [two-measure construction](nodal-mahler-measure.md) remains available.

## The proposed continuous recipe

Put

\[
\mathscr C=24\mathbb Z_3^\times
=\{c\in\mathbb Z_3:v_3(c)=1\}.
\tag{1}
\]

Let \(E\) be a complete finite extension of \(\mathbb Q_3\), with valuation normalized by \(v_3(3)=1\). Consider three continuous functions

\[
R,\overline D,S_2:\mathscr C\longrightarrow E.
\tag{2}
\]

On every positive vacuum-Virasoro state, take the normalized stress coefficients from the [all-state trace formula](stress-trace-two-jet.md):

\[
\begin{aligned}
\varphi_1&=R(c)\mathcal P_1,\\
\varphi_2&=\mathcal E+
(\overline D(c)-1)\mathcal P_2
R(c)(\mathcal F_1-\mathcal P_2)-S_2(c)\mathcal P_1.
\end{aligned}
\tag{3}
\]

Here \(\mathcal P_h\) is highest-line Zhu evaluation, \(\mathcal F_1\) is the first-descendant trace at highest weight one, and \(\mathcal E\) is the vacuum grade-two trace.

**Continuous-recipe obstruction.** No functions (2) make both representing vectors in (3) pass the necessary midpoint norm-integrality test in every state weight for every positive integer \(n\) prime to three, with \(c=24n\).

Continuity is with respect to the central parameter, not the sewing parameter. The conclusion permits coefficient values in \(E\), so in particular it excludes recipes whose values lie in the original arithmetic coefficient field and admit such continuous extensions. It is not a claim that every possible target-dependent correction, or every bounded-measure pair, is continuous in this sense.

## The singular center and its evaluation ratio

For positive integers

\[
s\equiv5\ \text{or}\ 8\pmod9,
\qquad
c_s=13-2s-\frac{18}{s},
\qquad
b_s=2(s-1),
\tag{4}
\]

the accepted pole theorem supplies the first vacuum singular vector \(z_s\) in state weight \(b_s\), a simple Gram zero, and its Zhu polynomial

\[
P_s(h)=
\prod_{t=1}^{s-1}
\left(h-\frac{(t-1)(3(t+1)-2s)}{4s}\right).
\tag{5}
\]

Its normalization is immaterial for the ratio

\[
\mathcal R_s=\frac{P_s(2)}{P_s(1)}.
\tag{6}
\]

The denominator is nonzero. Clearing the common factor \(4s\) in each factor gives

\[
\boxed{
\mathcal R_s
=\prod_{t=1}^{s-1}
\frac{-3t^2+2st+6s+3}
{(t+1)(2s+3-3t)}.
}
\tag{7}
\]

In particular \(2s+3-3t\) is a \(3\)-adic unit for every integer \(t\). Write

\[
f_s(T)=-3T^2+2sT+6s+3.
\tag{8}
\]

Modulo three this polynomial is \(2sT\), with unit derivative. Hensel lifting therefore supplies a unique root

\[
\rho(s)\in3\mathbb Z_3.
\tag{9}
\]

For every \(t\in\mathbb Z_3\),

\[
f_s(t)
=(t-\rho(s))(2s-3(t+\rho(s))),
\qquad
v_3(f_s(t))=v_3(t-\rho(s)).
\tag{10}
\]

The second factor is a unit. The same construction defines \(\rho(s)\) for every unit \(s\in\mathbb Z_3\).

The root moves by one more \(3\)-adic digit than \(s\). Subtracting the two root equations gives

\[
\begin{aligned}
&(\rho(s')-\rho(s))
\bigl(2s'-3(\rho(s')+\rho(s))\bigr)\\
&\hspace{30mm}=-2(\rho(s)+3)(s'-s).
\end{aligned}
\tag{11}
\]

The coefficient on the first line is a unit and \(\rho(s)+3\in3\mathbb Z_3\). Consequently

\[
\boxed{
s'\equiv s\pmod{3^k}
\quad\Longrightarrow\quad
\rho(s')\equiv\rho(s)\pmod{3^{k+1}}.
}
\tag{12}
\]

No differentiability assertion is needed for this congruence.

## The exact valuation count

For a fixed integer \(s\) in (4), put

\[
N_j(s)=
\#\{t:1\le t\le s-1,\quad
t\equiv\rho(s)\pmod{3^j}\}.
\tag{13}
\]

The numerator root is not a rational integer. In fact its quadratic discriminant, after removing a square factor, is

\[
\Delta_s=s^2+18s+9=(s+9)^2-72.
\tag{14}
\]

If this were an integer square, the positive integers \(s+9-d\) and \(s+9+d\) would have the same parity and product \(72\). Their possible even pairs give \(s=0,2,10\), none belonging to (4). Thus \(\rho(s)\) is quadratic irrational. In particular all factors in (7) are nonzero and \(N_j(s)=0\) for sufficiently large \(j\).

Counting the valuations of the numerator factors and of \(s!\) in (7) yields the exact identity

\[
\boxed{
v_3(\mathcal R_s)
=\sum_{j\ge1}N_j(s)
-\sum_{j\ge1}\left\lfloor\frac{s}{3^j}\right\rfloor.
}
\tag{15}
\]

Fix such an \(s\), and for sufficiently large \(k\) put

\[
s_k=s+2\cdot3^k.
\tag{16}
\]

Both \(s\) and \(s_k\) remain in the same allowed congruence class. Choose \(k\) larger than all the finitely many valuations \(v_3(t-\rho(s))\), \(1\le t<s\), and with \(3^k>s\). For \(j\le k\), (12) gives the same root residue for \(s\) and \(s_k\). The extra interval has length exactly \(2\cdot3^k\), so

\[
N_j(s_k)-N_j(s)=2\cdot3^{k-j}.
\tag{17}
\]

The denominator counts change by the identical amount:

\[
\left\lfloor\frac{s_k}{3^j}\right\rfloor
-\left\lfloor\frac{s}{3^j}\right\rfloor
=2\cdot3^{k-j}\qquad(j\le k).
\tag{18}
\]

For \(j>k\), the old root counts vanish by the choice of \(k\), and both denominator counts vanish because \(s_k<3^{k+1}\). Hence

\[
\boxed{
v_3(\mathcal R_{s_k})
=v_3(\mathcal R_s)+\sum_{j>k}N_j(s_k).
}
\tag{19}
\]

Write \(\rho(s)=\sum_{j\ge0}a_j3^j\), with \(a_j\in\{0,1,2\}\). If \(a_k\ne2\), the positive least residue of \(\rho(s)\) modulo \(3^{k+1}\) is less than \(2\cdot3^k\). By (12) it is also the residue of \(\rho(s_k)\), and lies in the interval \(1\le t<s_k\). Therefore

\[
N_{k+1}(s_k)\ge1
\quad\text{and}\quad
v_3(\mathcal R_{s_k})\ge v_3(\mathcal R_s)+1.
\tag{20}
\]

There are infinitely many such \(k\). If the digits were eventually all two, their tail would sum to \(-3^K\), making \(\rho(s)\) an ordinary integer. This contradicts (14). This argument needs no statistical assertion about the digits of an algebraic \(3\)-adic number.

## Discontinuity on the dense set of centers

Along the infinite subsequence in (20), the ultrametric inequality gives the equality

\[
\boxed{
v_3(\mathcal R_{s_k}-\mathcal R_s)
=v_3(\mathcal R_s).
}
\tag{21}
\]

In contrast, the central parameters converge:

\[
c_{s_k}-c_s
=(s_k-s)\left(-2+\frac{18}{ss_k}\right),
\qquad
v_3(c_{s_k}-c_s)=k.
\tag{22}
\]

Thus the assignment \(c_s\mapsto\mathcal R_s\), restricted to the displayed singular centers, is discontinuous at every one of its points.

These centers are dense in \(\mathscr C\). For any \(c\in\mathscr C\), the equation

\[
2s^2+(c-13)s+18=0
\tag{23}
\]

has a unique unit solution \(s\equiv2\pmod3\), by Hensel lifting. Modulo nine it lies in \(5+9\mathbb Z_3\) or \(8+9\mathbb Z_3\). Conversely the map \(s\mapsto13-2s-18/s\) sends those two balls to \(\mathscr C\), with unit derivative. It is a homeomorphism onto their corresponding central-parameter balls. Positive integers in those two classes are dense, which proves the claim.

## Pole cancellation now excludes continuity

For a fixed center \(c_s\), the singular Gram matrix and its inverse are rational functions in \(c\). The rank-one principal part is the one already established in the pole theorem. Continuous coefficients are enough to use it: if a proposed functional has nonzero value on \(z_s\) at \(c_s\), that value stays bounded away from zero on a sufficiently small neighborhood. The regular part of the finite matrix expression stays bounded there. Positive integers \(n\) prime to three approximate \(c_s/24\) arbitrarily closely, so the inverse-Gram pole forces a negative norm valuation for some such \(n\).

This argument requires no analytic expansion of the coefficient functions. It proves the necessary first-order cancellation

\[
R(c_s)P_s(1)=0.
\tag{24}
\]

Since \(P_s(1)\ne0\), density and continuity imply

\[
R(c)=0\qquad(c\in\mathscr C).
\tag{25}
\]

At sewing degree two, the singular vector has \(\mathcal E(z_s)=0\). Put \(A=\overline D-1\). The next necessary cancellation is therefore

\[
A(c_s)\mathcal R_s=S_2(c_s).
\tag{26}
\]

If \(A(c_s)\ne0\) at any center, then \(S_2/A\) is continuous on a neighborhood of that center. Applying (26) to \(s_k\) would force \(\mathcal R_{s_k}\to\mathcal R_s\), contradicting (21). Hence \(A(c_s)=0\) for every center, and then \(S_2(c_s)=0\) as well. Density gives

\[
\boxed{\overline D\equiv1,\qquad S_2\equiv0.}
\tag{27}
\]

The only remaining coefficients in (3) are \(\varphi_1=0\), \(\varphi_2=\mathcal E\). Its weight-two representing vector is \(2\omega/(12n)\), with norm

\[
\boxed{
B(\mathcal E_2^\sharp,\mathcal E_2^\sharp)
=\frac1{3n}.
}
\tag{28}
\]

This has valuation \(-1\) for every \(3\nmid n\), violating the same necessary norm condition. The continuous-recipe obstruction follows.

## Scope of the new limitation

The theorem excludes every continuous three-moment formula on the whole central-parameter domain, including \(3\)-adic analytic formulas. It strengthens the earlier rational-function exclusion without needing to classify their real asymptotics.

It does not exclude independently chosen moment values at separate targets, functions with no continuous extension to \(\mathscr C\), arbitrary nodal polynomial characters, or the full two-measure space. In particular the [actual projected-lattice criterion](nodal-functional-extension.md) is unchanged. Its unresolved source-integrality condition could still hold with more general corrections.

The quantifier remains the all-weight universal positive-parameter test used in the earlier pole theorem. The argument does not construct a VOA with a forbidden character, assume that every conformal-line hypothesis is realized at every central charge, or prove the unrestricted six-input system inconsistent. It supplies a precise obstruction to a broad proposed uniform recipe.
