# Actual translation source conductor

Author derivation, 2026-10-25, continuing from clean `0cfd4ca`. The [entry](../ENTRY.md) and current next step were read in full. An independent translation column with actual projected dual input cannot conceal the first stress generator's source. Combining two existing actual rows proves this without separating the summands of an actual output. The remaining second-generator source is exactly calibrated by a fractional row value of the translation input required to eliminate that generator. A divided-compensator family gives source cancellation with all higher triangular columns retained.

These statements apply to presentations whose specified inputs lie in the actual projected dual lattice. A general actual polynomial secondary triple has rational triangular preimages; actual projected dual preimages have not been proved to exist. The inputs are the [mixed circle rows](mixed-circle-row-saturation.md), [triangular presentation](divided-triangular-source.md), [residual gauge quotient](residual-gauge-quotient.md), and [projected duality](stress-projection-glue.md).

## The actual input row

Work on the standing conformal-line branch above three, with \(3\nmid n\), \(\kappa=12n\), \(\nu=n/12\), and

\[
\mathcal U=\pi U=(A\cap\mathcal W)^\#,
\qquad
\overline{\mathcal K}=\pi(A+C)=S\mathbf1\oplus\mathcal K
\subseteq\mathcal U.
\tag{1}
\]

Using \(\mathcal U\), rather than asserting that projection preserves \(U\), includes the projections of all actual original inputs. Every state below has finite conformal support. Write \(\Pi_b\) for conformal-grade projection and retain

\[
H=T+L_0,\qquad
\mathsf A=L_{-3}+2L_{-2}+T,
\qquad
\mathsf B=L_{-5}+3L_{-4}+3L_{-3}+L_{-2}.
\tag{2}
\]

For a homogeneous positive state \(x\) of weight \(b\), set

\[
r(x)=(-1)^b\operatorname{pr}_0L_bx,
\qquad r(\mathbf1)=0,
\]

and extend linearly. Let \(\mathcal E(x)=\operatorname{Tr}_{\mathcal W_2}o(x)\) be the accepted physical weight-two trace row. The actual bounds are

\[
r(\mathcal K)\subseteq3S,
\qquad \mathcal E(\mathcal K)\subseteq S,
\qquad
\boxed{r(\mathcal U)\subseteq S.}
\tag{3}
\]

For the last inclusion, \(r(x)\) is, up to its displayed sign, pairing with \(L_{-b}\mathbf1\in A\cap\mathcal W\). The exact duality in (1) therefore applies in every grade. This bound permits arbitrary mixed weights and does not require the input itself to belong to the relation lattice.

## The combined row

The two accepted rows are

\[
\begin{aligned}
\mathcal J(v)&=-r(L_0v)
+\kappa\bigl(\mathcal E(\Pi_3v)-\mathcal E(\Pi_2v)\bigr),\\
\mathcal J_0(v)&=r(v)+\frac\kappa2\mathcal E(\Pi_2v).
\end{aligned}
\]

Put

\[
\mathcal L=\mathcal J+\mathcal J_0,
\qquad R=L_0+\Pi_3-2\Pi_2.
\tag{4}
\]

Then the following are exact rational functional identities:

\[
\boxed{
\mathcal L(\mathcal K)\subseteq3S,
\qquad
\mathcal L\mathsf A=2\mathcal E\mathsf A,
\qquad
\mathcal L\mathsf B=0,
\qquad
\mathcal LH=3rR.
}
\tag{5}
\]

Only the last identity is new. For a homogeneous input \(t_b\), the row formula

\[
r(Tt_b)=-(b+2)r(t_b)
\]

gives

\[
-r(L_0Ht_b)=(3b+2)r(t_b).
\tag{6}
\]

The low-grade correction in \(\mathcal JH\), summed over a mixed input, is

\[
3r(\Pi_3t)-8r(\Pi_2t).
\]

Here \(\kappa\mathcal E(t_3)=r(t_3)\), while \(\mathcal E(T\omega)=-4\) and \(\mathcal E(\omega)=2\). The accepted exact source identity is

\[
\mathcal E\mathsf A(t)=2r(t)-2r(\Pi_2t),
\qquad
\mathcal J_0H=-\mathcal E\mathsf A.
\]

Adding these formulas to (6) gives \(\mathcal LH=3r(L_0+\Pi_3-2\Pi_2)\), including the vacuum, on which every term is zero. This derives (5) on the entire finite-state space.

**Actual translation reduction.** Let \(a,b\in\mathcal W\) be arbitrary finite rational inputs, let \(t\in\mathcal U\), and suppose

\[
v=\mathsf Aa+\mathsf Bb+Ht\in\mathcal K.
\tag{7}
\]

Then

