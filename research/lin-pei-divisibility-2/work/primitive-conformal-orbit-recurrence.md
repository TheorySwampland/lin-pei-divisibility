# Primitive conformal orbit recurrence

Research continuation from synchronized commit `3e3b2d6`. The [entry](../ENTRY.md) and current next step were reread. A primitive ordinary conformal-power relation has an exact recurrence along the divided negative and positive \(L_2\) flows. At every orbit height, its positive-boundary correction is generated over the actual coordinate divided-power image by finitely many fixed lower-weight correction rows. Those rows cannot be discarded.

At residue characteristic three there is an additional exact obstruction to extracting a primitive digit relation from this recurrence. The actual pure \(L_{-2}\) vacuum lattice has a quotient retaining every index divisible by three and killing every positive ordinary conformal power. This quotient is stable under all divided \(L_{-2}\), divided \(L_2\), and Cartan operators. Thus the entire divided \(\pm2\) Virasoro operator closure of such power relations still has coefficient divisible by three at every pure digit. This does not exclude a relation using the target's nonconformal products or other coordinate directions.

## Actual divided vacuum lattice

Let \(R\) be a characteristic-zero DVR of residue characteristic three, and let \(M\) be an ordinary positive-coordinate-stable conformal order in the actual target of central charge

\[
c=24n,\qquad n\ge1.
\tag{1}
\]

Let \(H\supseteq M\) be its accepted full coordinate hull, and put

\[
A=H/\mathcal C_2(H),\qquad
\mathcal C_2(H)=\operatorname{span}_R\{a_{-j}b:j\ge2\}.
\tag{2}
\]