\[
\boxed{
\mathcal E(\mathsf Aa)\in3S,
\qquad
\nu\mathcal E(v)=\nu\mathcal E(\mathsf Bb)\pmod S.
}
\tag{8}
\]

Indeed (5) gives the literal equality

\[
2\mathcal E(\mathsf Aa)=\mathcal L(v)-3r(Rt).
\tag{9}
\]

The first term belongs to \(3S\); the second does also by (3), since grading preserves \(\mathcal U\). Two is a unit, and \(\mathcal EH=0\), proving (8). Neither stress summand nor the translation summand is assumed separately actual.

In particular,

\[
\boxed{
v\in\mathcal K\cap
\bigl(\mathsf A\mathcal W+H\mathcal U\bigr)
\quad\Longrightarrow\quad\nu\mathcal E(v)=0\pmod S.
}
\tag{10}
\]

The restriction on the translation input is material: its integral vacuum row is what makes the independent translation column harmless in (9).

## The actual residual quotient

Use \(\mathscr C=U(u+u^2/2)\), the quasiprimary projection \(\Psi\), and \(\mathcal P_{\rm int},\Lambda,\Lambda_3,\sigma\) from the residual gauge quotient. The map

\[
p(q)=\Psi(\mathscr CP_2q)
\]

has a well-defined actual-input quotient form

\[
\boxed{
\overline p:\mathcal U/\overline{\mathcal K}
\longrightarrow\mathcal P_{\rm int}/\Lambda_3.
}
\tag{11}
\]

For \(q\in\mathcal U\), ordinary-mode stability gives \(P_2q\in\mathcal U\), whose vacuum coefficient is integral. Thus \(\sigma p(q)=\operatorname{pr}_0P_2q\in S\). If \(k\in\overline{\mathcal K}\), then \(\mathscr CP_2k=4L_1\mathscr Ck\) is positive and actual, so \(p(k)\in\Lambda\). Its vacuum return in the original coordinate is in \(3S\), by the actual stress-mode row. Hence \(p(k)\in\Lambda_3\), proving (11).

The guaranteed actual zero-output gauges, with parameter \(z=3u\), \(u\in\mathcal U\), change \(q\) by

\[
(4-H^2)u
\]

and change \(p(q)\) by zero. Their complete triangular inputs remain in \(\mathcal U\); the factor of three cancels their only nonunit denominator. Consequently (11) also factors through the quotient by these specified gauge changes. No claim that they generate every actual syzygy is needed.

For an actual-input triangular presentation, \(q=2a_0+b_0\) and the source map of the residual quotient is

\[
s([p])=-\nu\sigma(p)\pmod S.
\]

Equation (8) proves

\[
\boxed{s(\overline p(2a_0+b_0))=s(\overline p(b_0)).}
\tag{12}
\]

This is an equality of source values. It does not assert equality of the two classes in \(\mathcal P_{\rm int}/\Lambda_3\), or the vanishing of their ordinary-gauge obstruction in \(\mathcal P_{\rm int}/\Lambda\).

## A divided cancellation family

The actual divided compensators are

\[
D_r=\mathscr C^{-1}\frac{L_1^r}{r!}\mathscr C
=\frac{P_2^r}{4^rr!}.
\tag{13}
\]

Every \(D_r\) preserves \(\mathcal U\), with

\[
D_iD_j=\binom{i+j}{i}D_{i+j}.
\]

Since \(P_2D_2=12D_3\) and \(\mathcal U_0=S\mathbf1\),

\[
\boxed{
\operatorname{pr}_0P_2
\bigl(D_2\mathcal U+\overline{\mathcal K}\bigr)
\subseteq3S.
}
\tag{14}
\]

The second summand uses the ordinary actual vacuum-row bound. This is an all-weight statement on actual divided operators, not division of an arbitrary ordinary operator by a factorial. Also

\[
D_2D_{3m}=\binom{3m+2}{2}D_{3m+2},
\qquad \binom{3m+2}{2}\equiv1\pmod3,
\]

so

\[
D_{3m+2}\mathcal U\subseteq D_2\mathcal U
\qquad(m\ge0).
\tag{15}
\]

Now retain the entire canonical triple

\[
\begin{aligned}
v={}&\mathsf Aa_0+\mathsf Bb_0+Ht_0,\\
w={}&\mathsf Aa_1+\mathsf Bb_1+Ht_1+L_1a_0,\\
k={}&\bigl(\mathsf Aa_2+\mathsf Bb_2+Ht_2
+L_1(a_1+a_0)+P_2(2a_0+b_0)\bigr)_+.
\end{aligned}
\tag{16}
\]

If its inputs lie in \(\mathcal U\), all three outputs lie in \(\mathcal K\), and

\[
b_0\in D_2\mathcal U+\overline{\mathcal K},
\tag{17}
\]

then (8), (14), and \(\mathcal E\mathsf B=-\operatorname{pr}_0P_2\) prove

\[
\boxed{\nu\mathcal E(v)=0\pmod S.}
\tag{18}
\]

The higher inputs and the full third tail remain in (16). The proof imposes no separate actuality on their summands and does not replace the final compensator by its polynomial image. It actually needs only the first output's actuality and \(t_0\in\mathcal U\), together with (17). An actual-input-preserving zero-output gauge may establish (17), provided its stated membership is verified.

Equivalently, (14) defines the actual reduced second-generator source carrier

\[
\boxed{
\mathcal R_B=\mathcal U/
\bigl(\overline{\mathcal K}+D_2\mathcal U\bigr),
\qquad
\varepsilon_B([b])=-\nu\operatorname{pr}_0P_2b\pmod S.
}
\tag{18a}
\]

The displayed functional is well defined by (14). For every actual-input triangular presentation with all three outputs actual, (8) gives \(\nu\mathcal E(v)=\varepsilon_B([b_0])\). Thus a nonzero source forces \([b_0]\ne0\) in this actual quotient; all \(D_{3m+2}\mathcal U\) layers are already zero by (15). Only the source functional is asserted to factor through \(\mathcal R_B\). Such a factorization has not been proved for the stronger middle-quotient map \(\overline p\) from (11): \(P_2D_2u=12D_3u\) gives an integral source after scaling by \(\nu\), but has not been shown to lie in \(\overline{\mathcal K}\).

## The second-generator elimination conductor

Put

\[
S_B=H\mathsf A-2\mathsf AH.
\]

The exact nodal operator identity yields

\[
6\mathsf B=[H,[H,\mathsf A]]-\mathsf A
=\mathsf A(H^2-1)+HS_B.
\tag{19}
\]

Thus eliminating the second generator from the first output (7) requires the rational inputs

\[
a_*=a+\frac{H^2-1}{6}b,
\qquad
\boxed{t_*=t+\frac{S_B}{6}b,}
\qquad
v=\mathsf Aa_*+Ht_*.
\tag{20}
\]

There is an exact row calibration of this denominator. Apply \(\mathcal L\) to (19), using \(\mathcal L\mathsf B=0\), \(\mathcal L\mathsf A=2\mathcal E\mathsf A\), and \(\mathcal LH=3rR\). Since \(\mathcal EH=0\), applying \(\mathcal E\) to (19) gives \(\mathcal E\mathsf A(H^2-1)=6\mathcal E\mathsf B\). Therefore

\[
\boxed{rRS_B=-4\mathcal E\mathsf B.}
\tag{21}
\]

For \(t\in\mathcal U\), equations (3), (20), and (21) give

\[
\boxed{
[r(Rt_*)]=\left[-\frac23\mathcal E(\mathsf Bb)\right]
\quad\text{in }F/S.
}
\tag{22}
\]

For an actual first output, combine this with (8):

\[
\boxed{
\nu\mathcal E(v)
=-\frac n8\,[r(Rt_*)]\quad\text{in }F/S.
}
\tag{23}
\]

The scalar \(-n/8\) is a local unit. Thus a nonzero source is exactly the same nonzero character value as this row of the second-generator elimination input. In particular,

\[
\nu\mathcal E(v)\ne0
\quad\Longrightarrow\quad
t_*\notin\mathcal U.
\tag{24}
\]

This is a detected conductor, not an inference from the visible denominator alone. If the source has exact annihilator \(\varpi^sS\), the row class in (22) has exactly the same annihilator. Conversely, a zero row character is only one necessary integrality test on \(t_*\); no sufficiency is asserted.

## Scope for an actual secondary triple

An actual secondary triple \((v,w,k)\in\mathcal K^3\) satisfying the three polynomial equations always has finite rational presentations (16). A presentation with all nine preimages in \(\mathcal U\) is additional data. Even such projected preimages do not by themselves provide an original unprojected kernel certificate: complementary outputs must also satisfy the original lattice relations.

For a nonzero-source actual secondary triple, the results here give concrete necessary conditions on any proposed actual-input presentation. Its second-generator input cannot satisfy (17), and eliminating that generator must produce the nonintegral translation row (22), with the same source order. More generally, (10) excludes every presentation of its first output in \(\mathsf A\mathcal W+H\mathcal U\).

These conclusions neither construct nor exclude a general \(\mathcal U\)-presentation with its second generator retained. They identify an actual cancellation family, connect its source to the residual quotient, and quantify the failure of the rational \(1/6\) elimination to preserve actual inputs. The full first, second, and third output conditions remain necessary for the remaining lifting problem.