The original invariant form, state operations and conformal vector are retained. Since two is invertible, the accepted integral [positive](positive-hasse-c2-defect.md#higher-l2-distribution-at-three) and [negative](negative-coordinate-c2-character.md#odd-prime-divided-power) square-root coordinate flows supply the actual operators

\[
x=L_{-2},\qquad f=\frac{L_2}{4},\qquad
h=L_0+\alpha,\qquad \alpha=\frac c8=3n,
\qquad x^{[r]}=\frac{x^r}{r!},\quad f^{[s]}=\frac{f^s}{s!}.
\tag{3}
\]

They satisfy

\[
[f,x]=h,\qquad [h,x]=2x,\qquad [h,f]=-2f.
\tag{4}
\]

Define actual states and their full quotient classes by

\[
q_m=x^{[m]}\mathbf1\in H_{2m},\qquad
\gamma_m=[q_m]\in A,
\qquad
Q_R=\bigoplus_{m\ge0}R q_m.
\tag{5}
\]

The \(q_m\) are nonzero and have distinct conformal weights, so (5) is a free graded sublattice. The [coordinate-character theorem](coordinate-frobenius-tower.md#one-actual-divided-power-algebra) gives

\[
[x^{[r]}a]=\gamma_r[a],\qquad
\gamma_r\gamma_m=\binom{r+m}{r}\gamma_{r+m}.
\tag{6}
\]

The following identities hold already in the actual state lattice \(Q_R\):

\[
\boxed{
\begin{aligned}
x^{[r]}q_m&=\binom{m+r}{r}q_{m+r},\\
f^{[s]}q_m&=\binom{m+\alpha-1}{s}q_{m-s}\quad(0\le s\le m),\\
f^{[s]}q_m&=0\quad(s>m),\\
\binom hr q_m&=\binom{2m+\alpha}{r}q_m.
\end{aligned}}
\tag{7}
\]

The second line follows from \(f q_m=(m-1+\alpha)q_{m-1}\); its divided iteration gives the displayed integer binomial coefficient. The last line is an integral diagonal operator. Hence \(Q_R\) is stable under all operators in (7), not only their ordinary first powers.

## Exact normal ordering

Let \(a\in H_w\) be homogeneous. The commutators (4) give the formal identity

\[
e^{u f}e^{t x}
=e^{\frac{t}{1-ut}x}(1-ut)^{-h}
e^{\frac{u}{1-ut}f}.
\tag{8}
\]

It can be checked in characteristic zero by differentiating with respect to \(u\), using (4), and checking the value at \(u=0\). This is a coefficientwise formal identity. For a fixed coefficient in \(u,t\), all state expressions are finite. Its expansion uses the actual divided operators and ordinary integer binomial coefficients, so equality holds in the integral lattice after it is verified in its characteristic-zero embedding.

In the right side of (8), a term \(x^{[a']}f^{[b']}a\) has scalar factor

\[
t^{a'}u^{b'}(1-ut)^{-(w+\alpha+a'-b')}.
\tag{9}
\]

Extracting \(t^r u^s\), and writing \(i=s-k\) for the number of positive divided operators that remain on the old state, gives

\[
\boxed{
f^{[s]}x^{[r]}a
=\sum_{i=\max(0,s-r)}^{\min(s,\lfloor w/2\rfloor)}
\binom{w+\alpha+r-i-1}{s-i}
x^{[r-s+i]}f^{[i]}a.
}
\tag{10}
\]

The upper cutoff uses nonnegative conformal grading. Formula (10) retains every positive-mode correction. It does not assert that a positive distribution preserves \(\mathcal C_2(H)\).

For a homogeneous \(a\in\mathcal C_2(H)_w\), set

\[
\epsilon_i(a)=[f^{[i]}a]\in A_{w-2i},
\qquad 1\le i\le\lfloor w/2\rfloor.
\tag{11}
\]

Taking the full quotient in (10), using (6) and \([a]=0\), proves

\[
\boxed{
[f^{[s]}x^{[r]}a]
=\sum_{i=\max(1,s-r)}^{\min(s,\lfloor w/2\rfloor)}
\binom{w+\alpha+r-i-1}{s-i}
\gamma_{r-s+i}\epsilon_i(a).
}
\tag{12}
\]

Thus all positive \(L_2\) boundary defects of the entire divided negative \(L_2\) orbit of this one relation lie in the module generated over the coordinate image by its finitely many rows (11). The number of rows is bounded by the weight of the original relation; the orbit height is unrestricted. This is a finite description of the defects, not a vanishing theorem for them.

## A primitive conformal-power witness

Suppose an actual finite witness has been supplied in the ordinary model:

\[
r_D:=x^D\mathbf1=\omega^{(-1)D}
=\sum_{\nu=1}^{N}(a_\nu)_{-j_\nu}b_\nu,
\qquad
a_\nu,b_\nu\in M,\quad j_\nu\ge2.
\tag{13}
\]

The inputs can be taken homogeneous, and every summand has weight \(2D\). The coefficient of the left side is one. In the coordinate hull, however,

\[
r_D=D!q_D,
\tag{14}
\]

so being a primitive power witness in \(M\) does not mean that its left state remains primitive in the enlarged coordinate lattice.

All the correction rows in (12) are actual finite returns of the original witness:

\[
\epsilon_i
=\sum_\nu[f^{[i]}((a_\nu)_{-j_\nu}b_\nu)]
=[f^{[i]}r_D]
=D!\binom{D+\alpha-1}{i}\gamma_{D-i},
\qquad 1\le i\le D.
\tag{15}
\]

The first expression in (15) retains all outputs of the positive distribution on the supplied inputs. The last expression computes their full sum using the actual left state. It does not say that the summands, or their sum, are full negative-product relations.

For example, writing \(h_\nu=\operatorname{wt}(a_\nu)\), the first row is

\[
\begin{aligned}
4\epsilon_1
={}&\sum_{j_\nu=2}
\left((3h_\nu-1)[(a_\nu)_0b_\nu]
+3[(L_1a_\nu)_{-1}b_\nu]\right)\\
&+\sum_{j_\nu=3}3h_\nu[(a_\nu)_{-1}b_\nu].
\end{aligned}
\tag{16}
\]

The terms with \(j_\nu\ge4\) stay inside \(\mathcal C_2(H)\). Formula (16) is the existing [ordinary positive-mode defect](coordinate-poisson-boundary.md#a-positive-operator-that-genuinely-descends-at-three), now retained as a fixed row in the all-height recurrence. Higher rows in (15) retain the full positive-coordinate action in the same manner.

Put \(m=D+r-s\ge0\). Direct use of (7) gives

\[
f^{[s]}x^{[r]}r_D=K_{D,r,s}q_m,
\qquad
K_{D,r,s}
=D!\binom{D+r}{r}\binom{D+r+\alpha-1}{s}.
\tag{17}
\]

Consequently the exact actual quotient recurrence is

\[
\boxed{
K_{D,r,s}\gamma_m
=\sum_{i=\max(1,s-r)}^{\min(s,D)}
\binom{2D+\alpha+r-i-1}{s-i}
\gamma_{r-s+i}\epsilon_i.
}
\tag{18}
\]

All scalar coefficients in (18) are integers, and all rows are the original state returns (15). The equation is not \(K_{D,r,s}\gamma_m=0\) unless those rows have separately been shown to vanish. For \(s=0\), it reduces to the already valid falling-factorial annihilator obtained by applying only the negative coordinate flow.

## No unit coefficient at a pure digit

In fact the coefficient on the left of (18) is divisible by three whenever \(3\mid m\), including every positive pure digit \(m=3^e\). To see this without a valuation estimate, write \(N=D+r=m+s\) and

\[
B=\binom{m+s+\alpha-1}{s}.
\tag{19}
\]

Since \(D\ge1\), the integer \(K_{D,r,s}=(N)_D B\) contains the factor \(N B\). The elementary binomial identity gives

\[
N B
=(m+\alpha)\binom{m+s+\alpha}{s}
-\alpha\binom{m+s+\alpha-1}{s}.
\tag{20}
\]

Both terms on the right belong to \(3\mathbb Z\) when \(3\mid m\), because \(\alpha=3n\). Therefore

\[
\boxed{3\mid K_{D,r,s}\quad(3\mid D+r-s).}
\tag{21}
\]

The restriction \(N\ge D\ge1\) ensures that the falling factorial in this argument contains \(N\). No factorial, state or relation is cancelled. In particular, even an additional vanishing theorem for the right side of (18) would initially give a nonunit annihilator at a pure digit. The primitive coefficient required for its special-fiber vanishing is absent from this direct recurrence.

## All divided operator words retain the obstruction

The obstruction is not limited to one positive operator following one negative operator. Reduce the actual lattice (5) modulo \(3R\), and define

\[
\overline Q=Q_R/3Q_R,
\qquad
I=\bigoplus_{\substack{m\ge0\\3\nmid m}}
(R/3R)\overline q_m.
\tag{22}
\]

The ring \(R/3R\) can have nilpotents after ramification; the argument only uses its characteristic three. The submodule \(I\) is preserved by every operator in (7).

For the negative divided action, a transition from an index \(m\not\equiv0\pmod3\) to an index \(m+r\equiv0\pmod3\) has coefficient \(\binom{m+r}{m}\). Its lowest base-three digit is zero in the upper entry and nonzero in the lower entry, so the coefficient is divisible by three. For the positive divided action, a transition to \(m-s\equiv0\pmod3\) has \(s\equiv m\pmod3\). The lowest upper digit of \(\binom{m+3n-1}{s}\) is \(m_0-1<s_0=m_0\), again giving divisibility by three. Cartan operators are diagonal. These are integer binomial congruences, so they remain valid over \(R/3R\).

The quotient

\[
Q^{\mathrm F}=\overline Q/I
=\bigoplus_{m\ge0}(R/3R)\,[\overline q_{3m}]
\tag{23}
\]

is nonzero in every displayed grade. All three kinds of divided operators have zero induced action unless their order is divisible by three. At order \(3a\), their coefficients are exactly

\[
\boxed{
\begin{aligned}
x^{[3a]}[\overline q_{3m}]
&=\binom{m+a}{a}[\overline q_{3(m+a)}],\\
f^{[3a]}[\overline q_{3m}]
&=\binom{m+n-1}{a}[\overline q_{3(m-a)}]
\quad(a\le m),\\
\binom h{3a}[\overline q_{3m}]
&=\binom{2m+n}{a}[\overline q_{3m}].
\end{aligned}}
\tag{24}
\]

The positive action is zero for \(a>m\). These formulas exhibit the quotient explicitly: it has the same divided lowest-weight action with parameter \(n\), with every operator order and state index multiplied by three. This is the Frobenius pullback description; (24) supplies its precise meaning without an assumption about the target VOA's other states.

Every positive ordinary conformal power maps to zero in (23). If \(D=1,2\), its index belongs to \(I\). If \(D\ge3\), its scalar \(D!\) is already divisible by three. Let \(\mathscr S_D\subseteq Q_R\) be the submodule generated by \(r_D\) under arbitrary finite words in the operators (7). Stability of \(I\) proves the full coefficient statement

\[
\boxed{
\mathscr S_D\cap Rq_{3m}\subseteq3Rq_{3m}
\quad(m\ge0).
}
\tag{25}
\]

The same conclusion holds for a family of positive ordinary conformal powers, with any chosen degrees, and for finite linear combinations of all their divided operator words. Thus allowing repeated positive and negative divided \(L_2\) steps does not remove the coefficient obstruction in (21).

This is an actual sublattice and operator calculation. It does not assert that \(Q^{\mathrm F}\) is a quotient of the full target's \(\mathcal C_2\)-algebra. The latter assertion would require the missing nonconformal relation control. The high pure states are not artifacts of a zero rational vector: the accepted [invariant-form computation](coordinate-digit-overorder.md) gives \(B(q_{3^e},q_{3^e})\equiv1\pmod3\) once \(3^e>3n-1\), so they are primitive actual states of \(H\). A primitive state can nevertheless lie in \(\mathcal C_2(H)\).

## Scope and author check

The finite rescaling criterion can produce an ordinary cofinite model with witnesses (13). Formula (12) now gives a finite, exact description of each witness's entire divided \(\pm2\) flow defect. Equations (21) and (25) show why this particular recurrence mechanism cannot turn those ordinary witnesses into primitive high-digit relations by itself, even after finite ramification. The fixed scalar three remains a nonunit under every such extension.

The calculation allows positive pairing depth. It neither assumes a self-dual order nor changes the original dual inputs or their clearing factors. An actual residual composition certificate, a nonconformal relation mechanism, or a larger coordinate argument can still supply the missing finite-hull cofiniteness theorem. No general obstruction to a different good model, or to a successful full relation certificate, is claimed.

The author checked the formal normal ordering against (7), the first correction row (16), the binomial divisibility proof, and both induced actions in (24). A new exact-integer check performed 8,580 normal-order comparisons, 65,758 coefficient-divisibility checks and 13,244 quotient-action checks. All passed. These checks concern the new formulas; no unchanged VOA-family or divisibility certificate was rerun.
